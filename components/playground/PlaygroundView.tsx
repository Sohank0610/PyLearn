"use client";

import { useCallback, useEffect, useRef, useState, useSyncExternalStore } from "react";
import { useSearchParams } from "next/navigation";
import { Download, Keyboard, Play, RotateCcw, Share2, Sparkles, Trash2 } from "lucide-react";
import { toast } from "sonner";
import { cn } from "@/lib/utils";
import { runPython, useRunnerState, type RunResult, type RunStatus } from "@/lib/pyodide/runner";
import { decodePlaygroundCode, playgroundHref } from "@/lib/veda/client";
import { Button } from "@/components/ui/button";
import { Switch } from "@/components/ui/switch";
import { CodeEditor } from "@/components/code/CodeEditor";
import { RunOutput, StatusPill, askVedaAboutRun } from "@/components/code/CodeRunner";
import { Skeleton } from "@/components/ui/skeleton";
import type { ClientUser } from "@/components/auth/UserProvider";

export const SNIPPETS: { id: string; label: string; code: string }[] = [
  { id: "hello", label: "Hello world", code: 'name = "Aarav"\nprint(f"Hello, {name}! Welcome to the PyLearn playground.")\n' },
  {
    id: "fizzbuzz",
    label: "FizzBuzz",
    code: 'for n in range(1, 16):\n    if n % 15 == 0:\n        print("FizzBuzz")\n    elif n % 3 == 0:\n        print("Fizz")\n    elif n % 5 == 0:\n        print("Buzz")\n    else:\n        print(n)\n',
  },
  {
    id: "pandas",
    label: "Pandas DataFrame",
    code: 'import pandas as pd\n\nmarks = pd.DataFrame({\n    "name": ["Aarav", "Diya", "Kabir", "Meera"],\n    "maths": [78, 92, 65, 88],\n    "science": [82, 95, 70, 91],\n})\nmarks["average"] = marks[["maths", "science"]].mean(axis=1)\nprint(marks.sort_values("average", ascending=False))\n',
  },
  {
    id: "matplotlib",
    label: "Matplotlib plot",
    code: 'import matplotlib.pyplot as plt\n\novers = [1, 2, 3, 4, 5, 6]\nruns = [4, 10, 18, 22, 35, 41]\nplt.plot(overs, runs, marker="o")\nplt.title("Runs after each over")\nplt.xlabel("Over")\nplt.ylabel("Runs")\nplt.show()\n',
  },
  {
    id: "class",
    label: "Class example",
    code: 'class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.balance = balance\n\n    def deposit(self, amount):\n        self.balance += amount\n        return self.balance\n\n    def __str__(self):\n        return f"{self.owner}: Rs {self.balance}"\n\nacc = BankAccount("Diya", 500)\nacc.deposit(250)\nprint(acc)\n',
  },
  {
    id: "try",
    label: "Try/except",
    code: 'def safe_divide(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        print("Can\'t divide by zero!")\n        return None\n    finally:\n        print("Division attempted")\n\nprint(safe_divide(10, 2))\nprint(safe_divide(5, 0))\n',
  },
];

const MAX_SHARE_BYTES = 8 * 1024;

const noop = () => () => {};

/** The editor's first value comes from localStorage or ?code=, so it mounts after hydration (no mismatch). */
export function PlaygroundView({ user }: { user: ClientUser }) {
  const hydrated = useSyncExternalStore(noop, () => true, () => false);
  if (!hydrated) {
    return (
      <div className="mx-auto w-full max-w-7xl space-y-4" aria-busy="true" aria-label="Loading playground">
        <Skeleton className="h-10 w-48" />
        <Skeleton className="h-14 rounded-xl" />
        <Skeleton className="h-[520px] rounded-xl" />
      </div>
    );
  }
  return <Playground user={user} />;
}

