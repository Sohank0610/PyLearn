"""
PyLearn - run every topic program and report PASS / SKIP / FAIL.

Usage:  python run_all.py            (skips Unit IV GUI files)
        python run_all.py --gui      (also opens the Tkinter windows; close each one)
        set PYLEARN_FAST=1 first to skip the slow deep-learning examples
A file "passes" when it exits with code 0. It is marked SKIP (not FAIL)
when it printed "SKIP:" because an optional Unit V library is missing.
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).parent
include_gui = "--gui" in sys.argv
# plots are drawn off-screen (no windows to close) and output is UTF-8 on every OS
ENV = dict(os.environ, MPLBACKEND="Agg", PYTHONIOENCODING="utf-8")


def main() -> int:
    files = sorted(p for p in ROOT.glob("unit-*/[0-9]*.py"))
    rows, failed = [], 0
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        if f.parent.name == "unit-4" and not include_gui:
            rows.append((rel, "GUI", "-", "run with --gui"))
            continue
        start = time.perf_counter()
        try:
            proc = subprocess.run([sys.executable, f.name], cwd=f.parent, capture_output=True,
                                  text=True, timeout=600, encoding="utf-8", errors="replace", env=ENV)
            ms = int((time.perf_counter() - start) * 1000)
            if proc.returncode != 0:
                failed += 1
                last = (proc.stderr.strip().splitlines() or ["?"])[-1]
                rows.append((rel, "FAIL", ms, last[:60]))
            elif "SKIP:" in proc.stdout:
                n = proc.stdout.count("SKIP:")
                rows.append((rel, "PASS*", ms, f"{n} optional lib(s) skipped"))
            else:
                rows.append((rel, "PASS", ms, ""))
        except subprocess.TimeoutExpired:
            failed += 1
            rows.append((rel, "FAIL", 120000, "timeout"))

    print(f"{'File':45} {'Result':6} {'ms':>6}  Note")
    print("-" * 80)
    for rel, res, ms, note in rows:
        print(f"{rel:45} {res:6} {ms!s:>6}  {note}")
    print("-" * 80)
    print(f"{len(rows)} files, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
