---
name: pylearn-deploy
description: "Finish and ship PyLearn: interview bank, playground, teacher demo view, accessibility/performance/security-header pass, Playwright e2e + CI, README, and deploy to pylearn.vercel.app (fallback pylearn-demo). Use for 'deploy PyLearn', 'phase 8', 'ship to Vercel', 'QA pass'."
---

# pylearn-deploy: PyLearn phase 8 of 8

This is the project skill version of [`prompts/08_extras_qa_deploy.md`](../../../prompts/08_extras_qa_deploy.md). The app plan is in [`PLAN.md`](../../../PLAN.md).

## How to use this skill
1. Work from the PyLearn project root (this repository's root folder). Check that the earlier phases (1–7) are done before you start.
2. Follow the **Build spec** below exactly. Do only this phase.
3. When you finish, run the checker and fix every FAIL:
   ```bash
   python .claude/skills/pylearn-deploy/check_phase8.py --run
   ```
4. Then do the manual browser checks in the spec's **Acceptance** list, which the script can't verify.
5. Stop, summarise the files you changed, and suggest committing (`git commit -m "phase 8: pylearn-deploy"`).

---

## Build spec

## Role
You are a senior full-stack engineer and release manager. You finish features, harden quality (accessibility, performance, SEO, security) and ship to Vercel with a verified checklist. **Do not mark anything done until you have checked it in a browser.**

## Project context
PyLearn (`pylearn.vercel.app`) is a demo Python learning app with demo logins, 27 topics (Theory, Code, Practice, Interview Q&A, Coding), a Pyodide runner, and Veda (Tutor + Interviewer). This phase adds the remaining pages, runs a full quality pass and deploys.

## 1. Interview bank `/interview`
- Every `interview[]` item from all 27 topics (~270 questions) on one page.
- Filters: Unit (multi-select chips), Topic (select), Level (Basic / Intermediate / Advanced), "Hide ones I knew" (uses the "I knew this" flags from prompt 3), and full-text search (debounced 200ms, highlights matches).
- Each card: the question, unit/topic chips, the level badge, an expandable markdown answer, "I knew this", Copy, and **"Practise with Veda"** (opens the interviewer with `scope=topic`).
- A "Random 10" button (shuffle mode, flash-card style: reveal answer → Knew it / Didn't know, then a score at the end).
- **Export**: download the filtered list as Markdown or PDF ("PyLearn-Interview-Bank.pdf").
- Virtualise the list (`@tanstack/react-virtual`) so 270 cards scroll smoothly.

## 2. Playground `/playground`
- A full-height Monaco editor + output panel (side by side on desktop, a tab switch on mobile), with a "Keep variables" toggle, an Input drawer, and package auto-loading (prompt 3 runner).
- Starter snippets dropdown: Hello world, FizzBuzz, Pandas DataFrame, Matplotlib plot, Class example, Try/except.
- `?code=<base64>` loads shared code (from Veda's "Run in Playground" button). A **Share** button copies such a URL (maximum 8 KB of code; above that, show "Too long to share. Download instead.").
- Autosave to `pylearn:{email}:playground`, **Download .py**, and **Ask Veda about this code**.

## 3. Teacher view `/teacher` (teacher and admin only)
Because there's no database, show **demo class data** from `lib/demoClass.ts`: 24 fictional students (Indian names, generated with a seeded RNG), each with a progress % per unit, XP, streak, practice average and last interview score.
- Summary tiles: class average progress, active this week, average interview score, and the topic with the lowest average.
- A heatmap: students × 27 topics (cell = completion %, colour scale from `--surface` to `--primary`).
- A sortable, searchable student table, with a click-through to a student drawer (unit bars, interview trend).
- "Weakest topics this week": the top 5, with a "Share practice set" button that copies a link list.
- The **current logged-in demo student's real localStorage progress** appears as an extra highlighted row, "You (demo)", so the teacher view feels live.
- Banner: "Demo data: in a real deployment this would come from a database."
- Admin also sees `/teacher?tab=usage`: Veda request counts and estimated cost (from the server's in-memory counters since the last boot, with demo numbers if none), and a rate-limit setting display.

## 4. Quality pass (fix everything you find)
**Accessibility**: run `@axe-core/playwright` on `/`, `/login`, `/dashboard`, `/learn`, `/learn/1/looping` (each tab), `/veda`, `/veda/interview`, `/interview`, `/playground` and `/teacher` → 0 serious or critical issues. Check keyboard-only completion of: login → open a topic → run code → answer an MCQ → ask Veda. Check that the screen-reader labels make sense.
**Performance**: Lighthouse mobile ≥ 90 Performance and ≥ 95 Accessibility / Best Practices / SEO on `/`, `/learn` and `/login`. LCP < 2.5s and CLS < 0.05. Monaco, Pyodide, Recharts and jspdf are all lazy-loaded.
**Responsive**: check 360, 390, 768, 1024, 1280 and 1536 widths in both themes. No horizontal scroll, and touch targets ≥ 44px.
**Security headers** (`next.config.ts` `headers()`): a CSP that allows only self, `cdn.jsdelivr.net` (Pyodide and Monaco), `fonts.gstatic.com`, `data:` and `blob:` for images and workers, and `connect-src 'self' cdn.jsdelivr.net`. Also `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`, a `Permissions-Policy` (camera=(), microphone=(), geolocation=()), and `X-Content-Type-Options: nosniff`. All Anthropic calls go only through the server.
**Robustness**: an error boundary per route (`error.tsx`) with "Something broke. Try again / Go to dashboard". A friendly `not-found.tsx`. An offline banner when `navigator.onLine` is false.
**Content QA**: `npm run validate:content` 27/27; a Playwright test opens every topic and checks that the 5 tabs render without console errors.

## 5. Tests (Playwright, `tests/e2e/`)
1. `auth.spec.ts`: logged-out redirects, all 3 demo buttons, a wrong password, the open-redirect guard, the teacher-only route.
2. `topic.spec.ts`: an example run matches the output, the infinite-loop timeout, practice scoring, coding hidden tests, progress on the dashboard.
3. `veda.spec.ts` (demo mode): chips stream replies, the Ctrl+K sheet, the 429 path (lower the limit through env in tests).
4. `interview.spec.ts` (demo mode): a full 5-question interview → report → PDF download event → dashboard trend point.
5. `a11y.spec.ts`: the axe checks above.
Add `npm run test:e2e`, and a GitHub Actions workflow `.github/workflows/ci.yml` that runs lint, typecheck, validate:content, build, the e2e tests, and `python python-programs/run_all.py`.

## 6. README.md (project root)
What PyLearn is, a screenshot, the live URL, the demo accounts table, the tech stack, local setup (`npm i`, `.env.local`, `npm run dev`), the env vars table, project structure, how to add a topic (the prompt 4 template + validate), how to run the Python programs, the Pyodide limits table, and a disclaimer ("Demo project. Veda is AI and may be wrong. Not affiliated with the Python Software Foundation.").

## 7. Deploy to Vercel
1. `npm run build && npm run test:e2e` pass locally.
2. `npx vercel login` (the user does this step), then `npx vercel link`, and create the project with the name **`pylearn`**. If `pylearn.vercel.app` is taken, use **`pylearn-demo`** and update `metadataBase`, the sitemap and the README to the final URL.
3. Set the env vars for Production and Preview: `AUTH_SECRET` (`openssl rand -base64 32`), `AUTH_URL=https://pylearn.vercel.app`, `AUTH_TRUST_HOST=true`, `ANTHROPIC_API_KEY` (optional; empty means demo mode), `VEDA_RATE_LIMIT_PER_HOUR=30`, `VEDA_MODEL_MAIN=claude-sonnet-5-5`, `VEDA_MODEL_FAST=claude-haiku-5-5`, `NEXT_PUBLIC_SITE_URL`, and `GITHUB_REPO`.
4. `npx vercel --prod`. Then, on the **live URL**, re-run the smoke checklist:
   - [ ] `/` loads, the theme toggle works, and the OG image renders (check `/opengraph-image`).
   - [ ] Logged out, `/veda` → login. The Student demo button → dashboard.
   - [ ] `/learn/1/looping`: Pyodide runs an example, and the coding tests pass with the solution.
   - [ ] Veda replies (live or demo banner). A 5-question mock interview → report → PDF.
   - [ ] The teacher demo account sees `/teacher`; the student is blocked.
   - [ ] The response headers include the CSP, and there are no CSP violations in the console.
5. Print the final URL, the Lighthouse scores and any known limitations.

## Acceptance
- [ ] The interview bank, playground and teacher view all work and are responsive.
- [ ] CI is green: lint, typecheck, validate:content, build, e2e, and the Python programs.
- [ ] The production URL passes the smoke checklist above.
- [ ] The README is complete, and `.env.example` lists every variable.

**Done.** Report the live URL and a summary of all 8 phases.

---

## Reuse from phases 6-7
- The Veda routes (`/api/veda`, `/api/veda/interview`) keep state in memory: on Vercel, move `lib/veda/rateLimit.ts` and the interview sessions to Upstash Redis (see the comments there) before relying on limits across instances.
- Interview history and reports are in localStorage (`pylearn:{email}:interviews`, `InterviewRecord` in `lib/settings.ts`): the teacher view's demo data can reuse that shape.
- `AppShell` reads the pathname via `<PathAware>` (Suspense): keep that pattern for any new dynamic route without `generateStaticParams`.
- `/playground` currently only opens `?code=` links from Veda (`components/playground/PlaygroundFromLink.tsx`): phase 8 builds the full Playground there.

---

## Notes from building phase 8 (read before re-running or deploying)
- **E2E:** `npm run build` then `npm run test:e2e` (Windows without Playwright's Chromium: `PW_CHANNEL=msedge`). `tests/e2e/global-setup.ts` logs in each role once (the login limiter allows 10/min), and the web server runs with `VEDA_RATE_LIMIT_PER_HOUR=12` in demo mode. Each test starts with fresh localStorage, so check progress in the same test that makes it. Press Ctrl+K only after the FAB is visible and the page has focus.
- **CSP** (`next.config.ts`): `'unsafe-inline'` scripts (prerendered pages can't use nonces), `'wasm-unsafe-eval'` for Pyodide, cdn.jsdelivr.net for Monaco/Pyodide, blob: workers; `'unsafe-eval'` only in dev. `pages.spec.ts` checks for no CSP violations while running Python.
- **Vercel file tracing:** `/api/veda/**` and `/interview` read `content/**/*.json` at request time, so they're in `outputFileTracingIncludes`.
- **Env:** `NEXT_PUBLIC_SITE_URL` drives `metadataBase`, the sitemap and robots; `GITHUB_REPO` (inlined via `next.config` `env`) drives the Colab links.
- **Lighthouse locally is unreliable on this laptop** (benchmarkIndex 300–1,200 while busy). Calibrated (`--throttling.cpuSlowdownMultiplier=1`) /learn and /login score 90, / about 87; A11y, Best Practices and SEO 100. Measure the live URL with PageSpeed Insights.
- **Perf changes:** `experimental.inlineCss`, Bricolage `display: "optional"`, JetBrains Mono `preload: false`, 64 px favicon.
- **`.vercelignore`** keeps `.env.local`, `.venv`, prompts and dev folders out of CLI uploads; `design-system/*.css` must stay (imported by globals.css).

### Deploy notes (December 2026)
- `pylearn.vercel.app` was taken: the project is `pylearn`, served at **https://pylearn-demo.vercel.app** (`vercel domains add pylearn-demo.vercel.app pylearn`). AUTH_URL / NEXT_PUBLIC_SITE_URL point there.
- `vercel link` appends `.vercel` and `.env*` to `.gitignore`; remove the extra `.env*` line or it hides `.env.example`.
- Smoke-test the live site with the e2e suite: `E2E_BASE_URL=https://pylearn-demo.vercel.app PW_CHANNEL=msedge npx playwright test --grep-invert @local` (69 pass; the 429 test is `@local` because it needs the limit of 12).
- The keyless PageSpeed Insights API often hits its daily quota; local Lighthouse on the live URL gave Perf 77-81 (TBT on a slow CPU), A11y/BP/SEO 100, LCP 1.1-1.5 s, CLS 0.
