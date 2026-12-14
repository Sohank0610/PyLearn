# PyLearn — Build Prompts (run in order)

PyLearn is a demo Python learning web app at **https://pylearn.vercel.app** (fallback: `pylearn-demo.vercel.app`).
It covers the 5-unit syllabus (27 topics). Each topic has Theory, runnable Code, Practice, Interview Q&A and Coding Questions. The app also has **Veda**, an AI tutor and mock interviewer that opens only after login. Every login is a demo login.

Source of truth: [`../PLAN.md`](../PLAN.md). Each prompt below is self-contained, so you can copy and paste it into Claude Code (or Cursor / Lovable / Bolt) from inside `C:\Users\lh\Desktop\PyLearn`.

| # | Prompt file | Builds | Depends on | Est. time |
|---|---|---|---|---|
| 1 | `01_scaffold_design_system_landing.md` | Next.js app, design system, layout, landing page, syllabus page | — | 1–2 h |
| 2 | `02_demo_login_auth_dashboard.md` | Demo login page, NextAuth, middleware, dashboard, profile | 1 | 1–2 h |
| 3 | `03_topic_page_engine.md` | 5-tab topic page, Monaco + Pyodide runner, MCQ checker, test-case runner, progress | 2 | 2–3 h |
| 4 | `04_content_units_1_to_3.md` | 20 topic JSON files + 20 `.py` programs (Units I–III) | 3 | 3–5 h |
| 5 | `05_content_units_4_5_and_programs.md` | 7 topic JSONs (Tkinter, libraries), `run_all.py`, schema validator | 4 | 2–3 h |
| 6 | `06_veda_ai_tutor.md` | `/api/veda`, chat page, floating "Ask Veda" button, demo mode, rate limit | 3 | 2 h |
| 7 | `07_veda_ai_interviewer.md` | Interviewer mode, scoring JSON, report card + PDF, history chart | 6 | 2–3 h |
| 8 | `08_extras_qa_deploy.md` | Interview bank, playground, teacher view, a11y/SEO/perf pass, Vercel deploy | 1–7 | 2 h |

## How to use
1. Open the PyLearn folder in VS Code and start Claude Code.
2. Paste prompt 1. Let it finish **and stop**. Check it with the "Acceptance" list at the end of the prompt.
3. Commit (`git commit -m "phase 1: scaffold"`), then paste the next prompt.
4. Prompt 4 is long. If the builder runs out of context, split it with the per-topic template inside it (one topic per run).

## Shared decisions (every prompt follows these)
- **Stack:** Next.js 15 App Router + TypeScript (strict), Tailwind CSS v4, shadcn/ui, lucide-react icons, `next-themes`, NextAuth v5 (Credentials), `@monaco-editor/react`, Pyodide 0.27 (CDN, Web Worker), Anthropic SDK (`claude-sonnet-5-5` for answers and scoring, `claude-haiku-5-5` for cheap hint and quiz passes), Recharts, `jspdf`.
- **No database.** Demo users are hard-coded. Progress and interview history live in `localStorage`, under keys namespaced per user: `pylearn:{email}:progress` and `pylearn:{email}:interviews`.
- **Design tokens** (defined in prompt 1, never hard-code colours elsewhere): primary indigo `#4F46E5`, accent amber `#F59E0B`, Veda violet `#8B5CF6`, success `#10B981`, error `#F43F5E`; fonts Inter (UI) + JetBrains Mono (code); radius 12px; 4px spacing grid.
- **Demo accounts:** `student@pylearn.demo`, `teacher@pylearn.demo`, `admin@pylearn.demo`; the password for all three is `demo123`.
- **Protected routes:** `/dashboard`, `/learn/*` topic pages, `/veda`, `/veda/interview`, `/interview`, `/playground`, `/profile`, `/teacher`. The public routes are `/`, `/login` and `/learn` (the syllabus map).
- PyLearn is an original brand. Don't use the Python logo. Use the PyLearn wordmark from prompt 1.