function Playground({ user }: { user: ClientUser }) {
  const params = useSearchParams();
  const saveKey = `pylearn:${user.email}:playground`;
  const shared = decodePlaygroundCode(params.get("code"));
  const [code, setCode] = useState<string>(() => {
    if (shared) return shared.slice(0, 20_000);
    try {
      return window.localStorage.getItem(saveKey) ?? SNIPPETS[0].code;
    } catch {
      return SNIPPETS[0].code;
    }
  });
  const [input, setInput] = useState("");
  const [showInput, setShowInput] = useState(false);
  const [keep, setKeep] = useState(false);
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState<RunResult | null>(null);
  const [pane, setPane] = useState<"editor" | "output">("editor");
  const runner = useRunnerState();
  const saveTimer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);

  // autosave (debounced)
  useEffect(() => {
    clearTimeout(saveTimer.current);
    saveTimer.current = setTimeout(() => {
      try {
        window.localStorage.setItem(saveKey, code);
      } catch {
        /* storage blocked */
      }
    }, 400);
    return () => clearTimeout(saveTimer.current);
  }, [code, saveKey]);

  const run = useCallback(async () => {
    if (busy) return;
    setBusy(true);
    const r = await runPython(code, { stdin: input === "" ? [] : input.replace(/\r\n/g, "\n").split("\n"), keepGlobals: keep });
    setResult(r);
    setBusy(false);
    setPane("output");
  }, [busy, code, input, keep]);

  const share = async () => {
    if (new TextEncoder().encode(code).length > MAX_SHARE_BYTES) {
      toast.error("Too long to share. Download instead.");
      return;
    }
    const url = `${window.location.origin}${playgroundHref(code)}`;
    try {
      await navigator.clipboard.writeText(url);
      toast.success("Share link copied");
    } catch {
      toast.error("Couldn't copy the link.");
    }
  };

  const downloadPy = () => {
    const url = URL.createObjectURL(new Blob([code], { type: "text/x-python;charset=utf-8" }));
    const a = document.createElement("a");
    a.href = url;
    a.download = "playground.py";
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  };

  const status: RunStatus = busy ? runner.status : result ? (result.error ? "error" : "done") : "idle";

  return (
    <div className="mx-auto flex w-full max-w-7xl flex-col gap-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="text-3xl sm:text-4xl">Playground</h1>
        <label className="flex items-center gap-2 text-sm font-bold">
          Starter
          <select
            className="ink-2 h-10 rounded-lg bg-card px-2 text-sm font-medium"
            value=""
            onChange={(e) => {
              const s = SNIPPETS.find((x) => x.id === e.target.value);
              if (s) {
                setCode(s.code);
                setResult(null);
              }
            }}
          >
            <option value="" disabled>
              Load a snippet…
            </option>
            {SNIPPETS.map((s) => (
              <option key={s.id} value={s.id}>
                {s.label}
              </option>
            ))}
          </select>
        </label>
      </div>
      {shared ? <p className="text-sm text-muted-foreground">Loaded shared code from the link. Your own autosaved code is replaced while you edit this.</p> : null}

      <div className="ink flex flex-wrap items-center gap-2 rounded-xl bg-surface p-2 shadow-hard-sm" role="toolbar" aria-label="Playground toolbar">
        <Button type="button" size="sm" onClick={run} disabled={busy} aria-keyshortcuts="Control+Enter Meta+Enter" title="Run (Ctrl/Cmd+Enter)">
          <Play aria-hidden="true" /> {busy ? "Running" : "Run"}
        </Button>
        <Button type="button" size="sm" variant={showInput ? "highlight" : "secondary"} onClick={() => setShowInput((s) => !s)} aria-expanded={showInput} aria-controls="pg-input">
          <Keyboard aria-hidden="true" /> Input
        </Button>
        <Button type="button" size="sm" variant="secondary" onClick={share}>
          <Share2 aria-hidden="true" /> Share
        </Button>
        <Button type="button" size="sm" variant="secondary" onClick={downloadPy}>
          <Download aria-hidden="true" /> Download .py
        </Button>
        <Button type="button" size="sm" variant="secondary" onClick={() => setResult(null)} disabled={!result}>
          <Trash2 aria-hidden="true" /> Clear output
        </Button>
        <Button type="button" size="sm" variant="secondary" onClick={() => setCode(SNIPPETS[0].code)} title="Reset to Hello world">
          <RotateCcw aria-hidden="true" /> Reset
        </Button>
        <label className="flex min-h-11 cursor-pointer items-center gap-2 px-1 text-sm font-bold">
          <Switch checked={keep} onCheckedChange={setKeep} aria-label="Keep variables between runs" />
          Keep variables
        </label>
        <span className="ml-auto flex items-center gap-2">
          <StatusPill status={status} packages={runner.packages} />
          <Button type="button" size="sm" variant="veda" onClick={() => askVedaAboutRun(code, result)} aria-haspopup="dialog">
            <Sparkles aria-hidden="true" /> Ask Veda about this code
          </Button>
        </span>
      </div>

      {showInput ? (
        <div id="pg-input" className="ink-2 rounded-xl bg-surface p-3">
          <label htmlFor="pg-stdin" className="text-sm font-bold">
            Input for input(): one value per line
          </label>
          <textarea id="pg-stdin" value={input} onChange={(e) => setInput(e.target.value)} rows={3} spellCheck={false} className="ink-2 mt-1 w-full rounded-md bg-card p-2 font-mono text-sm" />
        </div>
      ) : null}

      {/* mobile: switch between editor and output */}
      <div className="grid grid-cols-2 gap-2 md:hidden" role="tablist" aria-label="Playground panes">
        {(["editor", "output"] as const).map((p) => (
          <button
            key={p}
            type="button"
            role="tab"
            aria-selected={pane === p}
            onClick={() => setPane(p)}
            className={cn("ink-2 min-h-11 rounded-lg text-sm font-bold capitalize", pane === p ? "bg-highlight text-on-accent" : "bg-card")}
          >
            {p}
          </button>
        ))}
      </div>

      <div className="grid gap-4 md:grid-cols-2">
        <section aria-label="Code editor" className={cn("ink overflow-hidden rounded-xl shadow-hard", pane !== "editor" && "hidden md:block")}>
          <CodeEditor value={code} onChange={setCode} onRun={run} errorLine={result?.error?.line} ariaLabel="Playground code editor" minHeight={520} maxHeight={520} />
        </section>
        <section aria-label="Output" className={cn("ink min-h-[520px] overflow-hidden rounded-xl bg-card shadow-hard", pane !== "output" && "hidden md:block")}>
          {result ? (
            <RunOutput result={result} onAskVedaWhy={() => askVedaAboutRun(code, result)} />
          ) : (
            <div className="flex h-full min-h-[520px] flex-col items-center justify-center gap-2 p-6 text-center text-muted-foreground">
              <Play className="size-8" aria-hidden="true" />
              <p className="font-bold">Press Run (Ctrl/Cmd+Enter) to see the output here.</p>
              <p className="text-sm">NumPy, Pandas and Matplotlib load automatically the first time you import them.</p>
            </div>
          )}
        </section>
      </div>
    </div>
  );
}
