---
name: pylearn-scaffold
description: "Build PyLearn phase 1: Next.js 15 scaffold, design tokens, brand, navbar/footer/AppShell, landing page and public /learn syllabus page. Use when the user says 'pylearn scaffold', 'phase 1', 'build the PyLearn landing page' or 'set up the PyLearn app'."
---

# pylearn-scaffold: PyLearn phase 1 of 8

This is the project skill version of [`prompts/01_scaffold_design_system_landing.md`](../../../prompts/01_scaffold_design_system_landing.md). The app plan is in [`PLAN.md`](../../../PLAN.md).

## How to use this skill
1. Work from the PyLearn project root (this repository's root folder). Check that the earlier phases (1–1) are done before you start.
2. Follow the **Build spec** below exactly. Do only this phase.
3. When you finish, run the checker and fix every FAIL:
   ```bash
   python .claude/skills/pylearn-scaffold/check_phase1.py --run
   ```
4. Then do the manual browser checks in the spec's **Acceptance** list, which the script can't verify.
5. Stop, summarise the files you changed, and suggest committing (`git commit -m "phase 1: pylearn-scaffold"`).

---

## Build spec

## Role
You are a senior front-end engineer and product designer. You build production-quality, accessible, fast web apps with Next.js. Write clean, typed, componentised code. **Do only what this prompt asks, then stop and give me a summary of the files you created and how to run them.**

## Project context
**PyLearn** is a demo Python learning web app that will be deployed to `pylearn.vercel.app`. It teaches a 5-unit university syllabus (27 topics). Each topic has Theory, runnable Code (Python in the browser via Pyodide), Practice, Interview Q&A and Coding Questions. It also has **Veda**, an AI tutor and mock interviewer that is available only after login. Every login is a demo login (no database). The audience is BSc/BCA/BTech beginners in India, and people preparing for fresher Python interviews.

This prompt builds the **app shell, the design system, the public landing page and the public syllabus page**. Auth, topic pages and Veda come in later prompts, so leave clean placeholders for them.

## 1. Project setup
- `npx create-next-app@latest . --ts --tailwind --eslint --app --src-dir=false --import-alias "@/*"` (the folder already contains `PLAN.md`, `prompts/` and `.venv/`; keep them, and add `.venv/` to `.gitignore`).
- Install: `shadcn` (init, style "new-york", base colour "neutral"), `lucide-react`, `next-themes`, `clsx`, `tailwind-merge`, `framer-motion`.
- Add these shadcn components: button, card, badge, tabs, accordion, dialog, dropdown-menu, input, label, progress, separator, sheet, skeleton, sonner (toasts), tooltip, avatar, select, switch, scroll-area.
- TypeScript `strict: true`. Add npm scripts: `dev`, `build`, `start`, `lint`, `typecheck` (`tsc --noEmit`).
- `git init` if there is no repo, with a first commit.

## 2. Design system (`app/globals.css` + `lib/design.ts`)
Define these as CSS variables for light and dark mode, and map them into the Tailwind theme. **No component may use a hex colour directly.**

| Token | Light | Dark | Use |
|---|---|---|---|
| `--background` | `#FFFFFF` | `#0B0B14` | page |
| `--surface` | `#F7F7FB` | `#12121F` | cards, sidebars |
| `--foreground` | `#111827` | `#E5E7EB` | body text |
| `--muted` | `#6B7280` | `#9CA3AF` | secondary text |
| `--border` | `#E5E7EB` | `#262637` | lines |
| `--primary` | `#4F46E5` | `#818CF8` | buttons, links, active tab |
| `--accent` | `#F59E0B` | `#FBBF24` | streaks, highlights, "new" |
| `--veda` | `#8B5CF6` | `#A78BFA` | everything Veda (FAB, chat bubbles, badges) |
| `--success` | `#10B981` | `#34D399` | correct, passed |
| `--error` | `#F43F5E` | `#FB7185` | wrong, failed |
| `--code-bg` | `#0F172A` | `#0F172A` | code blocks (always dark) |

- Fonts via `next/font/google`: **Inter** (UI, variable `--font-sans`) and **JetBrains Mono** (code, `--font-mono`).
- Type scale: 12 / 14 / 16 (body) / 18 / 20 / 24 / 30 / 36 / 48 / 60 px. Line height 1.6 for body text, 1.2 for headings.
- Radius 12px on cards, 8px on inputs and buttons, 9999px on pills. Spacing follows a 4px grid. Shadow: one soft elevation (`0 1px 2px rgb(0 0 0 / .06), 0 4px 16px rgb(0 0 0 / .06)`).
- Motion: 150ms ease-out for hover and focus, 250ms for panels. Respect `prefers-reduced-motion` (turn off all non-essential animation).
- Unit colours, used for unit badges and card top borders: Unit I indigo, Unit II teal `#14B8A6`, Unit III orange `#F97316`, Unit IV pink `#EC4899`, Unit V cyan `#06B6D4` (as tokens `--unit-1`…`--unit-5`).
- Focus ring: 2px `--primary` with a 2px offset on every interactive element.

## 3. Brand
- Wordmark component `components/brand/Logo.tsx`: "Py" in `--primary` + "Learn" in `--foreground`, Inter 700, beside a simple SVG mark (a rounded square containing `>_`). **Do not use the Python logo or the PSF snakes.**
- Favicon and `app/icon.svg` use the same mark. Add `app/opengraph-image.tsx` (1200×630): the wordmark, "Learn Python. Practise. Ace the interview." and five unit pills.

## 4. Layout and navigation
- `app/layout.tsx`: ThemeProvider (system default), Toaster, skip-to-content link, `<html lang="en">`.
- `components/layout/Navbar.tsx` (sticky, 64px, blurred background): the logo, then links Learn · Interview · Playground · Veda (with a violet "AI" badge), then a theme toggle and **Log in** (primary button). On screens below 768px, the links collapse into a `Sheet` drawer.
- `components/layout/Footer.tsx`: logo, a "Demo project — no real accounts or payments" note, links (Syllabus, Login, GitHub placeholder), © 2026 PyLearn.
- `components/layout/AppShell.tsx` (used by logged-in pages later): a left sidebar (240px, collapsible to 64px icons) with Dashboard, Learn, Veda, Mock Interview, Interview Bank, Playground and Profile, plus the top bar. Build it now with static links, and mark it `// auth wiring in prompt 2`.

## 5. Syllabus data (`lib/syllabus.ts`)
Create a typed constant holding the 5 units and 27 topics. Each topic has `{ unit, slug, order, title, subPoints[], hours, runnable: "full" | "partial" | "none" }`. Use exactly these:

**Unit I — Introduction to Python (10 hrs)**: 1 `features-setup-syntax` Features of Python, setting up path, basic syntax · 2 `variables-datatypes-operators` · 3 `conditional-statements` (if, if-else, nested if-else) · 4 `looping` (for, while, nested loops) · 5 `control-statements` (break, continue, pass) · 6 `strings` (accessing strings, basic operations) · 7 `lists` · 8 `tuples` · 9 `dictionaries` · 10 `functions` (defining, calling, types).
**Unit II — Classes, Objects & Inheritance (12 hrs)**: 11 `classes-user-defined-types` · 12 `objects-instances` · 13 `single-inheritance` · 14 `multilevel-inheritance` · 15 `interfaces-polymorphism`.
**Unit III — Modules, Packages & Exceptions (7 hrs)**: 16 `builtin-modules-importing` · 17 `random-module` · 18 `user-defined-modules` · 19 `packages` · 20 `exception-handling`.
**Unit IV — GUI Programming (8 hrs)**: 21 `tkinter-intro` (runnable: none) · 22 `tkinter-widgets` Frame, Button, Label, Entry (runnable: none).
**Unit V — Python Libraries (8 hrs)**: 23 `statistical-analysis` NumPy, SciPy, Pandas, StatsModels (full) · 24 `data-visualization` Matplotlib, Seaborn, Plotly (partial) · 25 `ml-modelling` Scikit-learn, XGBoost, ELI5 (partial) · 26 `deep-learning` TensorFlow, PyTorch, Keras (none) · 27 `nlp` NLTK, spaCy, Gensim (partial).

Spread each unit's hours across its topics (whole or half hours). Export helpers `getUnit(n)`, `getTopic(unit, slug)`, `nextTopic()` and `prevTopic()`.

## 6. Landing page `/` (public)
Section order and copy (use this copy exactly):
1. **Hero**: eyebrow pill "Free demo · 27 topics · AI tutor". H1 **"Learn Python by running it — right in your browser."** Subhead: "Theory, live code, practice, interview questions and coding challenges for every topic in your syllabus, with Veda, an AI tutor who gives you hints before answers." CTAs: **"Try the demo"** (primary, links to `/login`) and **"See the syllabus"** (ghost, links to `/learn`). On the right, an animated mock code card (Monaco-like, static) showing a `for` loop and its output appearing line by line (CSS or framer-motion, under 3s, no autoplay loop if reduced motion is on).
2. **Stat strip**: 5 Units · 27 Topics · 270+ Interview Q&A · 80+ Coding problems · 0 installs.
3. **"Every topic, five ways"**: 5 feature cards with lucide icons, one for each tab (Theory, Code, Practice, Interview Q&A, Coding Questions). Each has one sentence.
4. **Syllabus preview**: 5 unit cards (unit colour top border, hours, topic count, the first 3 topic names, then "View all →").
5. **Meet Veda**: a violet section with a mock chat. Student: "Why does my loop never stop?" Veda: "Let's check: what changes `i` inside your `while`? Hint: look at line 3." List Veda's 5 abilities: Explain topic, Debug my code, Give me a hint, Quiz me, Explain like I'm 10. Second card: **AI Mock Interviewer**, which scores you 0–10 per answer and gives a report card. CTA: "Log in to talk to Veda".
6. **How it works**: 3 steps (Pick a demo account → Learn and run code → Practise with Veda).
7. **Demo accounts**: a table of the 3 demo logins (Student / Teacher / Admin, password `demo123`) and a "Log in instantly" button.
8. **FAQ** (shadcn accordion): Is it free? · Do I need to install Python? · Does it work on mobile? · Can GUI (Tkinter) code run in the browser? (No: you get the code, a preview mock and "run it on your PC" steps) · What is Veda and is it always right? (It's an AI. Verify its answers. Not a substitute for your teacher.) · Is my data saved? (Only in your browser's localStorage.)
9. **Final CTA band** and the footer.

## 7. Syllabus page `/learn` (public)
- Header: "Syllabus" + total hours (45) + a search input that filters topics by title or sub-point as you type.
- 5 unit sections, each a responsive grid (1/2/3 columns) of topic cards: order number, title, sub-point chips (at most 3, then "+n"), hours, a runnable badge ("Runs in browser" in green / "Partly in browser" in amber / "Code + preview" in grey), and a progress ring placeholder.
- Clicking a card goes to `/learn/{unit}/{slug}` (that route is built in prompt 3; for now create a placeholder page that shows the topic title and "Coming in phase 3").

## 8. SEO, accessibility and performance
- Metadata in `layout.tsx`: title template `%s · PyLearn`, description, `metadataBase: https://pylearn.vercel.app`, OG and Twitter cards.
- JSON-LD on `/`: `Course` (name "Python Programming — Units I–V", provider PyLearn, `hasCourseInstance` online), plus `FAQPage` built from the FAQ.
- `app/sitemap.ts` and `app/robots.ts` (allow `/`, `/learn`; disallow `/api`, `/dashboard`, `/veda`).
- Semantic landmarks, one `h1` per page, alt text, colour contrast ≥ 4.5:1 in both themes, everything usable by keyboard.
- Use server components by default. Only interactive parts get `"use client"`. No layout shift from fonts.

## 9. Files to create (at minimum)
```
app/layout.tsx  app/page.tsx  app/globals.css  app/learn/page.tsx
app/learn/[unit]/[topic]/page.tsx (placeholder)  app/sitemap.ts  app/robots.ts
app/icon.svg  app/opengraph-image.tsx  app/not-found.tsx
components/brand/Logo.tsx  components/layout/{Navbar,Footer,AppShell,ThemeToggle}.tsx
components/landing/{Hero,StatStrip,FeatureGrid,SyllabusPreview,MeetVeda,HowItWorks,DemoAccounts,Faq,FinalCta}.tsx
components/learn/{TopicCard,UnitSection,SyllabusSearch}.tsx
lib/{syllabus,design,utils}.ts
```

## Acceptance (check all of these before you stop)
- [ ] `npm run build`, `npm run lint` and `npm run typecheck` pass with 0 errors.
- [ ] `/` renders all 9 sections in light and dark mode. The theme toggle works and remembers your choice after a reload.
- [ ] `/learn` shows 5 units and 27 topic cards. Typing "loop" in search leaves only the topics that match.
- [ ] At 375px wide there is no horizontal scroll, the nav collapses into the drawer, and the hero stacks.
- [ ] Every interactive element can be reached with Tab and shows a visible focus ring.
- [ ] `grep -rn "#[0-9A-Fa-f]\{6\}" components app --include=*.tsx` returns no colour literals (tokens only, except in `opengraph-image.tsx`).
- [ ] Lighthouse (mobile) on `/`: Performance ≥ 90, Accessibility ≥ 95, SEO ≥ 95.

**Stop here.** Summarise what you built and wait for prompt 2.
