---
name: pylearn-topic-engine
description: "Build PyLearn phase 3: the 5-tab topic page (Theory, Code, Practice, Interview Q&A, Coding), Zod content schema, Monaco + Pyodide web-worker runner, MCQ checker, hidden-test runner, progress, Tkinter window previews. Use when the user says 'topic page', 'Pyodide runner', 'phase 3'."
---

# pylearn-topic-engine: PyLearn phase 3 of 8

This is the project skill version of [`prompts/03_topic_page_engine.md`](../../../prompts/03_topic_page_engine.md). The app plan is in [`PLAN.md`](../../../PLAN.md).

## How to use this skill
1. Work from the PyLearn project root (this repository's root folder). Check that the earlier phases (1–2) are done before you start.
2. Follow the **Build spec** below exactly. Do only this phase.
3. When you finish, run the checker and fix every FAIL:
   ```bash
   python .claude/skills/pylearn-topic-engine/check_phase3.py --run
   ```
4. Then do the manual browser checks in the spec's **Acceptance** list, which the script can't verify.
5. Stop, summarise the files you changed, and suggest committing (`git commit -m "phase 3: pylearn-topic-engine"`).

---

## Build spec

## Role
You are a senior front-end engineer who specialises in in-browser code execution and learning UX. Use the existing design tokens, `AppShell` and `useProgress()`. **Build only this phase, then stop and summarise.**

## Project context
PyLearn (`pylearn.vercel.app`) is a demo Python learning app built on Next.js 15, Tailwind and shadcn, with demo NextAuth login and a localStorage progress store (`lib/progress.ts`). `lib/syllabus.ts` lists 27 topics. Each topic's content will live in `/content/unit-{N}/{slug}.json` (written in prompts 4–5). This phase builds the **engine that renders any topic JSON**, with sample content for one topic so the engine can be tested.

## 1. Content schema and loader
`lib/content/schema.ts`: Zod schemas that match this shape exactly, with the TypeScript types inferred from them.
```json
{
  "id": "looping", "unit": 1, "title": "Looping", "hours": 1,
  "subPoints": ["for loop", "while loop", "nested loops"],
  "theory": { "intro": "", "sections": [{ "heading": "", "body": "markdown", "code": "", "diagram": "optional mermaid" }], "keyPoints": [""], "commonMistakes": [""] },
  "examples": [{ "title": "", "code": "", "expectedOutput": "", "explain": "", "runnable": true, "colab": "optional url" }],
  "practice": [{ "type": "mcq|output|fill", "q": "", "code": "optional", "options": [""], "answer": "", "explain": "" }],
  "interview": [{ "level": "basic|intermediate|advanced", "q": "", "a": "markdown" }],
  "coding": [{ "id": "", "title": "", "difficulty": "easy|medium|hard", "statement": "markdown", "functionName": "", "starter": "", "tests": [{ "input": "python literal args", "output": "python literal", "hidden": false }], "hints": [""], "solution": "" }],
  "vedaHints": [""]
}
```
- `lib/content/load.ts`: `getTopicContent(unit, slug)` reads the JSON at build time (`fs` + `generateStaticParams` for all 27 topics), validates it with Zod, and returns the typed content. Missing file → a "Content coming soon" state, not a crash. Invalid JSON → a build error that names the file and the field.
- Create **`content/unit-1/looping.json`** now as the reference sample, fully filled at the target size: 4 theory sections, 4 examples, 10 practice questions (4 mcq, 3 output, 3 fill), 10 interview Q&A (4 basic, 4 intermediate, 2 advanced) and 3 coding problems (easy, medium, hard), each with 5 tests (2 visible, 3 hidden).

## 2. Pyodide runner (`lib/pyodide/`)
- Load Pyodide **0.27.x** from the jsDelivr CDN inside a **Web Worker** (`pyodide.worker.ts`) so the UI never freezes. Load it lazily on the first Run click, and also prefetch it when the user hovers or focuses the Code tab.
- API: `runPython(code, { stdin?: string[], timeoutMs = 8000, packages?: string[] }) → { stdout, stderr, error?: { type, message, line }, images: string[] /* base64 PNG */, durationMs }`.
- Capture stdout and stderr with `sys.stdout` redirection. `input()` reads from the provided `stdin` array. If stdin runs out, the error is "This example needs input: type values in the Input box".
- **Timeout:** when a run exceeds `timeoutMs`, terminate the worker and recreate it, and show "Stopped after 8s: is there an infinite loop?" (Veda can then explain it in prompt 6).
- Packages: when code imports numpy, pandas, scipy, statsmodels, matplotlib or scikit-learn, call `pyodide.loadPackagesFromImports` automatically, and show "Loading numpy (first time ~5s)…".
- Matplotlib: use the `AGG` backend. After a run, save every open figure to PNG as base64 and return it in `images`.
- Status store: `idle | loading-runtime | loading-packages | running | done | error`, shown as a small pill.
- One shared worker per tab. Reset the Python globals between runs unless the "Keep variables" toggle is on (Playground only).

## 3. `CodeRunner` component
- `@monaco-editor/react`, loaded with `next/dynamic` (no SSR) and a skeleton. Python language, theme `vs-dark`, font `var(--font-mono)` at the user's size setting, minimap off, line numbers on, word wrap on, height that grows with the code (min 160px, max 480px).
- Toolbar: **Run** (Ctrl/Cmd+Enter), **Reset** (to the original code), **Copy**, an optional **Input** drawer (one value per line for `input()`), the status pill, and **Ask Veda** (disabled until prompt 6, with the tooltip "Coming in phase 6").
- Output panel: monospaced stdout, stderr and errors in `--error` with the line number highlighted in the editor (Monaco decoration), images rendered below, and a duration badge.
- If `expectedOutput` is given: after a run, compare the normalised output (trim trailing whitespace on each line) and show ✅ "Matches expected output" or a small diff view.
- `runnable: false`: hide Run and show "This library can't run in the browser. Here's the real output:" + `expectedOutput`, plus an "Open in Colab" button if `colab` is set.

## 4. Topic page `/learn/[unit]/[topic]`
**Header:** breadcrumbs (Learn › Unit I › Looping), the title, a unit colour badge, hours, the runnable badge, the topic progress ring, and Prev / Next topic buttons. On first open, call `recordVisit`.

**Tabs** (shadcn Tabs, synced to the URL as `?tab=theory|code|practice|interview|coding`, keyboard arrows switch tabs, horizontally scrollable on mobile):

1. **Theory**: the intro; each section as markdown (`react-markdown` + `remark-gfm`, code blocks with Shiki highlighting, an optional Mermaid diagram rendered client-side); a **Syntax box** (dark `--code-bg` card) where `code` is present; a **Key points** checklist card; a **Common mistakes** card (amber). The theory counts as read when the user scrolls past 80% of it or clicks "Mark as read". A right-side "On this page" table of contents appears at ≥ 1280px.
2. **Code**: one `CodeRunner` per example, each with the title, a "What's happening" explanation under it, and `recordExampleRun` on the first successful run.
3. **Practice**: one question per card, with a progress bar "4 / 10".
   - `mcq`: radio options (keys 1–4 select, Enter submits).
   - `output`: shows the code (read-only), and a text input for the predicted output.
   - `fill`: code with `____`, and an input for the missing piece.
   - On submit: green or red feedback, the correct answer, the explanation, then `recordPractice`. Answers are compared after trimming and ignoring case, and quote style for strings.
   - At the end: a score card x/10 with "Retry wrong ones" and "Ask Veda to quiz me" (disabled until prompt 6).
4. **Interview Q&A**: a filter (All / Basic / Intermediate / Advanced) with counts; accordion cards whose answers render as markdown; a "Copy Q&A" button; an "I knew this" toggle per question (stored). At the top, a **"Mock interview on this topic"** button (violet, links to `/veda/interview?scope=topic&unit=1&topic=looping`, wired in prompt 7).
5. **Coding Questions**: a list of 3 problem cards (difficulty badge: easy green, medium amber, hard red; ✅ if solved). Opening one shows a split view (statement left, editor right; stacked on mobile):
   - **Run tests**: run the user's code, then call `functionName(*args)` for each test inside Pyodide. Compare with `==` on the Python side (so lists, dicts and floats compare correctly; floats use `math.isclose` with rel_tol 1e-6). Visible tests show input, expected and got. Hidden tests show only pass or fail ("Hidden test 3: failed").
   - All pass → confetti (skipped with reduced motion), `recordCodingSolved`, and "Solved!".
   - **Hints**: revealed one at a time. **Reveal solution**: confirm "Revealing marks this as viewed, not solved", then show it in a read-only editor.
   - The user's code is autosaved per problem in localStorage (`pylearn:{email}:code:{problemId}`).

**Floating Veda button placeholder**: a bottom-right violet FAB "Ask Veda" that opens a sheet saying "Veda arrives in phase 6". It is replaced in prompt 6.

## 5. Unit IV (Tkinter) mode
When `syllabus.runnable === "none"` and the unit is 4: the Code tab shows each example with a **"Window preview"**, an HTML/CSS mock of the Tkinter window (title bar, grey `#F0F0F0` body, the widgets laid out as the code describes), built from an optional `preview` field in the example (`{ title, width, height, widgets: [{ type: "label|button|entry|frame", text, row, col }] }`). Next to it, a "Run this on your PC" box: `python 21_tkinter_intro.py`, a link to the matching file in `python-programs/`, and the note "Tkinter needs a desktop window, so browsers can't run it." Add `preview` as an optional field in the Zod schema.

## 6. States and accessibility
- Loading: skeletons for the editor, tabs and lists. Errors: a friendly card with "Retry". Pyodide fails to load (offline or blocked CDN): "Couldn't load the Python runtime. Check your connection." plus the static `expectedOutput`.
- All controls have labels, the tabs follow the ARIA pattern, feedback uses `aria-live="polite"`, and the editor has an "Esc then Tab to leave the editor" hint.
- Performance: Monaco and Pyodide never load on `/learn` or the landing page. The JS for the topic page before Run is clicked stays under 250 KB gzipped.

## Acceptance
- [ ] `/learn/1/looping` renders all 5 tabs from the JSON, and the URL `?tab=` deep links work.
- [ ] Running every example in `looping.json` gives ✅ matches expected output.
- [ ] `while True: pass` stops after 8s with the infinite-loop message, and the next Run still works.
- [ ] An example using `input()` reads from the Input drawer.
- [ ] `import numpy as np; print(np.arange(3))` loads numpy and prints `[0 1 2]`. A matplotlib plot renders as an image.
- [ ] Practice: answering all 10 shows the score card. Progress and XP on the dashboard update.
- [ ] Coding: a wrong solution fails at least 1 hidden test. The reference solution passes all 5 tests, marks the problem solved and updates the dashboard.
- [ ] A missing topic JSON (for example `/learn/2/packages`) shows "Content coming soon" without crashing. An invalid JSON fails the build with a clear message.
- [ ] Works at 375px (tabs scroll, coding view stacks). Build, lint and typecheck pass.

**Stop here** and wait for prompt 4.
