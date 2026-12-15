"""Small helpers so topic sources read like the content, not like JSON."""
from textwrap import dedent


def _c(s: str) -> str:
    return dedent(s).strip("\n")


def _t(s: str) -> str:
    """Prose: dedent and trim; paragraphs stay separated by blank lines."""
    return dedent(s).strip()


def sec(heading, body, code, diagram=None):
    d = {"heading": heading, "body": _t(body), "code": _c(code)}
    if diagram:
        d["diagram"] = _c(diagram)
    return d


def theory(intro, sections, key_points, mistakes):
    return {"intro": _t(intro), "sections": sections, "keyPoints": key_points, "commonMistakes": mistakes}


def ex(title, code, explain, stdin=None, runnable=True, colab=None, local=False, image=False, preview=None, output=None):
    """
    runnable=True : runs in the browser; expectedOutput comes from running it here.
    local=True    : can't run in the browser (TensorFlow, spaCy, ...), so it's run here with the
                    Unit V environment and its real output is stored (cached by code hash).
    image=True    : save the figure the code draws to public/plots/unit-N/<slug>-<n>.png.
    output="..."  : for GUI examples (Tkinter) that can't be run by the builder: a description.
    preview={...} : Tkinter window mock (title, width, height, widgets).
    """
    d = {"title": title, "code": _c(code), "explain": _t(explain), "runnable": runnable}
    if stdin:
        d["stdin"] = stdin
    if colab:
        d["colab"] = colab
    if local:
        d["_local"] = True
    if image:
        d["_image"] = True
    if preview:
        d["preview"] = preview
    if output is not None:
        d["_output"] = _t(output)
    return d


def window(title, width, height, *widgets):
    """Tkinter preview: widgets are (type, text, row, col) or (type, text, row, col, colspan)."""
    ws = []
    for w in widgets:
        item = {"type": w[0], "text": w[1], "row": w[2], "col": w[3]}
        if len(w) > 4:
            item["colspan"] = w[4]
        ws.append(item)
    return {"title": title, "width": width, "height": height, "widgets": ws}


def mcq(q, options, answer, explain):
    return {"type": "mcq", "q": q, "options": options, "answer": answer, "explain": _t(explain)}


def out(q, code, explain):
    """Predict-the-output question; the answer is computed by running the code."""
    return {"type": "output", "q": q, "code": _c(code), "explain": _t(explain)}


def fill(q, code, answer, explain, runs=True):
    """Fill-in-the-blank; with runs=True the code (blank filled) must execute without errors."""
    return {"type": "fill", "q": q, "code": _c(code), "answer": answer, "explain": _t(explain), "runs": runs}


def iv(level, q, a):
    return {"level": level, "q": q, "a": _t(a)}


def prob(id, title, difficulty, statement, fn, starter, tests, hints, solution):
    """tests: 5 (input, output) pairs; the first 2 are visible, the last 3 hidden."""
    return {
        "id": id,
        "title": title,
        "difficulty": difficulty,
        "statement": _t(statement),
        "functionName": fn,
        "starter": _c(starter) + "\n",
        "tests": [{"input": i, "output": o, "hidden": n >= 2} for n, (i, o) in enumerate(tests)],
        "hints": hints,
        "solution": _c(solution) + "\n",
    }


def topic(unit, theory_, examples, practice, interview, coding, veda_hints):
    return {
        "unit": unit,
        "theory": theory_,
        "examples": examples,
        "practice": practice,
        "interview": interview,
        "coding": coding,
        "vedaHints": veda_hints,
    }
