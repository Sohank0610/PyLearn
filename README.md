# PyLearn

A demo Python learning app (Next.js 16, demo login, Pyodide code runner) for BSc/BCA/BTech beginners: 5 units, 27 topics, each with theory, runnable code, practice, interview Q&A and coding questions, plus **Veda**, an AI tutor.

## Run it

```bash
npm install
cp .env.example .env.local   # then set AUTH_SECRET (npx auth secret)
npm run dev                  # http://localhost:3000
```

Demo accounts: `student@pylearn.demo`, `teacher@pylearn.demo`, `admin@pylearn.demo` (password `demo123`).

## Veda, the AI tutor

Veda works without any API key: it runs in **demo mode** and streams sample answers (topic-aware explanations, debugging help for common errors, quizzes built from each topic's practice questions). To turn on live AI, add these to `.env.local`, or to your host's environment variables:

```
ANTHROPIC_API_KEY=            # optional, empty = demo mode
VEDA_RATE_LIMIT_PER_HOUR=30
VEDA_MODEL_MAIN=claude-sonnet-5-5
VEDA_MODEL_FAST=claude-haiku-5-5
```

- The key is read only on the server (`app/api/veda/route.ts`). Never prefix it with `NEXT_PUBLIC_`.
- Chat, explain, debug and "Explain like I'm 10" use `VEDA_MODEL_MAIN`; hints and quizzes use `VEDA_MODEL_FAST`.
- Limits: `VEDA_RATE_LIMIT_PER_HOUR` messages per user and 60 per IP per hour (in-memory; see `lib/veda/rateLimit.ts` for the Upstash Redis swap).
- Chat history stays in the browser (`localStorage`), the last 50 messages per topic.

## Checks

```bash
npm run lint && npm run typecheck
npm run validate:content     # 27 topic JSON files
npm run build
npm run test:bundle          # after build: no ANTHROPIC / sk-ant- in client JS
```

Content authoring is described in `content-src/README.md`, and the runnable programs in `python-programs/README.md`.
