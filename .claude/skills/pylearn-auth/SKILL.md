---
name: pylearn-auth
description: "Build PyLearn phase 2: demo login page (Student/Teacher/Admin one-click), NextAuth credentials, middleware route protection, roles, localStorage progress store, dashboard and profile. Use when the user says 'pylearn login', 'demo login pages', 'phase 2' or 'PyLearn dashboard'."
---

# pylearn-auth: PyLearn phase 2 of 8

This is the project skill version of [`prompts/02_demo_login_auth_dashboard.md`](../../../prompts/02_demo_login_auth_dashboard.md). The app plan is in [`PLAN.md`](../../../PLAN.md).

## How to use this skill
1. Work from the PyLearn project root (`C:\Users\lh\Desktop\PyLearn`). Check that the earlier phases (1–1) are done before you start.
2. Follow the **Build spec** below exactly. Do only this phase.
3. When you finish, run the checker and fix every FAIL:
   ```bash
   python .claude/skills/pylearn-auth/check_phase2.py --run
   ```
4. Then do the manual browser checks in the spec's **Acceptance** list, which the script can't verify.
5. Stop, summarise the files you changed, and suggest committing (`git commit -m "phase 2: pylearn-auth"`).

---

## Build spec

## Role
You are a senior full-stack Next.js engineer and UX designer. Reuse the design tokens and components from phase 1, and never hard-code colours. **Build only this phase, then stop and summarise.**

## Project context
PyLearn (`pylearn.vercel.app`) is a demo Python learning app. Phase 1 built the shell, the design system (`app/globals.css`, tokens `--primary`, `--veda`, `--accent` and so on), the landing page, the `/learn` syllabus page and `lib/syllabus.ts` (5 units, 27 topics). **There is no database.** Users are hard-coded demo accounts, and all user data lives in `localStorage`.

This phase adds: **demo login, route protection, roles, the dashboard, the profile page and the progress store.**

## 1. Demo users (`lib/demoUsers.ts`)
```ts
export const DEMO_USERS = [
  { id: "u-student", email: "student@pylearn.demo", password: "demo123", name: "Aarav Sharma", role: "student", avatar: "AS", level: "beginner" },
  { id: "u-teacher", email: "teacher@pylearn.demo", password: "demo123", name: "Prof. Meera Iyer", role: "teacher", avatar: "MI", level: "advanced" },
  { id: "u-admin",   email: "admin@pylearn.demo",   password: "demo123", name: "Admin",            role: "admin",   avatar: "AD", level: "advanced" },
] as const;
```
Compare passwords on the server with a constant-time compare. Never send the passwords list to the client bundle (keep this file server-only with `import "server-only"`; the login page shows the demo emails from a separate public constant).

## 2. Auth (`lib/auth.ts`, NextAuth v5)
- A Credentials provider that validates against `DEMO_USERS`. The JWT session strategy puts `{ id, name, email, role, level }` in the token and the session.
- `AUTH_SECRET` comes from env. In dev, generate one if it is missing and log a warning.
- `app/api/auth/[...nextauth]/route.ts` exports the handlers. Sessions last 7 days.
- Helpers: `getCurrentUser()` (server), `requireUser()` (redirects to `/login?next=…`), `requireRole("teacher" | "admin")`.

## 3. Route protection (`proxy.ts`; Next.js 16 renamed middleware to proxy)
- Protect `/dashboard`, `/learn/:unit/:topic`, `/veda/:path*`, `/interview`, `/playground`, `/profile` and `/teacher`. If the user is not logged in, redirect to `/login?next=<original path>`.
- `/teacher` requires role `teacher` or `admin`; anyone else goes to `/dashboard` with the toast "Teachers only".
- `/`, `/learn` and `/login` stay public. A logged-in user who visits `/login` goes to `/dashboard`.
- Only accept a `next` that starts with `/` and not `//` (this prevents open redirects).

## 4. Login page `/login` (design this carefully; it's the first screen most visitors see)
Layout: split screen on desktop (left 45%: a brand panel in an indigo→violet gradient with the logo, the tagline "Learn. Run. Practise. Ace it." and 3 rotating testimonial-style tips; right: the form). On mobile, a single column with a small brand header.

Form card (max width 420px):
- H1 "Welcome back", subtext "This is a demo: pick an account below or use the credentials shown."
- **3 large demo buttons** (one tap logs you in): an icon + role + email for each.
  - 🎓 **Continue as Student**: student@pylearn.demo
  - 👩‍🏫 **Continue as Teacher**: teacher@pylearn.demo
  - 🛡️ **Continue as Admin**: admin@pylearn.demo
