# content-src: where topic content is written

Each topic is a Python file (`unit_N/<slug_with_underscores>.py`) built with the helpers in `_dsl.py`. The builder turns it into the website JSON and the matching program file:

```bash
python content-src/build_all.py                 # every topic
python content-src/build_all.py looping nlp     # just these
```

For each topic, `_build.py`:

- runs every runnable example and stores its **real** output as `expectedOutput`
- runs "predict the output" questions to compute their answers
- checks that every coding solution passes its tests and every starter fails at least one
- enforces the content rules (counts, lengths, interview tips, 2 hints, docstrings)
- writes `content/unit-N/<slug>.json` and `python-programs/unit-N/NN_<slug>.py`, then runs that file to prove it prints what the website shows (Unit IV is compiled only, because it opens windows)
- Unit V only: writes a Colab notebook (`.ipynb`) next to the program

## Unit V needs its own environment

Unit V's runnable examples must print exactly what the browser prints, so they're built with the **same library versions as Pyodide 0.27.7** (numpy 2.0.2, pandas 2.2.3, scipy 1.14.1, statsmodels 0.14.4, matplotlib 3.8.4, scikit-learn 1.6.1, nltk 3.8.1). The same environment also has the libraries that can't run in the browser (seaborn, plotly + kaleido 0.1.0.post1, xgboost, eli5, spaCy + en_core_web_sm, gensim, TensorFlow, PyTorch):

```bash
C:\Users\lh\.venvs\pylearn-unit5\Scripts\python content-src/build_all.py
```

To recreate it elsewhere, install `python-programs/requirements-unit5.txt` plus `tensorflow-cpu` and CPU `torch` into a fresh Python 3.12 virtual environment.

Examples marked `local=True` (they can't run in the browser) are run here once. Their output is cached in `_cache/` by a hash of the code, so slow training isn't repeated; delete a cache file to rerun that example. Examples with `image=True` save their figure to `public/plots/unit-N/<slug>-<n>.png` (800 px wide, compressed to 80 KB or less).

## Then check

```bash
npm run validate:content                 # schema, counts, all 27 topics present
python scripts/check_content.py          # reruns the examples and tests
python python-programs/run_all.py        # every program file
```
