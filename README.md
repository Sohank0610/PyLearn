# PyLearn

**Learn Python by running it, right in your browser.** PyLearn is a demo learning app for BSc/BCA/BTech beginners in India and for fresher Python interviews. It covers a 5-unit, 27-topic syllabus, and every topic has five parts:

- theory
- runnable code
- practice questions
- interview Q&A
- coding questions with hidden tests

**Veda** is an AI tutor and mock interviewer that gives hints before answers.

![PyLearn topic page: a runnable example and the Veda tutor](docs/screenshot.png)

**Live demo:** https://pylearn-demo.vercel.app

## Demo accounts

There is no sign-up and no database. Pick a one-click demo button on the login page, or use:

| Role | Email | Password | Sees |
|---|---|---|---|
| Student | `student@pylearn.demo` | `demo123` | Dashboard, all topics, Veda, mock interviews, Playground |
| Teacher | `teacher@pylearn.demo` | `demo123` | Everything above, plus the teacher view (demo class data) |
| Admin | `admin@pylearn.demo` | `demo123` | Everything above, plus Veda usage and limits (`/teacher?tab=usage`) |

Progress, chat history and interview reports are stored only in your browser (`localStorage`).

## What's inside

| Area | Highlights |
|---|---|
| Topics (`/learn/{unit}/{slug}`) | Theory with Mermaid diagrams, Monaco + Pyodide code runner, MCQ/output/fill practice, interview Q&A, coding problems with visible and hidden tests |
| Veda tutor (`/veda`, Ctrl/Cmd+K on topic pages) | Streaming chat, quick actions (explain, debug, hint, quiz, Explain like I'm 10), interactive quiz cards. Demo mode works with no API key |
| Mock interviewer (`/veda/interview`) | Questions from the syllabus, up to 2 follow-ups, 0–10 scoring on 4 criteria, report card with charts and a PDF, history and dashboard trend |
| Interview bank (`/interview`) | All 270 questions, filters and search, "I knew this" flags, Random 10 flash cards, Markdown/PDF export |
| Playground (`/playground`) | Full editor, starter snippets, Keep variables, input, share links, Download .py |
| Teacher view (`/teacher`) | Demo class of 24 students: heatmap, sortable table, weakest topics, and "You (demo)" from this browser |

## Tech stack

- **Next.js 16** (App Router, Cache Components, Turbopack) + **TypeScript** + **Tailwind CSS 4** + shadcn/ui (Memphis design tokens)
- **Auth.js (NextAuth v5)** with demo credentials, route protection in `proxy.ts`
- **Pyodide 0.27** (Python 3.12 in a Web Worker) and **Monaco** editor, both lazy-loaded from jsDelivr
- **Anthropic SDK**: Veda uses `claude-sonnet-5-5` (chat, explain, debug, interviews) and `claude-haiku-5-5` (hints, quizzes)
- **Zod** content schema, **Recharts**, **jsPDF**, **@tanstack/react-virtual**
- **Playwright** + **axe-core** end-to-end and accessibility tests, GitHub Actions CI

## Run it locally

```bash
npm install
cp .env.example .env.local     # then set AUTH_SECRET:  npx auth secret
npm run dev                    # http://localhost:3000
```

### Environment variables

| Variable | Required | Default | What it does |
|---|---|---|---|
| `AUTH_SECRET` | yes | none | Signs the session cookie. Generate with `npx auth secret` or `openssl rand -base64 32` |
| `AUTH_URL` | production | none | The deployed URL, e.g. `https://pylearn-demo.vercel.app` |
| `AUTH_TRUST_HOST` | yes | `true` | Trust the Host header (`next start`, Vercel) |
| `NEXT_PUBLIC_SITE_URL` | no | `https://pylearn-demo.vercel.app` | Canonical URL for metadata, the sitemap and OG images |
| `GITHUB_REPO` | no | placeholder | `owner/repo`: the Unit V "Open in Colab" buttons open notebooks from it |
| `ANTHROPIC_API_KEY` | no | empty | Live AI for Veda. **Empty means demo mode** (sample answers, scripted interview) |
| `VEDA_RATE_LIMIT_PER_HOUR` | no | `30` | Veda messages per user per hour (plus 60/hour per IP, 10 interviews/day) |
| `VEDA_MODEL_MAIN` | no | `claude-sonnet-5-5` | Model for chat, explain, debug, ELI10 and interviews |
| `VEDA_MODEL_FAST` | no | `claude-haiku-5-5` | Model for hints and quizzes |

The Anthropic key is read only on the server. `npm run test:bundle` checks that no client JavaScript mentions it.

## Scripts

| Command | What it runs |
|---|---|
| `npm run dev` / `npm run build` / `npm start` | Next.js (the `pre` steps copy `python-programs/` to `public/programs/` for Download .py) |
| `npm run lint` / `npm run typecheck` | ESLint / `next typegen && tsc` |
| `npm run validate:content` | Zod schema + counts for all 27 topic JSON files |
| `npm run test:bundle` | After a build: fails if `ANTHROPIC` or `sk-ant-` appears in `.next/static` |
| `npm run test:e2e` | Playwright against a production build (auth, topics, Veda, interview, new pages, axe, all 27 topics). On Windows without Playwright's Chromium: `PW_CHANNEL=msedge npm run test:e2e` |

## Project structure

```
app/                      routes: landing, /login, /learn, (app)/ logged-in pages, api/ (auth, veda, veda/interview)
components/               UI by area: code/, topic/, veda/, interview/, playground/, teacher/, layout/, ui/
content/unit-N/*.json     27 topic files (generated, see content-src/)
content-src/              topic sources in Python + the builder that runs every example for real
lib/                      syllabus, auth, progress store, content loader, pyodide/ runner, veda/ (prompts, pool, engine)
python-programs/          one runnable .py per topic, run_all.py, Unit V notebooks and requirements
tests/e2e/                Playwright specs
prompts/, .claude/skills/ the 8 build prompts and their phase checkers
```

## Add or change a topic

1. Write or edit the source in `content-src/unit_N/<slug>.py` using the helpers in `content-src/_dsl.py`; any Unit I–III file is a template. The content rules are in `prompts/04_content_units_1_to_3.md` §1: 4 examples, 10 practice, 10 interview (4/4/2), 3 coding problems with 5 tests each.
2. Build it: `python content-src/build_all.py <slug>`. This runs every example, computes the true outputs, checks each solution passes and each starter fails, then writes `content/unit-N/<slug>.json` and `python-programs/unit-N/NN_<slug>.py`.
3. Validate: `npm run validate:content`.

Unit V needs the pinned library environment described in `content-src/README.md`.

## Run the Python programs

```bash
python python-programs/run_all.py              # every topic file; Unit V prints SKIP for missing libraries
python python-programs/unit-4/21_tkinter_intro.py   # opens a real Tkinter window
pip install -r python-programs/requirements-unit5.txt  # optional Unit V libraries
```

## What runs in the browser (Pyodide limits)

| Library | In the browser | How PyLearn shows it |
|---|---|---|
| Python standard library | yes | Runnable |
| NumPy, Pandas, SciPy, StatsModels, scikit-learn | yes (loaded on first import) | Runnable |
| Matplotlib | yes | Runnable; the plot shows as an image |
| NLTK | partly (no corpora downloads) | Runnable where possible |
| Tkinter | no (needs a desktop window) | Code + window preview + "Run this on your PC" |
| Seaborn, Plotly | no / slow | Real output and chart image + Open in Colab |
| XGBoost, ELI5, TensorFlow, PyTorch, Keras, spaCy, Gensim | no | Real pre-computed output + Open in Colab |

## Deploy (Vercel)

```bash
npx vercel login
npx vercel link            # project name: pylearn (or pylearn-demo if taken)
# set the variables above for Production and Preview in the Vercel dashboard or with `vercel env add`
npx vercel --prod
```

Known limits of the demo deployment:

- **Rate limits and interview sessions are in memory.** On Vercel they are per server instance, so a mock interview can end early if a different instance serves it. Move `lib/veda/rateLimit.ts` and the sessions in `lib/veda/interviewEngine.ts` to Upstash Redis for production. Both files have comments on how.
- **No server-side storage:** progress and reports live in each browser.

## Disclaimer

Demo project. Veda is AI and may be wrong, so check important answers, and it is not a substitute for your teacher. The teacher view shows invented demo data. Not affiliated with the Python Software Foundation; "Python" is a registered trademark of the PSF.
