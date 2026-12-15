# PyLearn: Python programs

One runnable file per syllabus topic (27 in total). Each file contains the same 4 examples as the topic's **Code** tab on [pylearn-demo.vercel.app](https://pylearn-demo.vercel.app), so you can run them on your own PC. Every topic page also has a **Download .py** button for its file.

```
python-programs/
  unit-1/  01_features_setup_syntax.py ... 10_functions.py        (standard library only)
  unit-2/  11_classes_user_defined_types.py ... 15_...py           (standard library only)
  unit-3/  16_builtin_modules_importing.py ... 20_exception_handling.py
  unit-4/  21_tkinter_intro.py, 22_tkinter_widgets.py              (open desktop windows)
  unit-5/  23_statistical_analysis.py ... 27_nlp.py                (optional libraries)
           23_statistical_analysis.ipynb ...                       (Colab notebooks)
  requirements-unit5.txt
  run_all.py
```

## Run one file

```bash
cd python-programs/unit-1
python 04_looping.py
```

Python 3.10 or newer is enough for Units I-IV. **Unit IV** files open a real Tkinter window for each example; close the window to see the next one. (Tkinter needs a desktop, so these files can't run in the browser.)

## Run them all

```bash
python python-programs/run_all.py          # skips the Unit IV GUI files
python python-programs/run_all.py --gui    # also opens the Tkinter windows
```

`run_all.py` prints a table with one row per file:

| Result | Meaning |
|---|---|
| `PASS` | the file ran without errors |
| `PASS*` | it ran, and printed `SKIP` for examples whose libraries aren't installed |
| `GUI` | a Unit IV window file (run with `--gui`) |
| `FAIL` | the file raised an error (it shows the last line of the error) |

With only the standard library installed, every non-GUI file still passes: Unit V examples just print `SKIP: install with pip install ...` and move on.

## Unit V extras

```bash
python -m venv .venv
.venv\Scripts\activate                  # Windows   (macOS/Linux: source .venv/bin/activate)
pip install -r python-programs/requirements-unit5.txt
python -m spacy download en_core_web_sm
```

TensorFlow and PyTorch are large and commented out in the requirements file; install them only if you want to run `26_deep_learning.py`'s last two examples:

```bash
pip install tensorflow-cpu
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

Set `PYLEARN_FAST=1` to skip the slow deep-learning, XGBoost, ELI5, spaCy and Gensim examples:

```bash
set PYLEARN_FAST=1          # Windows (macOS/Linux: export PYLEARN_FAST=1)
python python-programs/unit-5/26_deep_learning.py
```

## Colab

Each Unit V topic also has a notebook (`unit-5/*.ipynb`), and the **Open in Colab** buttons on the website point to these files in the GitHub repository. Colab already includes most libraries; the notebooks install the rest (Gensim, ELI5, the spaCy model) in their first cell.

## Where these files come from

They're generated from `content-src/` together with the website content (`python content-src/build_all.py`), and the build runs every file to check that it prints exactly what the website shows. If you edit an example, edit it in `content-src/` and rebuild, so the website and the files stay in sync.
