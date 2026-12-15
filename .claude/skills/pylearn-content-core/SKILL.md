---
name: pylearn-content-core
description: "Write PyLearn topic content JSON for Units I-III (20 topics: basics, OOP, modules, exceptions) with theory, 4 runnable examples, 10 practice, 10 interview Q&A and 3 coding problems each, synced with python-programs/. Also regenerates a single topic. Use for 'pylearn topic', 'write topic content', 'phase 4', or one named topic."
---

# pylearn-content-core: PyLearn phase 4 of 8

This is the project skill version of [`prompts/04_content_units_1_to_3.md`](../../../prompts/04_content_units_1_to_3.md). The app plan is in [`PLAN.md`](../../../PLAN.md).

## How to use this skill
1. Work from the PyLearn project root (`C:\Users\lh\Desktop\PyLearn`). Check that the earlier phases (1–3) are done before you start.
2. Follow the **Build spec** below exactly. Do only this phase.
3. When you finish, run the checker and fix every FAIL:
   ```bash
   python .claude/skills/pylearn-content-core/check_phase4.py --run
   ```
4. Then do the manual browser checks in the spec's **Acceptance** list, which the script can't verify.
5. Stop, summarise the files you changed, and suggest committing (`git commit -m "phase 4: pylearn-content-core"`).

---

## Build spec

## Role
You are a senior Python instructor (10+ years teaching BSc/BCA/BTech) and a technical interviewer who has hired Python freshers. You write clear, correct, exam- and interview-ready content. **Every code sample must actually run, and its `expectedOutput` must match what it really prints, character for character.**

## Project context
PyLearn (`pylearn.vercel.app`) renders each topic from `/content/unit-{N}/{slug}.json`. The schema is in `lib/content/schema.ts`, and the finished reference is `content/unit-1/looping.json`; **match its structure, depth and tone exactly.** The folder `python-programs/unit-{N}/` already holds one runnable `.py` file per topic (for example `unit-1/04_looping.py`). Use those programs as the starting point for `examples[]` so the website and the files stay in sync. If you improve an example, update the `.py` file too.

## 1. Content rules (apply to every topic)
- **Level:** an absolute beginner who knows nothing beyond 10th-standard maths. Use Indian everyday examples (₹ prices, cricket scores, marks out of 100, train tickets, Diwali sales), not US-centric ones.
- **Theory:** an `intro` (2–3 sentences: what it is and why it matters), **3–6 sections** of 80–180 words each, written in markdown with a `code` syntax snippet, plus an optional Mermaid `diagram` for flow (loops, if-else, inheritance trees). Then 5–8 `keyPoints` and 3–5 `commonMistakes` (for example "Using `=` instead of `==` in a condition").
- **Examples:** exactly **4**, going from simple to realistic. Each example is 5–25 lines, prints its result, has no `input()` unless it's the topic (then `stdin` is documented in `explain`), finishes in under 1s, and has an `expectedOutput` that is exactly what it prints.
- **Practice:** exactly **10**: 4 `mcq` (4 options each, one correct, plausible wrong ones), 3 `output` (predict the output of a 3–8 line snippet), 3 `fill` (one blank `____`). Every question has a 1–3 sentence `explain`.
- **Interview:** exactly **10**: 4 basic, 4 intermediate, 2 advanced. Answers are 40–150 words in markdown, with a short code snippet where it helps, ending with a "💡 Interview tip" line. Cover the classic questions (for example mutable vs immutable, `is` vs `==`, `*args/**kwargs`, shallow vs deep copy, MRO, `__str__` vs `__repr__`, `finally` behaviour).
- **Coding:** exactly **3** (easy, medium, hard). Each has a markdown `statement` with an example, a `functionName`, `starter` code holding a function stub with a docstring, **5 tests** (2 visible + 3 hidden, covering edge cases: empty, zero, negative, large), 2 `hints`, and a clean, commented `solution`. Tests call `functionName(*args)`, so `input` is a Python literal tuple of arguments, for example `"([3, 1, 2],)"`.
- **vedaHints:** 3–5 nudges Veda can give without giving the answer away.
- Python 3.12 syntax. Use f-strings and no external libraries in Units I–III. Don't use `print` with `end=""` tricks that make output comparison fragile.
- **Accuracy check:** before writing each JSON, run every `examples[].code`, `practice` output snippet and coding `solution` against its tests in real Python (`.venv\Scripts\python`), and paste the real output. Fix anything that doesn't match.

