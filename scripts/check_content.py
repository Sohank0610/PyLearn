"""
PyLearn content checker: runs what the browser would run, for every content/unit-*/*.json file.

- Each runnable example: its output must equal expectedOutput (trailing whitespace ignored per line;
  input() echoes "prompt + value" like the in-browser runner, reading from the example's "stdin").
- Each coding problem: the reference solution must pass all tests, and the starter code must fail at least one.
- Each practice "output" question: running its code must print the stated answer.
- Counts: 4 examples, 10 practice (4 mcq / 3 output / 3 fill), 10 interview (4 / 4 / 2), 3 coding (easy/medium/hard, 5 tests: 2 visible + 3 hidden).

Usage:  python scripts/check_content.py [content/unit-1/looping.json ...]
Examples that need libraries you don't have installed (numpy, ...) are reported as SKIP, not failures.
Exit code 0 = everything passed.
"""
import ast
import contextlib
import io
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = {"examples": 4, "practice": {"mcq": 4, "output": 3, "fill": 3}, "interview": {"basic": 4, "intermediate": 4, "advanced": 2}}


def norm(s: str) -> str:
    return "\n".join(line.rstrip() for line in s.replace("\r\n", "\n").rstrip().split("\n"))


def run(code, stdin=None):
    feed = list(stdin or [])
    buf = io.StringIO()

    def fake_input(prompt=""):
        if not feed:
            raise RuntimeError("This example needs input: type values in the Input box")
        v = feed.pop(0)
        buf.write(f"{prompt}{v}\n")
        return v

    g = {"__name__": "__main__", "input": fake_input}
    with contextlib.redirect_stdout(buf):
        exec(compile(code, "<example>", "exec"), g)
    return buf.getvalue(), g


def same(a, b):
    if isinstance(a, float) or isinstance(b, float):
        try:
            return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)
        except TypeError:
            return False
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return type(a) is type(b) and len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    return a == b


def parse_args(src):
    """Same rule as the browser runner: a tuple literal is the argument list, anything else is one argument."""
    if not src.strip():
        return ()
    v = ast.literal_eval(src)
    return v if isinstance(v, tuple) else (v,)


def run_tests(code, fn_name, tests):
    try:
        _, g = run(code)
        fn = g[fn_name]
    except Exception as e:  # noqa: BLE001
        return [False] * len(tests), f"{type(e).__name__}: {e}"
    results = []
    for t in tests:
        try:
            args = parse_args(t["input"])
            with contextlib.redirect_stdout(io.StringIO()):
                got = fn(*args)
            results.append(same(got, ast.literal_eval(t["output"])))
        except Exception:  # noqa: BLE001
            results.append(False)
    return results, None


def check_file(path: Path):
    rows = []
    data = json.loads(path.read_text(encoding="utf-8"))
    rel = path.relative_to(ROOT).as_posix()

    # counts
    rows.append((f"{rel}: {len(data['examples'])} examples", len(data["examples"]) >= TARGET["examples"]))
    for kind, want in TARGET["practice"].items():
        n = sum(p["type"] == kind for p in data["practice"])
        rows.append((f"{rel}: practice {kind} = {n} (want {want})", n == want))
    for lvl, want in TARGET["interview"].items():
        n = sum(q["level"] == lvl for q in data["interview"])
        rows.append((f"{rel}: interview {lvl} = {n} (want {want})", n == want))
    diffs = [c["difficulty"] for c in data["coding"]]
    rows.append((f"{rel}: coding difficulties {diffs}", sorted(diffs) == ["easy", "hard", "medium"]))

    for ex in data["examples"]:
        label = f"{rel}: example '{ex['title']}'"
        if not ex["runnable"]:
            rows.append((label + " (not runnable, expectedOutput present)", bool(ex["expectedOutput"].strip())))
            continue
        try:
            out, _ = run(ex["code"], ex.get("stdin"))
        except ModuleNotFoundError as e:
            rows.append((label + f" SKIP ({e.name} not installed)", None))
            continue
        except Exception as e:  # noqa: BLE001
            rows.append((label + f" raised {type(e).__name__}: {e}", False))
            continue
        ok = norm(out) == norm(ex["expectedOutput"])
        rows.append((label + (" matches expected output" if ok else " OUTPUT DIFFERS"), ok))
        if not ok:
            print(f"--- got ---\n{norm(out)}\n--- expected ---\n{norm(ex['expectedOutput'])}")

    for i, p in enumerate(data["practice"], 1):
        if p["type"] == "output":
            try:
                out, _ = run(p["code"])
                lines = norm(out).split("\n")
                ok = norm(p["answer"]) in (norm(out), lines[-1].strip())
            except Exception as e:  # noqa: BLE001
                ok = False
                out = f"{type(e).__name__}: {e}"
            rows.append((f"{rel}: practice {i} (output) answer {p['answer']!r}", ok))

    for c in data["coding"]:
        tests = c["tests"]
        vis = sum(not t["hidden"] for t in tests)
        rows.append((f"{rel}: coding '{c['id']}' has 5 tests (2 visible + 3 hidden)", len(tests) == 5 and vis == 2))
        res, err = run_tests(c["solution"], c["functionName"], tests)
        rows.append((f"{rel}: coding '{c['id']}' solution passes {sum(res)}/{len(res)}" + (f" ({err})" if err else ""), all(res)))
        res, _ = run_tests(c["starter"], c["functionName"], tests)
        rows.append((f"{rel}: coding '{c['id']}' starter fails at least one test", not all(res)))
    return rows


def main():
    files = [Path(a).resolve() for a in sys.argv[1:]] or sorted((ROOT / "content").glob("unit-*/*.json"))
    rows = []
    for f in files:
        rows += check_file(f)
    failed = 0
    for label, ok in rows:
        print(("SKIP  " if ok is None else "PASS  " if ok else "FAIL  ") + label)
        failed += ok is False
    print(f"\n{len(rows) - failed}/{len(rows)} checks passed in {len(files)} file(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
