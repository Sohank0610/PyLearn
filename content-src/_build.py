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


# Third-party import name -> pip package (Unit V programs check these before each example).
PIP = {
    "numpy": "numpy", "pandas": "pandas", "scipy": "scipy", "statsmodels": "statsmodels",
    "matplotlib": "matplotlib", "seaborn": "seaborn", "plotly": "plotly", "sklearn": "scikit-learn",
    "xgboost": "xgboost", "eli5": "eli5", "nltk": "nltk", "spacy": "spacy", "gensim": "gensim",
    "tensorflow": "tensorflow", "keras": "tensorflow", "torch": "torch",
}
SLOW = {"tensorflow", "keras", "torch", "xgboost", "eli5", "spacy", "gensim"}
CACHE = ROOT / "content-src" / "_cache"


def third_party(code: str) -> list[str]:
    mods = re.findall(r"^\s*(?:import|from)\s+([A-Za-z_]\w*)", code, re.M)
    return sorted({m for m in mods if m in PIP})


def has_multiline_string(code: str) -> bool:
    import tokenize
    try:
        for tok in tokenize.generate_tokens(io.StringIO(code).readline):
            if tok.type == tokenize.STRING and tok.start[0] != tok.end[0]:
                return True
    except tokenize.TokenError:
        return True
    return False


def file_stem(t: dict, order: int) -> str:
    return f"{order:02d}_{t['id'].replace('-', '_')}"


GUARD = """import importlib.util
import os

PIP_NAMES = {pip!r}
SLOW = set({slow!r})


def have(*modules):
    \"\"\"True if every module is installed; otherwise print how to get it and skip the example.\"\"\"
    if os.environ.get("PYLEARN_FAST") == "1" and SLOW.intersection(modules):
        print("SKIP: slow example (PYLEARN_FAST=1 is set)")
        return False
    missing = [m for m in modules if importlib.util.find_spec(m) is None]
    if missing:
        print("SKIP: install with pip install " + " ".join(sorted({{PIP_NAMES[m] for m in missing}})))
        return False
    return True

"""


def program_text(t: dict, order: int, sub_points: list[str]) -> str:
    fname = file_stem(t, order) + ".py"
    unit = t["unit"]
    how = f"python {fname}"
    if unit == 4:
        how += "   (opens a desktop window for each example; close it to see the next)"
    if unit == 5:
        how += "   (examples whose libraries are missing print SKIP; set PYLEARN_FAST=1 to skip the slow ones)"
    head = (
        f'"""\nPyLearn - Unit {["", "I", "II", "III", "IV", "V"][unit]}: {UNIT_NAMES[unit]}\n'
        f"Topic {order}: {t['title']}\nSub-points: {', '.join(sub_points)}\n"
        f"How to run: {how}\n"
        f"These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/{unit}/{t['id']}).\n"
    )
    if unit == 5:
        head += "Install the libraries with: pip install -r ../requirements-unit5.txt\n"
    head += '"""\n'
    parts = [head]
    if unit == 5:
        used = sorted({m for ex in t["examples"] for m in third_party(ex["code"])})
        parts.append(GUARD.format(pip={m: PIP[m] for m in used}, slow=sorted(SLOW.intersection(used))))
    for i, ex in enumerate(t["examples"], 1):
        parts.append(f"\n# Example {i}: {ex['title']}\nprint(\"--- Example {i}: {ex['title']} ---\")\n")
        if ex.get("stdin"):
            parts.append(FAKE_INPUT.format(values=ex["stdin"]))
        code = ex["code"].strip("\n")
        mods = third_party(code) if unit == 5 else []
        if mods:
            parts.append(f"if have({', '.join(repr(m) for m in mods)}):\n")
            parts.append("\n".join(("    " + line) if line.strip() else "" for line in code.split("\n")) + "\n")
        else:
            parts.append(code + "\n")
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


def notebook(t: dict, order: int) -> dict:
    """A Colab notebook with the topic's examples (Unit V 'Open in Colab' links)."""
    def md(text):
        return {"cell_type": "markdown", "metadata": {}, "source": text}

    def code(text):
        return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": text}

    used = sorted({m for ex in t["examples"] for m in third_party(ex["code"])})
    cells = [md(f"# PyLearn - {t['title']}\n\nUnit V examples from pylearn-demo.vercel.app/learn/5/{t['id']}. Run each cell with Shift+Enter.")]
    extra = [PIP[m] for m in used if m in ("gensim", "eli5")]
    setup = []
    if extra:
        setup.append(f"!pip install -q {' '.join(sorted(set(extra)))}")
    if "spacy" in used:
        setup.append("!python -m spacy download en_core_web_sm -q")
    if setup:
        cells.append(code("\n".join(setup)))
    for i, ex in enumerate(t["examples"], 1):
        cells.append(md(f"## Example {i}: {ex['title']}\n\n{ex['explain']}"))
        cells.append(code(ex["code"]))
    return {
        "nbformat": 4, "nbformat_minor": 5,
        "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}},
        "cells": cells,
    }


def split_sections(output: str) -> dict[int, str]:
    sections, current, buf = {}, None, []
    for line in norm(output).split("\n"):
        m = re.match(r"^--- Example (\d+): .* ---$", line)
        if m:
            if current is not None:
                sections[current] = norm("\n".join(buf))
            current, buf = int(m.group(1)), []
        else:
            buf.append(line)
    if current is not None:
        sections[current] = norm("\n".join(buf))
    return sections


# ---------------------------------------------------------------- images