## 2. Unit I — Introduction to Python (`content/unit-1/`)
| # | File | Must cover |
|---|---|---|
| 1 | `features-setup-syntax.json` | Features (interpreted, dynamic typing, portable, huge library, indentation), installing Python on Windows, adding it to PATH, `python --version`, the REPL vs scripts, comments, indentation rules, `print()`, keywords, identifiers |
| 2 | `variables-datatypes-operators.json` | Variables and naming, `int/float/complex/str/bool/None`, `type()`, casting, arithmetic `// % **`, comparison, logical, assignment, membership `in`, identity `is`, bitwise basics, precedence |
| 3 | `conditional-statements.json` | `if`, `if-else`, `if-elif-else`, nested if-else, the ternary expression, truthy/falsy values, a grading example (marks → grade) |
| 4 | `looping.json` | **Already done in prompt 3. Only review it against these rules.** |
| 5 | `control-statements.json` | `break`, `continue`, `pass`, loop `else`, finding the first prime, skipping odd numbers |
| 6 | `strings.json` | Indexing, negative indices, slicing `[a:b:c]`, immutability, `+ *`, `len`, `upper/lower/strip/split/join/replace/find/count/startswith`, f-strings, escape characters, palindrome check |
| 7 | `lists.json` | Creating, indexing, slicing, mutability, `append/extend/insert/remove/pop/sort/reverse/index/count`, `sorted` vs `.sort()`, list comprehension, nested lists, copying |
| 8 | `tuples.json` | Creating (single-element `(1,)`), indexing, immutability, packing and unpacking, `count/index`, tuple vs list, returning multiple values |
| 9 | `dictionaries.json` | Key-value pairs, `[]` vs `.get()`, adding, updating, deleting, `keys/values/items`, iterating, `in`, dict comprehension, nested dicts, a word-frequency counter |
| 10 | `functions.json` | `def`, calling, parameters vs arguments, return values, default, keyword, `*args`, `**kwargs`, local vs global scope, lambda, recursion (factorial), built-in vs user-defined functions |

## 3. Unit II — Classes, Objects & Inheritance (`content/unit-2/`)
| # | File | Must cover |
|---|---|---|
| 11 | `classes-user-defined-types.json` | Why classes, `class` syntax, attributes vs methods, a class as a new data type (a `BankAccount` example), class vs instance attributes, `__init__` |
| 12 | `objects-instances.json` | Creating objects, `self`, multiple instances with independent state, `__str__`/`__repr__`, `id()`, `isinstance`, a `Student` with marks |
| 13 | `single-inheritance.json` | Parent and child classes, `super().__init__`, method overriding, `issubclass`, `Vehicle → Car` |
| 14 | `multilevel-inheritance.json` | A → B → C chains, MRO and `Class.__mro__`, `super()` through levels, `Person → Employee → Manager`, and how it differs from multiple inheritance |
| 15 | `interfaces-polymorphism.json` | Duck typing, `abc.ABC` + `@abstractmethod` as interfaces, method overriding, operator overloading (`__add__`, `__len__`), a `Shape.area()` polymorphism example |

