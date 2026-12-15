---
name: pylearn-content-libraries
description: "Write PyLearn content for Unit IV (Tkinter, with window previews) and Unit V (NumPy/Pandas/SciPy/StatsModels, Matplotlib/Seaborn/Plotly, sklearn/XGBoost/ELI5, TF/PyTorch/Keras, NLTK/spaCy/Gensim) respecting Pyodide limits, and finish python-programs/ (run_all, requirements, Download .py). Use for 'phase 5', 'unit 4/5 content', 'library topics'."
---

# pylearn-content-libraries: PyLearn phase 5 of 8

This is the project skill version of [`prompts/05_content_units_4_5_and_programs.md`](../../../prompts/05_content_units_4_5_and_programs.md). The app plan is in [`PLAN.md`](../../../PLAN.md).

## How to use this skill
1. Work from the PyLearn project root (`C:\Users\lh\Desktop\PyLearn`). Check that the earlier phases (1–4) are done before you start.
2. Follow the **Build spec** below exactly. Do only this phase.
3. When you finish, run the checker and fix every FAIL:
   ```bash
   python .claude/skills/pylearn-content-libraries/check_phase5.py --run
   ```
4. Then do the manual browser checks in the spec's **Acceptance** list, which the script can't verify.
5. Stop, summarise the files you changed, and suggest committing (`git commit -m "phase 5: pylearn-content-libraries"`).

---

## Build spec

## Role
You are a senior Python instructor and data-science and ML practitioner. You know exactly what Pyodide can and can't run. **Never claim code ran when it couldn't. Mark it `runnable: false` and provide real, pre-computed output.**

## Project context
PyLearn (`pylearn.vercel.app`) renders topics from `/content/unit-{N}/{slug}.json` (schema in `lib/content/schema.ts`, reference `content/unit-1/looping.json`, content rules in `prompts/04_content_units_1_to_3.md` §1; follow all of them). Units I–III are done. This phase writes the **7 remaining topics** and finishes the `python-programs/` toolchain.

