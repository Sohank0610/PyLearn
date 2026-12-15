/// <reference lib="webworker" />
/**
 * Pyodide runs here, off the main thread, so a long or infinite loop never freezes the page.
 * The page terminates this worker on timeout and starts a fresh one.
 */
import { PYODIDE_INDEX_URL, type RunResult, type WorkerRequest, type WorkerResponse } from "./protocol";

type PyProxy = { toJs: (o?: object) => unknown; destroy: () => void };
type Pyodide = {
  runPython: (code: string) => unknown;
  runPythonAsync: (code: string) => Promise<unknown>;
  globals: { get: (k: string) => ((...a: unknown[]) => unknown) & Partial<PyProxy> };
  loadPackage: (names: string[], opts?: object) => Promise<unknown>;
  loadPackagesFromImports: (code: string, opts?: object) => Promise<unknown>;
  loadedPackages: Record<string, string>;
  pyimport: (name: string) => { find_imports: (code: string) => PyProxy };
};

declare const self: DedicatedWorkerGlobalScope;

const post = (m: WorkerResponse) => self.postMessage(m);

/** Import names that trigger a package download, mapped to the Pyodide package name shown to the user. */
const HEAVY: Record<string, string> = {
  numpy: "numpy",
  pandas: "pandas",
  scipy: "scipy",
  statsmodels: "statsmodels",
  matplotlib: "matplotlib",
  sklearn: "scikit-learn",
  seaborn: "seaborn",
  nltk: "nltk",
};

const HARNESS = String.raw`
import sys, io, json, ast, math, base64, builtins, traceback, os, warnings
os.environ["MPLBACKEND"] = "AGG"
warnings.filterwarnings("ignore", message=".*non-interactive.*")

_pl_ns = {"__name__": "__main__"}

class _PLInputNeeded(Exception):
    pass

def _pl_error(e):
    tb = e.__traceback__
    line = None
    frames = [f for f in traceback.extract_tb(tb) if f.filename == "<exec>"]
    if frames:
        line = frames[-1].lineno
    if isinstance(e, SyntaxError) and e.filename == "<exec>":
        line = e.lineno
    if isinstance(e, _PLInputNeeded):
        return {"type": "InputNeeded", "message": "This example needs input: type values in the Input box", "line": line}
    lines = ["Traceback (most recent call last):"]
    for f in frames:
        lines.append(f'  line {f.lineno}, in {f.name}')
        if f.line:
            lines.append("    " + f.line)
    if isinstance(e, SyntaxError):
        lines.append(f"  line {e.lineno}")
        if e.text:
            lines.append("    " + e.text.rstrip())
    lines.append(f"{type(e).__name__}: {e}" if str(e) else type(e).__name__)
    msg = e.msg if isinstance(e, SyntaxError) else str(e)
    return {"type": type(e).__name__, "message": msg, "line": line, "traceback": "\n".join(lines)}

def _pl_same(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        return a == b and type(a) is type(b)
    if isinstance(a, float) or isinstance(b, float):
        try:
            return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)
        except TypeError:
            return False
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return type(a) is type(b) and len(a) == len(b) and all(_pl_same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_pl_same(a[k], b[k]) for k in a)
    return a == b

def _pl_args(src):
    """Test input is a Python literal: a tuple is the argument list ("([3, 1], 2)"), anything else one argument ("10")."""
    if not src.strip():
        return ()
    v = ast.literal_eval(src)
    return v if isinstance(v, tuple) else (v,)

def _pl_figures():
    if "matplotlib.pyplot" not in sys.modules:
        return []
    plt = sys.modules["matplotlib.pyplot"]
    out = []
    for num in plt.get_fignums():
        buf = io.BytesIO()
        plt.figure(num).savefig(buf, format="png", dpi=100, bbox_inches="tight")
        out.append(base64.b64encode(buf.getvalue()).decode())
    plt.close("all")
    return out

def _pl_run(code, stdin_json, keep, tests_json):
    global _pl_ns
    if not keep:
        _pl_ns = {"__name__": "__main__"}
    feed = list(json.loads(stdin_json))
    out, err = io.StringIO(), io.StringIO()
    def _input(prompt=""):
        if not feed:
            raise _PLInputNeeded()
        v = feed.pop(0)
        out.write(f"{prompt}{v}\n")
        return v
    old = sys.stdout, sys.stderr, builtins.input
    sys.stdout, sys.stderr, builtins.input = out, err, _input
    result = {"error": None, "tests": None}
    try:
        exec(compile(code, "<exec>", "exec"), _pl_ns)
        if tests_json:
            spec = json.loads(tests_json)
            fn = _pl_ns.get(spec["functionName"])
            if not callable(fn):
                raise NameError(f"define a function named {spec['functionName']}()")
            res = []
            for t in spec["specs"]:
                try:
                    args = _pl_args(t["input"])
                    want = ast.literal_eval(t["output"])
                    sink = io.StringIO()
                    sys.stdout = sink
                    got = fn(*args)
                    sys.stdout = out
                    res.append({"pass": bool(_pl_same(got, want)), "got": repr(got)})
                except BaseException as e:
                    sys.stdout = out
                    if isinstance(e, KeyboardInterrupt):
                        raise
                    info = _pl_error(e)
                    res.append({"pass": False, "error": f"{info['type']}: {info['message']}" + (f" (line {info['line']})" if info.get("line") else "")})
            result["tests"] = res
    except SystemExit:
        pass
    except BaseException as e:
        result["error"] = _pl_error(e)
    finally:
        sys.stdout, sys.stderr, builtins.input = old
    try:
        images = _pl_figures()
    except Exception:
        images = []
    result.update({"stdout": out.getvalue()[:200000], "stderr": err.getvalue()[:50000], "images": images})
    return json.dumps(result)
`;