## 4. Unit III — Modules, Packages & Exceptions (`content/unit-3/`)
| # | File | Must cover |
|---|---|---|
| 16 | `builtin-modules-importing.json` | `import x`, `from x import y`, `as`, `math`, `datetime`, `os`, `sys`, `dir()`, `help()`, where Python looks for modules |
| 17 | `random-module.json` | `random`, `randint`, `choice`, `choices`, `shuffle`, `sample`, `uniform`, `seed` (**always call `random.seed(42)` so `expectedOutput` is deterministic, and say why**), a dice game, an OTP generator |
| 18 | `user-defined-modules.json` | Writing `mymath.py`, importing it, `if __name__ == "__main__":`, module structure (docstring, imports, constants, functions, main guard). In the browser, simulate the module by writing it to Pyodide's virtual FS (explain this in the example) |
| 19 | `packages.json` | Predefined packages (`json`, `collections`, `urllib`), user-defined packages, `__init__.py`, relative imports, `pip install`, virtual environments (`python -m venv`) |
| 20 | `exception-handling.json` | Errors vs exceptions, `try-except`, multiple excepts, `else`, `finally`, **an `except:` clause with no exception named** (why it's discouraged), `raise`, custom exceptions, a safe division calculator |

## 5. Per-topic template (use this to regenerate or fix one topic)
> Use the content rules in prompt 4 §1. Unit {N}: {unit name}. Topic #{n}: {title}. Slug: `{slug}`. Must cover: {row from the table}. Write `content/unit-{N}/{slug}.json` matching `lib/content/schema.ts` and `content/unit-1/looping.json`. Sync `python-programs/unit-{N}/{nn}_{slug}.py` with the 4 examples. Run every code sample in real Python and paste the true output. Then run `npm run validate:content`.

## 6. Validation script
Add `scripts/validate-content.ts` (run with `tsx`) and the npm script `validate:content`. It:
1. Parses every `content/**/*.json` with the Zod schema.
2. Checks the counts (4 examples, 10 practice, 10 interview at 4/4/2, 3 coding at easy/medium/hard, 5 tests each with 2 visible).
3. Checks that each slug matches `lib/syllabus.ts` and that there are no duplicate coding `id`s across topics.
4. Prints a table: topic → ✅ / ❌ with the reasons. It exits with code 1 if anything fails.

## Acceptance
- [ ] 20 JSON files exist in `content/unit-1..3/`. `npm run validate:content` shows 20 ✅.
- [ ] On the site, every Unit I–III example shows ✅ "Matches expected output" (spot check 2 per unit in the browser).
- [ ] Every coding solution passes all 5 tests in the browser. A blank starter fails at least one.
- [ ] No question repeats across topics, and each `explain` actually explains rather than just restating the answer.
- [ ] The `.py` files in `python-programs/unit-1..3/` match the examples. `python python-programs/run_all.py` passes them.

**Stop here** and wait for prompt 5.

---

## Tools added in phase 4 (use them for any topic content)
- **Author topics as Python sources** in `content-src/unit_N/<slug_with_underscores>.py` using the helpers in `content-src/_dsl.py` (`sec`, `ex`, `mcq`, `out`, `fill`, `iv`, `prob`, `topic`). See any Unit I-III source as a template.
- **Build:** `python content-src/build_all.py [slug ...]`. It runs every example in real Python and writes its true `expectedOutput`, computes the answers to "predict the output" questions, checks that each solution passes all its tests and each starter fails at least one, enforces the section 1 content rules, writes `content/unit-N/<slug>.json` **and** `python-programs/unit-N/NN_<slug>.py`, then runs that .py file to prove it matches the website.
- **Validate:** `npm run validate:content` (Zod schema, counts, syllabus slugs, unique coding ids) and `python scripts/check_content.py`.
- **Test inputs** are Python literals: a tuple is the argument list (`"([3, 1], 2)"`), anything else is one argument (`"10"`). Function calls such as `list('abc')` are not literals.
- **Keep output identical in the browser:** never print temp paths, `sys.platform`, ids, the current date or sets of strings. Seed randomness. Keep example titles ASCII, because Windows pipes use cp1252.