## 1. Can it run in the browser? (Pyodide 0.27)
| Library | In browser | How to present it |
|---|---|---|
| Tkinter | ❌ | Code + `preview` window mock + "Run on your PC" |
| NumPy, Pandas, SciPy, StatsModels | ✅ | Runnable |
| Matplotlib | ✅ | Runnable; the plot shows as an image |
| Seaborn | ⚠️ (via `micropip`, slow) | `runnable: false` + `expectedOutput` description + a static image in `public/plots/` |
| Plotly | ⚠️ | `runnable: false`; show a static PNG and say "interactive on your PC / Colab" |
| scikit-learn | ✅ | Runnable (small datasets only: iris, `make_classification` with n ≤ 500) |
| XGBoost, ELI5 | ❌ | `runnable: false` + real output + a Colab link |
| TensorFlow, PyTorch, Keras | ❌ | `runnable: false` + real output + a Colab link |
| NLTK | ⚠️ (core works, corpora don't) | Use only tokenisers and stemmers that need no downloads, otherwise `runnable: false` |
| spaCy, Gensim | ❌ | `runnable: false` + real output + a Colab link |

For every `runnable: false` example, produce `expectedOutput` by **actually running** the code locally (`.venv\Scripts\python`, `pip install` what's needed) or in Colab. Add `colab` as a link of the form `https://colab.research.google.com/github/<placeholder-org>/pylearn/blob/main/python-programs/unit-5/<file>.ipynb`, and leave the `<placeholder-org>` part as a constant in `lib/config.ts` (`GITHUB_REPO`) so it's set once at deploy time.

## 2. Unit IV — GUI Programming (`content/unit-4/`)
| # | File | Must cover |
|---|---|---|
| 21 | `tkinter-intro.json` | What a GUI is, event-driven programming, `tk.Tk()`, `title`, `geometry`, `mainloop()`, the widget → geometry-manager flow, `pack` vs `grid` vs `place` |
| 22 | `tkinter-widgets.json` | `Frame`, `Button` (command callback), `Label` (text, font, fg/bg), `Entry` (`get`, `insert`, `delete`), a login form, a simple calculator, a temperature converter |

- Every example gets a `preview` object (see prompt 3 §5) that matches the window the code creates, so the HTML mock looks right.
- Practice and coding for Unit IV: the coding problems test the **logic functions** the GUI calls (for example `convert_c_to_f(c)` or `validate_login(user, pwd)`), which *can* run in Pyodide. The statement says "this is the function your Button's command would call".

## 3. Unit V — Python Libraries (`content/unit-5/`)
| # | File | Must cover |
|---|---|---|
| 23 | `statistical-analysis.json` | NumPy arrays, vectorisation, mean/median/std; Pandas Series and DataFrame, `read_csv` (from an inline `io.StringIO` CSV of student marks), `groupby`, `describe`; SciPy `stats.ttest_ind`; StatsModels OLS `summary()` (trim the output) |
| 24 | `data-visualization.json` | Matplotlib line, bar, scatter and hist, labels and titles, subplots; Seaborn `histplot`/`boxplot`/`heatmap`; Plotly Express `px.bar` (interactive). Choosing the right chart |
| 25 | `ml-modelling.json` | The ML workflow, train/test split, `LinearRegression`, `LogisticRegression` and `DecisionTreeClassifier` on iris, accuracy and confusion matrix; XGBoost `XGBClassifier`; ELI5 feature importance (explain it conceptually + show output) |
| 26 | `deep-learning.json` | Neurons, layers, activation, loss, epochs; a Keras `Sequential` MNIST in 10 lines; a PyTorch tensor + `nn.Module` + training loop; TensorFlow vs PyTorch comparison table |
| 27 | `nlp.json` | Tokenisation, stop words, stemming vs lemmatisation, POS tagging, NER (spaCy `en_core_web_sm`), bag of words, Word2Vec (Gensim) with a tiny corpus, sentiment with a simple rule-based scorer written in plain Python (runnable) |

- Unit V coding problems must be solvable with **plain Python or NumPy/Pandas** (runnable in Pyodide), for example `normalize(scores)`, `moving_average(values, k)`, `accuracy(y_true, y_pred)`, `confusion_counts(...)`, `tokenize(text)`, `word_freq(text)`, `relu(xs)`, `softmax(xs)`.
- Interview Q&A for Unit V should cover what data-analyst and ML fresher interviews ask: overfitting, the bias-variance trade-off, `loc` vs `iloc`, broadcasting, why we scale features, precision vs recall, epochs vs batches, TF vs PyTorch, and stemming vs lemmatisation.
- Static plot images: save the real outputs to `public/plots/unit-5/{slug}-{n}.png` (≤ 80 KB each, 800px wide) and reference them through a new optional `image` field on examples (add it to the Zod schema).

## 4. Python programs folder (`python-programs/`)
The folder already contains 27 topic files and `run_all.py`. In this phase:
1. Check that each file's docstring header (Unit, Topic, Sub-points, How to run) and examples match the topic's JSON `examples`. Fix any drift.
2. Unit IV files must open a real window with `python python-programs/unit-4/21_tkinter_intro.py` and close cleanly.
3. Unit V files must `try: import x except ImportError:` and print `SKIP: install with pip install x` for missing libraries, then continue with the rest of the file.
4. Add `python-programs/requirements-unit5.txt` (numpy, pandas, scipy, statsmodels, matplotlib, seaborn, plotly, scikit-learn, xgboost, eli5, nltk, spacy, gensim; with tensorflow and torch commented out as optional and large).
5. Add `python-programs/README.md`: how to run one file, how to run all of them, and how to install the Unit V extras.
6. `run_all.py` must pass for all non-GUI files on a machine with only the standard library installed (Unit V files skip, but they don't fail).

## 5. Wire into the site
- The **Code tab** shows a "📄 Download .py" button on every topic, which serves the matching file from `python-programs/` (copy them to `public/programs/` at build time with a `prebuild` script).
- `/learn` topic cards now show real runnable badges, and every card links to working content.
- `npm run validate:content` now expects **27 ✅**.

## Acceptance
- [ ] `npm run validate:content` shows 27/27 ✅.
- [ ] Unit IV topic pages show the window preview mocks, and the logic-function coding problems pass in the browser.
- [ ] Unit V: the runnable NumPy, Pandas and sklearn examples match `expectedOutput`. The non-runnable ones show real output, the static plot and an "Open in Colab" button.
- [ ] `python python-programs/run_all.py` prints a pass/skip/fail table with 0 failures.
- [ ] The Download .py button downloads the right file for 3 random topics.
- [ ] Build, lint and typecheck pass, and total `public/plots` is ≤ 2 MB.

**Stop here** and wait for prompt 6.

---

## Tools added in phase 4 (use them for any topic content)
- **Author topics as Python sources** in `content-src/unit_N/<slug_with_underscores>.py` using the helpers in `content-src/_dsl.py` (`sec`, `ex`, `mcq`, `out`, `fill`, `iv`, `prob`, `topic`). See any Unit I-III source as a template.
- **Build:** `python content-src/build_all.py [slug ...]`. It runs every example in real Python and writes its true `expectedOutput`, computes the answers to "predict the output" questions, checks that each solution passes all its tests and each starter fails at least one, enforces the section 1 content rules, writes `content/unit-N/<slug>.json` **and** `python-programs/unit-N/NN_<slug>.py`, then runs that .py file to prove it matches the website.
- **Validate:** `npm run validate:content` (Zod schema, counts, syllabus slugs, unique coding ids) and `python scripts/check_content.py`.
- **Test inputs** are Python literals: a tuple is the argument list (`"([3, 1], 2)"`), anything else is one argument (`"10"`). Function calls such as `list('abc')` are not literals.
- **Keep output identical in the browser:** never print temp paths, `sys.platform`, ids, the current date or sets of strings. Seed randomness. Keep example titles ASCII, because Windows pipes use cp1252.
