# PyLearn — Demo Python Learning App (plan)

## Context
The user wants a demo Python learning web app called **PyLearn**, deployed at `pylearn.vercel.app`. It should follow the attached syllabus (Units I–V) and include, for every topic: theory, runnable code, practice questions, interview Q&A, and coding questions. It also needs an AI tutor called **Veda** that only opens after login. All logins are demo logins. **This document is only a plan.** The user will turn it into topic-by-topic prompts and skills and build from those.

Project folder: `C:\Users\lh\Desktop\PyLearn`. Following the user's standing rule, it goes in the local Desktop and not in OneDrive.

---

## 1. Tech stack
| Layer | Choice | Why |
|---|---|---|
| Framework | Next.js 15 (App Router) + TypeScript | Deploys to Vercel with no extra setup |
| UI | Tailwind CSS + shadcn/ui, dark/light theme | Quick to build and looks clean |
| Code editor | Monaco Editor (`@monaco-editor/react`) | Same editor as VS Code |
| Python runner | **Pyodide** (Python running in the browser via WASM) | Needs no server and costs nothing |
| Content | One JSON/MDX file per topic in `/content` | One prompt produces one file |
| Auth (demo) | NextAuth Credentials provider, with demo users hard-coded | No database needed |
| Progress | `localStorage` (per demo user) | Demo only |
| Veda AI | `/api/veda` route → Claude API (`claude-sonnet-5-5`), streaming; falls back to canned answers when no key is set | Login-protected |
| Deploy | Vercel project named `pylearn` → `pylearn.vercel.app` (only if that name is free; otherwise `pylearn-demo.vercel.app`) | |

## 2. Demo logins
- `student@pylearn.demo` / `demo123`: Student role
- `teacher@pylearn.demo` / `demo123`: Teacher role (can see the class progress page)
- `admin@pylearn.demo` / `demo123`: Admin role
- The login page has "Use demo account" buttons, so nobody has to type a password.
- Middleware protects `/learn/*`, `/veda`, and `/dashboard`.
- Not logged in: the home page and syllabus are visible, and clicking Veda redirects to `/login?next=/veda`.

## 3. Pages / screens
1. `/`: Landing page (hero, the five units, what Veda is, a demo-login CTA)
2. `/login`: Email + password, plus demo account buttons
3. `/dashboard`: Progress per unit, continue learning, streak, quiz scores
4. `/learn`: Syllabus map (Unit → Topic cards with lecture hours)
5. `/learn/[unit]/[topic]`: The topic page, with **5 tabs**:
   - **Theory**: explanation, syntax box, diagrams, key points
   - **Code**: examples you can run in Monaco + Pyodide, with output shown
   - **Practice**: MCQs + short-answer questions with instant checking
   - **Interview Q&A**: expandable Q&A cards (basic / intermediate / advanced)
   - **Coding Questions**: a problem statement, starter code, hidden test cases run in Pyodide, and a solution you can reveal
6. `/veda`: Full-screen chat with Veda (requires login); also a floating "Ask Veda" button on every topic page that passes in the current topic as context
7. `/interview`: All interview questions in one place, with filters by unit and difficulty
8. `/playground`: Free Python editor
9. `/profile`: Demo user info, reset progress, theme