- A divider "or sign in with email".
- Email + password inputs (labels, `autocomplete="username"` / `"current-password"`, a show/hide password toggle), and a **Sign in** button with a loading spinner.
- Errors: an inline red message, "Those credentials don't match a demo account. Password for all demo accounts is demo123." Shake the card once (disabled if reduced motion is on).
- An info box: "No sign-up needed. Nothing you do here leaves your browser except messages you send to Veda."
- After success: redirect to `next` or `/dashboard`, with the toast "Signed in as {name}".
- Client-side throttle: after 5 failed attempts, disable the form for 30s with a countdown. The server must also reject more than 10 attempts per minute per IP (use an in-memory map; this is a demo).

## 5. Logged-in shell
Wire `AppShell` from phase 1 to the session: the sidebar shows the user's avatar and initials, name and a role badge. The user menu has Profile, Theme and **Log out** (signs out, goes to `/`, toast "Signed out"). The Teacher link appears only for teacher and admin. On mobile, show a bottom tab bar (Home, Learn, Veda, Interview, Profile).

## 6. Progress store (`lib/progress.ts`, client)
A typed localStorage store, key `pylearn:{email}:progress`, versioned (`v: 1`), with safe JSON parse (fall back to empty on a corrupt value).
```ts
type TopicProgress = {
  theoryRead: boolean; examplesRun: string[]; // example titles run at least once
  practice: { [qIndex: number]: { correct: boolean; at: string } };
  codingSolved: string[]; interviewViewed: number;
  lastVisited: string; // ISO
};
type Progress = { v: 1; topics: Record<string /* "1/looping" */, TopicProgress>; streak: { count: number; lastDay: string }; xp: number };
```
- Topic completion % = theory 20% + at least 2 examples run 20% + practice score × 30% + coding solved ⁄ 3 × 30%.
- XP: +5 per example run (first time only), +10 per correct practice answer (first time), +30 per coding problem solved, +50 per finished mock interview.
- Streak: +1 on the first activity of each local calendar day; reset to 1 if a day is missed.
- Export a hook `useProgress()` with `markTheoryRead`, `recordExampleRun`, `recordPractice`, `recordCodingSolved`, `recordVisit`, `topicPercent(unit, slug)`, `unitPercent(unit)`, `overallPercent()` and `reset()`. Notify components in other tabs through the `storage` event.

## 7. Dashboard `/dashboard`
Grid on desktop (12 columns), stacked on mobile:
1. A greeting ("Good evening, Aarav 👋", based on the local time of day) and today's date.
2. **Continue learning**: a big card for the last visited topic with its % and a "Resume" button. A new user sees "Start with Unit I → Features of Python".
3. **Stat tiles**: Overall progress %, Streak 🔥, XP, Topics completed x/27, Mock interviews taken.
4. **Progress by unit**: 5 horizontal bars in the unit colours, with % labels.
5. **Recent practice scores**: the last 5 topics practised, with score x/10.
6. **Mock interview history**: an empty state for now ("Take your first AI mock interview" → `/veda/interview`). The chart is wired in prompt 7.
7. **Ask Veda** card (violet): "Stuck? Ask Veda about any topic" → `/veda`.

Every widget has a skeleton loader (until localStorage hydrates, to avoid a hydration mismatch) and a friendly empty state.

## 8. Profile `/profile`
Avatar, name, email, role, level (read-only: "demo account"). Settings: theme (Light / Dark / System), code font size (13/14/16), Veda answer style (Short / Detailed), stored in `pylearn:{email}:settings`. A danger zone: **Reset my progress** (confirm dialog → `reset()`) and **Clear interview history**. Finally, Log out.

## 9. Teacher view `/teacher` (basic now, filled in prompt 8)
A placeholder page, visible only to teacher and admin, that says "Class progress (demo data) — coming in phase 8".

## Acceptance
- [ ] Logged out → `/dashboard`, `/learn/1/looping`, `/veda` and `/profile` all redirect to `/login?next=…`. After login you land on the original page.
- [ ] Each of the 3 demo buttons logs in with one click. A wrong password shows the inline error. 5 failures lock the form for 30s.
- [ ] `/login?next=//evil.com` goes to `/dashboard` after login, not to evil.com.
- [ ] A student visiting `/teacher` is redirected with the "Teachers only" toast. A teacher can open it.
- [ ] The dashboard shows empty states for a fresh user. After you call `recordExampleRun` from the console, the XP and progress tiles update without a reload.
- [ ] Reset progress empties every tile. Logging out and logging in as a different demo user shows that user's own separate progress.
- [ ] Build, lint and typecheck pass, and there are no hydration warnings in the console.
- [ ] Demo passwords don't appear in any client JS chunk (`grep -r "demo123" .next/static` matches only the public helper text "demo123" on the login page and in the error message, never the `DEMO_USERS` array).

**Stop here** and wait for prompt 3.
