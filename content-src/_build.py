"""
PyLearn content builder.

Each topic is authored as a Python file in content-src/unit_N/<slug>.py that calls build(TOPIC).
build() never trusts hand-typed output:
  - every runnable example is executed, and its real output becomes expectedOutput
  - every "output" practice answer is computed by running the snippet
  - every coding solution must pass all its tests and the starter must fail at least one
  - the content rules of prompts/04 section 1 are checked (counts, lengths, tips, hints, docstrings)
Then it writes content/unit-N/<slug>.json and python-programs/unit-N/NN_<slug>.py, and runs that
.py file to prove it prints exactly what the website shows.

Usage:  python content-src/build_all.py [slug ...]
"""
from __future__ import annotations

import ast
import contextlib
import io
import json
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UNIT_NAMES = {
    1: "Introduction to Python",
    2: "Classes, Objects & Inheritance",
    3: "Modules, Packages & Exceptions",
    4: "GUI Programming",
    5: "Python Libraries",
}
TIP = "💡 Interview tip"


class ContentError(Exception):
    pass


# ---------------------------------------------------------------- running code

def norm(s: str) -> str:
    return "\n".join(line.rstrip() for line in s.replace("\r\n", "\n").rstrip().split("\n"))


def run(code: str, stdin: list[str] | None = None) -> str:
    """Run like the browser runner: input() reads from stdin and echoes prompt + value + newline."""
    feed = list(stdin or [])
    buf = io.StringIO()

    def fake_input(prompt=""):
        if not feed:
            raise ContentError("example needs more stdin values")
        v = feed.pop(0)
        buf.write(f"{prompt}{v}\n")
        return v

    g = {"__name__": "__main__", "input": fake_input}
    with contextlib.redirect_stdout(buf):
        exec(compile(code, "<exec>", "exec"), g)
    return norm(buf.getvalue())


def parse_args(src: str):
    if not src.strip():
        return ()
    v = ast.literal_eval(src)
    return v if isinstance(v, tuple) else (v,)


def same(a, b) -> bool:
    if isinstance(a, bool) or isinstance(b, bool):
        return a == b and type(a) is type(b)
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


def test_results(code: str, fn_name: str, tests: list[dict]) -> list[bool]:
    g: dict = {"__name__": "__main__"}
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(code, "<exec>", "exec"), g)
    except Exception:  # noqa: BLE001
        return [False] * len(tests)
    out = []
    for t in tests:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                got = g[fn_name](*parse_args(t["input"]))
            out.append(same(got, ast.literal_eval(t["output"])))
        except Exception:  # noqa: BLE001
            out.append(False)
    return out


# ---------------------------------------------------------------- rules

def words(md: str) -> int:
    md = re.sub(r"```.*?```", " ", md, flags=re.S)
    return len(re.findall(r"[A-Za-z0-9₹'’]+", md))


def check_rules(t: dict, problems: list[str], warnings: list[str]):
    th = t["theory"]
    n = len(th["sections"])
    if not 3 <= n <= 6:
        problems.append(f"theory has {n} sections (want 3-6)")
    for s in th["sections"]:
        w = words(s["body"])
        if w < 60 or w > 230:
            problems.append(f"section '{s['heading']}' has {w} words (want 80-180)")
        elif not 80 <= w <= 180:
            warnings.append(f"section '{s['heading']}' has {w} words (target 80-180)")
        if not s.get("code"):
            problems.append(f"section '{s['heading']}' has no syntax snippet")
    for key, lo, hi in [("keyPoints", 5, 8), ("commonMistakes", 3, 5)]:
        if not lo <= len(th[key]) <= hi:
            problems.append(f"{key}: {len(th[key])} (want {lo}-{hi})")
    if not 3 <= len(t["vedaHints"]) <= 5:
        problems.append(f"vedaHints: {len(t['vedaHints'])} (want 3-5)")

    if len(t["examples"]) != 4:
        problems.append(f"{len(t['examples'])} examples (want 4)")
    for ex in t["examples"]:
        lines = ex["code"].strip("\n").count("\n") + 1
        if not 4 <= lines <= 26:
            problems.append(f"example '{ex['title']}' has {lines} lines (want 5-25)")

    kinds = [p["type"] for p in t["practice"]]
    for k, want in [("mcq", 4), ("output", 3), ("fill", 3)]:
        if kinds.count(k) != want:
            problems.append(f"practice {k}: {kinds.count(k)} (want {want})")
    for p in t["practice"]:
        if p["type"] == "mcq" and len(p.get("options", [])) != 4:
            problems.append(f"mcq '{p['q'][:40]}' needs 4 options")
        if p["type"] == "mcq" and p["answer"] not in p.get("options", []):
            problems.append(f"mcq '{p['q'][:40]}' answer is not an option")
        if p["type"] == "fill" and p.get("code", "").count("____") != 1:
            problems.append(f"fill '{p['q'][:40]}' needs exactly one ____")
        if p["type"] == "output":
            lines = p["code"].strip().count("\n") + 1
            if not 2 <= lines <= 8:
                warnings.append(f"output snippet '{p['q'][:40]}' has {lines} lines (target 3-8)")

    levels = [q["level"] for q in t["interview"]]
    for lv, want in [("basic", 4), ("intermediate", 4), ("advanced", 2)]:
        if levels.count(lv) != want:
            problems.append(f"interview {lv}: {levels.count(lv)} (want {want})")
    for q in t["interview"]:
        if TIP not in q["a"].strip().split("\n")[-1]:
            problems.append(f"interview '{q['q'][:40]}' must end with a '{TIP}' line")
        w = words(q["a"])
        if not 30 <= w <= 190:
            problems.append(f"interview '{q['q'][:40]}' answer has {w} words (want 40-150)")
        elif not 40 <= w <= 150:
            warnings.append(f"interview '{q['q'][:40]}' answer has {w} words (target 40-150)")

    diffs = [c["difficulty"] for c in t["coding"]]
    if diffs != ["easy", "medium", "hard"]:
        problems.append(f"coding difficulties {diffs} (want easy, medium, hard)")
    for c in t["coding"]:
        if len(c["tests"]) != 5 or sum(not x["hidden"] for x in c["tests"]) != 2:
            problems.append(f"coding '{c['id']}' needs 5 tests (2 visible + 3 hidden)")
        if len(c["hints"]) != 2:
            problems.append(f"coding '{c['id']}' needs 2 hints")
        if '"""' not in c["starter"]:
            problems.append(f"coding '{c['id']}' starter needs a docstring")
        if f"def {c['functionName']}(" not in c["starter"]:
            problems.append(f"coding '{c['id']}' starter must define {c['functionName']}()")