def compress_png(src: Path, dest: Path, max_kb: int = 80):
    from PIL import Image
    img = Image.open(src).convert("RGB")
    if img.width != 800:
        img = img.resize((800, round(img.height * 800 / img.width)), Image.LANCZOS)
    for colors in (128, 96, 64, 48, 32):
        q = img.quantize(colors=colors, method=Image.Quantize.FASTOCTREE)
        q.save(dest, optimize=True)
        if dest.stat().st_size <= max_kb * 1024:
            return
    raise ContentError(f"{dest.name} is still over {max_kb} KB")


def run_local(code: str, stdin, image_dest: Path | None) -> str:
    """Run a non-browser example here (Unit V env), capturing a matplotlib/plotly figure if asked."""
    import warnings
    warnings.filterwarnings("ignore")
    figs = []
    restore = None
    try:
        import plotly.basedatatypes as bd
        orig = bd.BaseFigure.show
        bd.BaseFigure.show = lambda self, *a, **k: figs.append(self)
        restore = (bd, orig)
    except ImportError:
        pass
    try:
        output = run(code, stdin)
        if image_dest is not None:
            tmp = image_dest.with_suffix(".raw.png")
            if figs:
                figs[-1].write_image(str(tmp), width=800, height=480, scale=1)
            else:
                import matplotlib.pyplot as plt
                if not plt.get_fignums():
                    raise ContentError("image requested but the code drew no figure")
                fig = plt.figure(plt.get_fignums()[-1])
                fig.savefig(tmp, dpi=800 / fig.get_figwidth(), bbox_inches=None)
            compress_png(tmp, image_dest)
            tmp.unlink()
        return output
    finally:
        try:
            import matplotlib.pyplot as plt
            plt.close("all")
        except ImportError:
            pass
        if restore:
            restore[0].BaseFigure.show = restore[1]


# ---------------------------------------------------------------- build

def build(t: dict, *, order: int, sub_points: list[str], write: bool = True) -> dict:
    problems: list[str] = []
    warnings: list[str] = []
    slug = t["id"]
    unit = t["unit"]
    stem = file_stem(t, order)
    CACHE.mkdir(exist_ok=True)

    for n, ex in enumerate(t["examples"], 1):
        ex.setdefault("runnable", True)
        local = ex.pop("_local", False)
        want_image = ex.pop("_image", False)
        gui_output = ex.pop("_output", None)
        if unit == 5 and has_multiline_string(ex["code"]):
            problems.append(f"example '{ex['title']}' has a multi-line string (breaks the indented .py guard); use \\n escapes")
        image_dest = ROOT / "public" / "plots" / f"unit-{unit}" / f"{slug}-{n}.png" if want_image else None
        try:
            if ex["runnable"]:
                ex["expectedOutput"] = run(ex["code"], ex.get("stdin"))
                if image_dest:
                    image_dest.parent.mkdir(parents=True, exist_ok=True)
                    run_local(ex["code"], ex.get("stdin"), image_dest)
            elif local:
                key = __import__("hashlib").sha256((ex["code"] + repr(ex.get("stdin")) + repr(want_image)).encode()).hexdigest()
                cache_file = CACHE / f"{slug}-{n}.json"
                cached = json.loads(cache_file.read_text(encoding="utf-8")) if cache_file.exists() else {}
                if cached.get("hash") == key and (not image_dest or image_dest.exists()):
                    ex["expectedOutput"] = cached["output"]
                else:
                    print(f"  running {slug} example {n} locally ...", flush=True)
                    if image_dest:
                        image_dest.parent.mkdir(parents=True, exist_ok=True)
                    ex["expectedOutput"] = run_local(ex["code"], ex.get("stdin"), image_dest)
                    cache_file.write_text(json.dumps({"hash": key, "output": ex["expectedOutput"]}, ensure_ascii=False, indent=1), encoding="utf-8")
                if unit == 5 and not ex.get("colab"):
                    ex["colab"] = f"python-programs/unit-5/{stem}.ipynb"
            else:
                if gui_output is None:
                    raise ContentError("non-runnable example needs local=True or output=...")
                ex["expectedOutput"] = gui_output
            if image_dest:
                ex["image"] = f"/plots/unit-{unit}/{image_dest.name}"
        except Exception as e:  # noqa: BLE001
            problems.append(f"example '{ex['title']}' raised {type(e).__name__}: {e}")
            ex.setdefault("expectedOutput", "")
        if unit == 4 and not ex.get("preview"):
            problems.append(f"Unit IV example '{ex['title']}' needs a window preview")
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
        out = ROOT / "content" / f"unit-{unit}" / f"{slug}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(ordered, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        prog = ROOT / "python-programs" / f"unit-{unit}" / f"{stem}.py"
        text = program_text(ordered, order, sub_points)
        prog.write_text(text, encoding="utf-8")
        compile(text, str(prog), "exec")
        if unit == 5:
            (prog.parent / f"{stem}.ipynb").write_text(json.dumps(notebook(ordered, order), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        if unit != 4:   # Unit IV opens windows; it is compiled, not run
            env = dict(__import__("os").environ, MPLBACKEND="Agg", PYLEARN_FAST="1", PYTHONIOENCODING="utf-8")
            proc = subprocess.run([sys.executable, prog.name], cwd=prog.parent, capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", timeout=300, env=env)
            if proc.returncode != 0:
                raise ContentError(f"{slug}: {prog.name} failed: {proc.stderr.strip().splitlines()[-1:]}")
            if unit == 5:
                got = split_sections(proc.stdout)
                for n, ex in enumerate(ordered["examples"], 1):
                    if ex["runnable"] and got.get(n) != norm(ex["expectedOutput"]):
                        raise ContentError(f"{slug}: {prog.name} example {n} output differs from the website")
            elif norm(proc.stdout) != expected_program_output(ordered):
                raise ContentError(f"{slug}: {prog.name} output differs from the website examples")

    for w in warnings:
        print(f"  warn {slug}: {w}")
    return ordered
