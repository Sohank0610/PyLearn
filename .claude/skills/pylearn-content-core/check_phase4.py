"""
PyLearn skill checker - Phase 4: pylearn-content-core
Verifies the acceptance items of prompts/04_content_units_1_to_3.md that a script can check.

Usage (from the PyLearn project root):
    python .claude/skills/pylearn-content-core/check_phase4.py          # file + content checks (fast)
    python .claude/skills/pylearn-content-core/check_phase4.py --run    # also runs build/lint/test commands
    python .claude/skills/pylearn-content-core/check_phase4.py --url https://pylearn.vercel.app   # live smoke test
Exit code 0 = all checks passed.
"""
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]          # .claude/skills/<name>/ -> project root
PATHS = ['content/unit-1/features-setup-syntax.json', 'content/unit-1/variables-datatypes-operators.json', 'content/unit-1/conditional-statements.json', 'content/unit-1/looping.json', 'content/unit-1/control-statements.json', 'content/unit-1/strings.json', 'content/unit-1/lists.json', 'content/unit-1/tuples.json', 'content/unit-1/dictionaries.json', 'content/unit-1/functions.json', 'content/unit-2/classes-user-defined-types.json', 'content/unit-2/objects-instances.json', 'content/unit-2/single-inheritance.json', 'content/unit-2/multilevel-inheritance.json', 'content/unit-2/interfaces-polymorphism.json', 'content/unit-3/builtin-modules-importing.json', 'content/unit-3/random-module.json', 'content/unit-3/user-defined-modules.json', 'content/unit-3/packages.json', 'content/unit-3/exception-handling.json', 'scripts/validate-content.ts']
GREPS = []                                    # (file, text that must appear)
COMMANDS = ['npm run validate:content', 'python python-programs/run_all.py']
NO_STATIC = ''                             # text that must NOT appear in .next/static
LIVE_PAGES = ["/", "/learn", "/login"]


def check_paths(results):
    for p in PATHS:
        results.append((f"exists  {p}", (ROOT / p).exists()))


def check_greps(results):
    for f, text in GREPS:
        fp = ROOT / f
        ok = fp.exists() and text in fp.read_text(encoding="utf-8", errors="ignore")
        results.append((f"contains {f} -> {text!r}", ok))


def check_no_secret_in_bundle(results):
    if not NO_STATIC:
        return
    static = ROOT / ".next" / "static"
    if not static.exists():
        results.append(("bundle   .next/static not built yet (run with --run)", False))
        return
    leaked = [p for p in static.rglob("*.js") if NO_STATIC in p.read_text(encoding="utf-8", errors="ignore")]
    results.append((f"bundle   '{NO_STATIC}' absent from client JS", not leaked))


def run_commands(results):
    for cmd in COMMANDS:
        print(f"  running: {cmd} ...", flush=True)
        proc = subprocess.run(cmd, cwd=ROOT, shell=True, capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
        ok = proc.returncode == 0
        if not ok:
            tail = "\n".join((proc.stdout + proc.stderr).strip().splitlines()[-8:])
            print(f"    -> failed:\n{tail}")
        results.append((f"command  {cmd}", ok))


def check_live(results, base):
    for page in LIVE_PAGES:
        try:
            with urllib.request.urlopen(base.rstrip("/") + page, timeout=20) as r:
                results.append((f"live     {page} -> {r.status}", r.status == 200))
        except Exception as e:  # noqa: BLE001
            results.append((f"live     {page} -> {e}", False))


def main():
    results = []
    check_paths(results)
    check_greps(results)
    if "--run" in sys.argv:
        run_commands(results)
    check_no_secret_in_bundle(results)
    if "--url" in sys.argv:
        check_live(results, sys.argv[sys.argv.index("--url") + 1])

    print(f"\nPhase 4 - pylearn-content-core")
    print("-" * 72)
    for label, ok in results:
        print(("PASS  " if ok else "FAIL  ") + label)
    failed = sum(not ok for _, ok in results)
    print("-" * 72)
    print(f"{len(results) - failed}/{len(results)} checks passed")
    if failed:
        print("Fix the FAIL items, then re-run. Manual browser checks are listed in SKILL.md.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