# ---------------------------------------------------------------- python-programs file

FAKE_INPUT = '''# This demo reads its input() values from a list so it runs without typing.
# Delete these lines to type your own values instead.
_demo_inputs = iter({values!r})


def input(prompt=""):
    value = next(_demo_inputs)
    print(f"{{prompt}}{{value}}")
    return value

'''


def program_text(t: dict, order: int, sub_points: list[str]) -> str:
    fname = f"{order:02d}_{t['id'].replace('-', '_')}.py"
    head = (
        f'"""\nPyLearn - Unit {["", "I", "II", "III", "IV", "V"][t["unit"]]}: {UNIT_NAMES[t["unit"]]}\n'
        f"Topic {order}: {t['title']}\nSub-points: {', '.join(sub_points)}\n"
        f"How to run: python {fname}\n"
        f"These are the 4 examples from the PyLearn website (pylearn.vercel.app/learn/{t['unit']}/{t['id']}).\n"
        f'"""\n'
    )
    parts = [head]
    for i, ex in enumerate(t["examples"], 1):
        parts.append(f"\n# Example {i}: {ex['title']}\nprint(\"--- Example {i}: {ex['title']} ---\")\n")
        if ex.get("stdin"):
            parts.append(FAKE_INPUT.format(values=ex["stdin"]))
        parts.append(ex["code"].strip("\n") + "\n")
        if ex.get("stdin"):
            parts.append("del input  # back to the real input()\n")
    return "".join(parts)


def expected_program_output(t: dict) -> str:
    chunks = []
    for i, ex in enumerate(t["examples"], 1):
        chunks.append(f"--- Example {i}: {ex['title']} ---")
        if ex["expectedOutput"]:
            chunks.append(ex["expectedOutput"])
    return norm("\n".join(chunks))


# ---------------------------------------------------------------- build

def build(t: dict, *, order: int, sub_points: list[str], write: bool = True) -> dict:
    problems: list[str] = []
    warnings: list[str] = []
    slug = t["id"]

    for ex in t["examples"]:
        ex.setdefault("runnable", True)
        if ex["runnable"]:
            try:
                ex["expectedOutput"] = run(ex["code"], ex.get("stdin"))
            except Exception as e:  # noqa: BLE001
                problems.append(f"example '{ex['title']}' raised {type(e).__name__}: {e}")
                ex["expectedOutput"] = ""
    for p in t["practice"]:
        if p["type"] == "output":
            try:
                got = run(p["code"])
            except Exception as e:  # noqa: BLE001
                problems.append(f"output question '{p['q'][:40]}' raised {type(e).__name__}: {e}")
                got = ""
            if p.get("answer") not in (None, got):
                problems.append(f"output question '{p['q'][:40]}': written answer {p['answer']!r} but code prints {got!r}")
            p["answer"] = got
        if p["type"] == "fill" and p.get("runs", True):
            try:
                run(p["code"].replace("____", p["answer"]))
            except Exception as e:  # noqa: BLE001
                problems.append(f"fill '{p['q'][:40]}' with answer {p['answer']!r} raised {type(e).__name__}: {e}")
        p.pop("runs", None)

    for c in t["coding"]:
        res = test_results(c["solution"], c["functionName"], c["tests"])
        if not all(res):
            problems.append(f"coding '{c['id']}' solution passes {sum(res)}/{len(res)}")
        if all(test_results(c["starter"], c["functionName"], c["tests"])):
            problems.append(f"coding '{c['id']}' starter passes every test (it should fail at least one)")

    check_rules(t, problems, warnings)

    ordered = {k: t[k] for k in ["id", "unit", "title", "hours", "subPoints", "theory", "examples", "practice", "interview", "coding", "vedaHints"]}
    for ex in ordered["examples"]:
        for k in list(ex):
            if ex[k] is None:
                del ex[k]

    if problems:
        raise ContentError(f"{slug}:\n  - " + "\n  - ".join(problems))

    if write:
        out = ROOT / "content" / f"unit-{t['unit']}" / f"{slug}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(ordered, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        prog = ROOT / "python-programs" / f"unit-{t['unit']}" / f"{order:02d}_{slug.replace('-', '_')}.py"
        prog.write_text(program_text(ordered, order, sub_points), encoding="utf-8")
        proc = subprocess.run([sys.executable, prog.name], cwd=prog.parent, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=60)
        if proc.returncode != 0:
            raise ContentError(f"{slug}: {prog.name} failed: {proc.stderr.strip().splitlines()[-1:]}")
        if norm(proc.stdout) != expected_program_output(ordered):
            raise ContentError(f"{slug}: {prog.name} output differs from the website examples")

    for w in warnings:
        print(f"  warn {slug}: {w}")
    return ordered
