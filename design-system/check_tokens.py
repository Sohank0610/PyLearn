"""
PyLearn design system contrast checks.

  python check_tokens.py
1. Resolves design-tokens.json (light and .dark).
2. Checks WCAG 2.1 contrast for every text/background pair the screens use
   (4.5:1 for body text, 3:1 for large text and UI outlines). Exit 1 on failure.
(The Tailwind theme and app variables are written by build_app_css.py.)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
T = json.loads((HERE / "design-tokens.json").read_text(encoding="utf-8"))


def lookup(path):
    node = T
    for k in path.split("."):
        node = node[k]
    return node["$value"]


def resolve(v):
    while isinstance(v, str) and v.startswith("{"):
        v = lookup(v[1:-1])
    return v


def color(theme, name):
    if theme == "dark":
        d = T["dark"]["semantic"]["color"].get(name)
        if d:
            return resolve(d["$value"])
    return resolve(T["semantic"]["color"][name]["$value"])


def lum(hexv):
    h = hexv.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


# (foreground token, background token, minimum, what it is)
PAIRS = [
    ("foreground", "background", 4.5, "body text on page"),
    ("muted-foreground", "background", 4.5, "secondary text on page"),
    ("muted-foreground", "surface", 4.5, "secondary text on cards"),
    ("primary-foreground", "primary", 4.5, "primary button label"),
    ("accent-foreground", "accent", 4.5, "teal button / badge label"),
    ("highlight-foreground", "highlight", 4.5, "mustard active nav / pill"),
    ("veda-foreground", "veda", 4.5, "Veda button / pill label"),
    ("on-accent", "unit-5", 4.5, "Unit V badge"),
    ("on-accent", "unit-3", 4.5, "Unit III badge"),
    ("foreground", "success-soft", 4.5, "success message box"),
    ("foreground", "warning-soft", 4.5, "warning / demo banner box"),
    ("success-text", "surface", 4.5, "PASS label on cards"),
    ("danger-text", "surface", 4.5, "FAIL label on cards"),
    ("foreground", "danger-soft", 4.5, "error message box"),
    ("code-fg", "code-bg", 4.5, "code text"),
    ("code-keyword", "code-bg", 4.5, "code keyword"),
    ("code-function", "code-bg", 4.5, "code function"),
    ("code-string", "code-bg", 4.5, "code string"),
    ("code-number", "code-bg", 4.5, "code number"),
    ("code-comment", "code-bg", 4.5, "code comment"),
    ("outline", "background", 3.0, "3px outline vs page"),
    ("outline", "surface", 3.0, "3px outline vs card"),
]
DARK_ONLY_SKIP = {"primary-foreground", "accent-foreground", "highlight-foreground"}  # accents keep ink labels in dark


def main():
    fails = 0
    for theme in ("light", "dark"):
        print(f"\n{theme.upper()}")
        print(f"{'pair':58} {'ratio':>6}  min  result")
        for fg, bg, need, what in PAIRS:
            f, b = color(theme, fg), color(theme, bg)
            if theme == "dark" and fg in DARK_ONLY_SKIP:
                f = color("light", fg)
            r = ratio(f, b)
            ok = r >= need
            fails += not ok
            print(f"{what + f' ({fg} on {bg})':58} {r:6.2f}  {need:.1f}  {'PASS' if ok else 'FAIL'}")

    print(f"\n{fails} contrast failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