let pyodide: Pyodide | null = null;
let loading: Promise<Pyodide> | null = null;

async function load(): Promise<Pyodide> {
  if (pyodide) return pyodide;
  loading ??= (async () => {
    post({ type: "status", status: "loading-runtime" });
    const mod = (await import(/* webpackIgnore: true */ /* turbopackIgnore: true */ `${PYODIDE_INDEX_URL}pyodide.mjs`)) as {
      loadPyodide: (o: { indexURL: string }) => Promise<Pyodide>;
    };
    const py = await mod.loadPyodide({ indexURL: PYODIDE_INDEX_URL });
    py.runPython(HARNESS);
    pyodide = py;
    post({ type: "ready" });
    return py;
  })();
  try {
    return await loading;
  } catch (e) {
    loading = null;
    throw e;
  }
}

async function ensurePackages(py: Pyodide, code: string, extra: string[], id: number) {
  let imports: string[] = [];
  try {
    const found = py.pyimport("pyodide.code").find_imports(code);
    imports = found.toJs() as string[];
    found.destroy();
  } catch {
    imports = [];
  }
  const missing = [...new Set([...imports.filter((n) => n in HEAVY).map((n) => HEAVY[n]), ...extra])].filter(
    (p) => !(p in py.loadedPackages)
  );
  if (missing.length) post({ type: "status", status: "loading-packages", packages: missing, id });
  if (extra.length) await py.loadPackage(extra, { messageCallback: () => {} });
  await py.loadPackagesFromImports(code, { messageCallback: () => {} });
}

self.onmessage = async (ev: MessageEvent<WorkerRequest>) => {
  const msg = ev.data;
  if (msg.type === "init") {
    try {
      await load();
    } catch (e) {
      post({ type: "init-error", message: String((e as Error)?.message ?? e) });
    }
    return;
  }

  const started = performance.now();
  const fail = (type: string, message: string): RunResult => ({
    stdout: "",
    stderr: "",
    error: { type, message },
    images: [],
    durationMs: Math.round(performance.now() - started),
  });

  let py: Pyodide;
  try {
    py = await load();
  } catch (e) {
    post({ type: "result", id: msg.id, result: fail("RuntimeLoadError", String((e as Error)?.message ?? e)) });
    return;
  }

  try {
    await ensurePackages(py, msg.code, msg.packages, msg.id);
  } catch (e) {
    post({ type: "result", id: msg.id, result: fail("PackageLoadError", `Couldn't load a package: ${String((e as Error)?.message ?? e)}`) });
    return;
  }

  post({ type: "status", status: "running", id: msg.id });
  const runStart = performance.now();
  try {
    const run = py.globals.get("_pl_run");
    const json = run(msg.code, JSON.stringify(msg.stdin), msg.keepGlobals, msg.tests ? JSON.stringify(msg.tests) : "") as string;
    const parsed = JSON.parse(json) as Omit<RunResult, "durationMs" | "error" | "tests"> & {
      error: RunResult["error"] | null;
      tests: RunResult["tests"] | null;
    };
    post({
      type: "result",
      id: msg.id,
      result: {
        stdout: parsed.stdout,
        stderr: parsed.stderr,
        images: parsed.images,
        error: parsed.error ?? undefined,
        tests: parsed.tests ?? undefined,
        durationMs: Math.round(performance.now() - runStart),
      },
    });
  } catch (e) {
    post({ type: "result", id: msg.id, result: fail("InternalError", String((e as Error)?.message ?? e)) });
  }
};
