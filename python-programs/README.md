# PyLearn — Python Programs

There is one runnable program for each of the 27 syllabus topics. The website's **Code** tab uses the same examples, so the files and the site stay in sync.

| Folder | Unit | Needs |
|---|---|---|
| `unit-1/` | I: Introduction to Python (10 files) | Python 3.10+ only |
| `unit-2/` | II: Classes, Objects & Inheritance (5) | Python only |
| `unit-3/` | III: Modules, Packages & Exceptions (5) | Python only |
| `unit-4/` | IV: GUI Programming, Tkinter (2) | Python with Tkinter (included on Windows); opens a window |
| `unit-5/` | V: Python Libraries (5) | `pip install -r requirements-unit5.txt` (optional; missing libraries are skipped) |

## Run
```bash
python unit-1/04_looping.py          # one topic
python run_all.py                    # all non-GUI files, with a PASS/SKIP/FAIL table
python run_all.py --gui              # also opens the Tkinter windows (they auto-close after 30s)
pip install -r requirements-unit5.txt   # unlock all Unit V examples
```
`PASS*` means the file ran, but skipped an optional library that isn't installed.