## 4. Veda AI assistant
- Persona: a friendly Python tutor named Veda, who answers using the syllabus and gives hints before full answers.
- System prompt includes: the current unit/topic, the student's level, and a rule to keep answers inside the syllabus.
- Features: Explain topic, Debug my code (sends the editor's code), Give me a hint, Quiz me (3 MCQs), Explain like I'm 10.
- Safety: rate limit per session (for example 30 messages per hour per demo user). The API key is kept only on the server (`ANTHROPIC_API_KEY` in Vercel env).
- No key set → demo mode with pre-written replies, so the demo still works.

### 4b. Veda as an AI Interviewer (`/veda/interview`, requires login)
Veda has two modes, **Tutor** and **Interviewer**, with a toggle at the top of the chat.
- **Setup screen**: choose the scope (one topic, one unit, or the whole syllabus), the level (Fresher / Intermediate / Advanced), the number of questions (5 / 10 / 15), the type (Theory, Coding, or Mixed), and an optional timer (2 minutes per question).
- **Interview flow**:
  1. Veda introduces itself as the interviewer and asks one question at a time.
  2. The student answers by text, or uses the code editor for coding questions; the code runs in Pyodide against Veda's tests.
  3. Veda asks 1–2 follow-up questions based on the answer, like a real interviewer would ("Why a tuple and not a list here?").
  4. Veda gives no hints in this mode, and only replies "Let's move on" if the student asks for a hint.
- **Scoring**: each answer is marked from 0 to 10 on correctness, clarity, code quality, and edge cases. Veda returns this as JSON (`{score, strengths, gaps, idealAnswer}`) so the UI can display it.
- **Report card** at the end: an overall score, scores per topic, strong and weak topics, the ideal answer for each question, a "Practise these next" list linked to topic pages, and a downloadable PDF of the report.
- **History**: past interviews are kept in localStorage under `/dashboard`, with a score trend chart.
- **Question source**: Veda draws from the topic JSON `interview` and `coding` arrays first, so it stays inside the syllabus, and then writes its own follow-ups.
- **Demo mode (no API key)**: a fixed 5-question script with pre-written feedback, so the interview still works in a demo.
- **Interviewer system prompt** (stored in `lib/veda/prompts.ts`): "You are Veda, a technical interviewer for a Python role. Ask one question at a time from the given pool. Wait for the answer. Ask at most 2 follow-ups. Never reveal the answer before scoring. After each answer, output the score JSON. Stay polite and encouraging but strict."
- Also add a "Mock interview on this topic" button to the Interview Q&A tab of each topic page.

## 5. Topic content schema (each prompt fills one of these)
`/content/unit-1/loops.json`
```json
{
  "id": "loops", "unit": 1, "title": "Looping", "hours": 1,
  "theory": { "intro": "", "sections": [{ "heading": "", "body": "", "code": "" }], "keyPoints": [] },
  "examples": [{ "title": "", "code": "", "expectedOutput": "", "explain": "" }],
  "practice": [{ "type": "mcq|output|fill", "q": "", "options": [], "answer": "", "explain": "" }],
  "interview": [{ "level": "basic|intermediate|advanced", "q": "", "a": "" }],
  "coding": [{ "title": "", "difficulty": "easy|medium|hard", "statement": "", "starter": "", "tests": [{ "input": "", "output": "" }], "solution": "" }],
  "vedaHints": []
}
```
Target per topic: 3–6 theory sections, 4 examples, 10 practice questions, 10 interview Q&A, and 3 coding questions.

## 6. Syllabus → topic map (one prompt or skill run per row)
**Unit I: Introduction to Python (10 hrs)**
1. Features of Python, setting up path, basic syntax
2. Variables, data types, operators
3. Conditional statements (if, if-else, nested if-else)
4. Looping (for, while, nested loops)
5. Control statements (break, continue, pass)
6. String manipulation (accessing strings, basic operations)
7. Lists (accessing, operations, functions and methods)
8. Tuples (accessing, operations, functions and methods)
9. Dictionaries (accessing values, working with dictionaries)
10. Functions (defining, calling, types of functions)

**Unit II: Classes, Objects & Inheritance (12 hrs)**
11. Classes as user-defined data types
12. Objects as instances; creating classes and objects
13. Single inheritance
14. Multilevel inheritance
15. Interfaces and polymorphism

**Unit III: Modules, Packages, Exceptions (7 hrs)**
16. Built-in modules and importing modules
17. The random module
18. User-defined functions and the structure of Python modules
19. Packages (predefined and user-defined)
20. Exception handling (try-except-else, and an `except` clause with no exception named)

**Unit IV: GUI Programming (8 hrs)**
21. GUI introduction and Tkinter programming
22. Tkinter widgets: Frame, Button, Label, Entry

**Unit V: Python Libraries (8 hrs)**
23. Statistical analysis: NumPy, SciPy, Pandas, StatsModels
24. Data visualization: Matplotlib, Seaborn, Plotly
25. Data modelling and ML: Scikit-learn, XGBoost, ELI5
26. Deep learning: TensorFlow, PyTorch, Keras
27. NLP: NLTK, spaCy, Gensim

That makes **27 topic files**.

### What can run in the browser (Pyodide limits)
- Runs fully: Units I–III, plus NumPy, Pandas, SciPy, StatsModels, Matplotlib, and scikit-learn (show plots as images).
- **Tkinter cannot run in a browser.** For these topics, show the code, a screenshot or SVG mock of the window, and an "Run this on your PC" note. You can add an optional HTML preview that imitates the widgets.
- TensorFlow, PyTorch, Keras, XGBoost, spaCy, and Gensim are not available in Pyodide. For these, show code with pre-computed output (`expectedOutput`) and a Colab link.

## 7. How to split prompts and skills (for the user to write)
Create **4 reusable skills** plus **one prompt per topic**:

| Skill | Purpose | Input |
|---|---|---|
| `pylearn-scaffold` | Create the Next.js app, layout, theme, routes, auth middleware, demo users, dashboard | none |
| `pylearn-topic` | Produce one topic JSON that matches the schema in §5 | unit, topic name, sub-points |
| `pylearn-veda` | Build `/api/veda`, the chat UI, the floating button, the system prompt, demo-mode fallback, rate limit, **plus the Interviewer mode, scoring JSON, and report card (§4b)** | none |
| `pylearn-deploy` | Build, run lint/type checks, verify locally, deploy to Vercel as `pylearn`, set env vars | none |

Template for each topic prompt (fill in the blanks):
> Use the `pylearn-topic` skill. Unit {N}: {Unit name}. Topic: {Topic}. Sub-points: {list from syllabus}. Level: BSc/BCA beginner. Produce `/content/unit-{N}/{slug}.json` with theory, 4 runnable examples, 10 practice questions, 10 interview Q&A (basic→advanced), and 3 coding problems with test cases. Every code sample must run in Pyodide (or set `runnable:false` with `expectedOutput`).

## 8. Build order (phases)
1. **Scaffold**: app shell, theme, routes, demo login, middleware (skill: `pylearn-scaffold`)
2. **Topic page engine**: the 5-tab renderer, Monaco + Pyodide runner, test-case checker, progress saved in localStorage
3. **Content**: 27 topic prompts, written unit by unit (do Unit I first so the pattern can be checked)
4. **Veda**: chat, the topic-context button, debug-my-code (skill: `pylearn-veda`)
5. **Extras**: interview bank, playground, dashboard stats, teacher view
6. **Deploy**: Vercel `pylearn` (skill: `pylearn-deploy`)

## 9. Folder structure
```
PyLearn/
  app/ (page.tsx, login/, dashboard/, learn/[unit]/[topic]/, veda/, interview/, playground/, profile/, api/veda/route.ts, api/auth/[...nextauth]/route.ts)
  components/ (TopicTabs, CodeRunner, McqCard, InterviewCard, CodingChallenge, VedaChat, VedaFab)
  lib/ (pyodide.ts, auth.ts, demoUsers.ts, progress.ts, content.ts)
  content/unit-1..unit-5/*.json
  python-programs/unit-1..unit-5/*.py   ← one runnable .py file per topic (27 files)
  middleware.ts
```

### Python program files (`python-programs/`)
- There is one `.py` file for each of the 27 topics, for example `unit-1/04_looping.py`, and each one runs on its own with `python <file>`.
- Each file has a header docstring (unit, topic, and sub-points), followed by small labelled examples that print their output.
- Unit IV (Tkinter) files open a real window on a PC.
- Unit V files skip, with a clear message, any library that is not installed.
- The app's Code tab and `examples[].code` should use these same programs, so the website and the files stay in sync.
- `python-programs/run_all.py` runs every file except the GUI ones and reports pass or fail for each.

## 10. Verification
- `npm run build` and `npm run lint` both pass.
- Run the app locally and test it in the browser pane:
  - Logged out → `/veda` redirects to login.
  - Demo login → dashboard → open a Unit I topic → all 5 tabs render.
  - Run an example → its output matches `expectedOutput`.
  - Submit a coding answer → the test cases pass or fail correctly.
  - Veda answers (real key) or returns the demo reply (no key).
  - Interviewer mode: start a 5-question interview → each answer gets a score JSON → the report card shows at the end → the interview appears in dashboard history.
- `python python-programs/run_all.py` → every non-GUI file passes.
- A script checks every content JSON against the schema.
- After deploying, check `https://pylearn.vercel.app` (or the fallback name) with the same steps.
