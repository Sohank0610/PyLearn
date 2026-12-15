"""Generate one Claude Code skill (SKILL.md + check_phaseN.py) per PyLearn prompt."""
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
PROMPTS = ROOT / "prompts"
SKILLS = ROOT / ".claude" / "skills"

PHASES = [
    dict(n=1, name="pylearn-scaffold", file="01_scaffold_design_system_landing.md",
         desc="Build PyLearn phase 1: Next.js 15 scaffold, design tokens, brand, navbar/footer/AppShell, landing page and public /learn syllabus page. Use when the user says 'pylearn scaffold', 'phase 1', 'build the PyLearn landing page' or 'set up the PyLearn app'.",
         paths=["package.json", "app/layout.tsx", "app/page.tsx", "app/globals.css", "app/learn/page.tsx",
                "app/sitemap.ts", "app/robots.ts", "components/brand/Logo.tsx", "components/layout/Navbar.tsx",
                "components/layout/AppShell.tsx", "lib/syllabus.ts"],
         greps=[("lib/syllabus.ts", "tkinter-widgets"), ("lib/syllabus.ts", "nlp"), ("design-system/app-tokens.css", "--veda"), ("app/globals.css", "app-tokens.css")],
         cmds=["npm run build", "npm run lint", "npm run typecheck"]),
    dict(n=2, name="pylearn-auth", file="02_demo_login_auth_dashboard.md",
         desc="Build PyLearn phase 2: demo login page (Student/Teacher/Admin one-click), NextAuth credentials, middleware route protection, roles, localStorage progress store, dashboard and profile. Use when the user says 'pylearn login', 'demo login pages', 'phase 2' or 'PyLearn dashboard'.",
         paths=["lib/demoUsers.ts", "lib/auth.ts", "proxy.ts", "app/login/page.tsx",
                "app/api/auth/[...nextauth]/route.ts", "app/(app)/dashboard/page.tsx", "app/(app)/profile/page.tsx",
                "lib/progress.ts", "app/(app)/teacher/page.tsx"],
         greps=[("lib/demoUsers.ts", "student@pylearn.demo"), ("lib/demoUsers.ts", "server-only"),
                ("proxy.ts", "/veda")],
         cmds=["npm run build", "npm run lint", "npm run typecheck"]),
    dict(n=3, name="pylearn-topic-engine", file="03_topic_page_engine.md",
         desc="Build PyLearn phase 3: the 5-tab topic page (Theory, Code, Practice, Interview Q&A, Coding), Zod content schema, Monaco + Pyodide web-worker runner, MCQ checker, hidden-test runner, progress, Tkinter window previews. Use when the user says 'topic page', 'Pyodide runner', 'phase 3'.",
         paths=["lib/content/schema.ts", "lib/content/load.ts", "lib/pyodide", "app/(app)/learn/[unit]/[topic]/page.tsx",
                "content/unit-1/looping.json", "scripts/check_content.py"],
         greps=[("lib/content/schema.ts", "coding"), ("content/unit-1/looping.json", "\"interview\"")],
         cmds=["python scripts/check_content.py", "npm run build", "npm run lint", "npm run typecheck"]),
    dict(n=4, name="pylearn-content-core", file="04_content_units_1_to_3.md",
         desc="Write PyLearn topic content JSON for Units I-III (20 topics: basics, OOP, modules, exceptions) with theory, 4 runnable examples, 10 practice, 10 interview Q&A and 3 coding problems each, synced with python-programs/. Also regenerates a single topic. Use for 'pylearn topic', 'write topic content', 'phase 4', or one named topic.",
         paths=[f"content/unit-{u}/{s}.json" for u, s in [
             (1, "features-setup-syntax"), (1, "variables-datatypes-operators"), (1, "conditional-statements"),
             (1, "looping"), (1, "control-statements"), (1, "strings"), (1, "lists"), (1, "tuples"),
             (1, "dictionaries"), (1, "functions"), (2, "classes-user-defined-types"), (2, "objects-instances"),
             (2, "single-inheritance"), (2, "multilevel-inheritance"), (2, "interfaces-polymorphism"),
             (3, "builtin-modules-importing"), (3, "random-module"), (3, "user-defined-modules"),
             (3, "packages"), (3, "exception-handling")]] + ["scripts/validate-content.ts"],
         greps=[],
         cmds=["npm run validate:content", "python python-programs/run_all.py"]),
    dict(n=5, name="pylearn-content-libraries", file="05_content_units_4_5_and_programs.md",
         desc="Write PyLearn content for Unit IV (Tkinter, with window previews) and Unit V (NumPy/Pandas/SciPy/StatsModels, Matplotlib/Seaborn/Plotly, sklearn/XGBoost/ELI5, TF/PyTorch/Keras, NLTK/spaCy/Gensim) respecting Pyodide limits, and finish python-programs/ (run_all, requirements, Download .py). Use for 'phase 5', 'unit 4/5 content', 'library topics'.",
         paths=[f"content/unit-{u}/{s}.json" for u, s in [
             (4, "tkinter-intro"), (4, "tkinter-widgets"), (5, "statistical-analysis"), (5, "data-visualization"),
             (5, "ml-modelling"), (5, "deep-learning"), (5, "nlp")]] +
               ["python-programs/run_all.py", "python-programs/requirements-unit5.txt", "python-programs/README.md",
                "lib/config.ts", "scripts/copy-programs.mjs", "content-src/unit_5/nlp.py"],
         greps=[("content/unit-5/deep-learning.json", "\"runnable\": false")],
         cmds=["npm run validate:content", "python python-programs/run_all.py", "npm run build", "npm run lint", "npm run typecheck"]),
    dict(n=6, name="pylearn-veda-tutor", file="06_veda_ai_tutor.md",
         desc="Build Veda, PyLearn's login-only AI tutor: streaming /api/veda (claude-sonnet-5-5 / claude-haiku-5-5), tutor system prompt, quick actions (explain, debug, hint, quiz, ELI10), floating Ask Veda button (Ctrl+K), demo mode without API key, rate limit. Use for 'Veda', 'AI assistant', 'AI tutor', 'phase 6'.",
         paths=['app/api/veda/route.ts', 'lib/veda/prompts.ts', 'lib/veda/demoReplies.ts', 'lib/veda/types.ts', 'lib/veda/client.ts', 'lib/veda/rateLimit.ts', 'components/veda/VedaChat.tsx', 'components/veda/VedaFab.tsx', 'components/veda/VedaMarkdown.tsx', 'app/(app)/veda/page.tsx', '.env.example', 'scripts/check-bundle-secrets.mjs'],
         greps=[('lib/veda/prompts.ts', 'You are Veda'), ('.env.example', 'ANTHROPIC_API_KEY'), ('app/api/veda/route.ts', 'x-veda-mode'), ('lib/veda/rateLimit.ts', 'Upstash')],
         cmds=['npm run build', 'npm run lint', 'npm run typecheck', 'npm run test:bundle'],
         nostatic="ANTHROPIC_API_KEY"),
    dict(n=7, name="pylearn-veda-interviewer", file="07_veda_ai_interviewer.md",
         desc="Build Veda's AI mock-interviewer mode for PyLearn: setup wizard, question pool from topic JSON, follow-ups, no-hint rule, 0-10 score JSON with server-side weighting, demo script, report card with radar chart and PDF, history trend on dashboard. Use for 'mock interview', 'AI interviewer', 'report card', 'phase 7'.",
         paths=['app/(app)/veda/interview/page.tsx', 'app/(app)/veda/interview/[id]/page.tsx', 'app/(app)/veda/interview/[id]/report/page.tsx', 'app/(app)/veda/interview/history/page.tsx', 'app/api/veda/interview/route.ts', 'lib/veda/interviewPool.ts', 'lib/veda/demoInterview.ts', 'lib/veda/interviewEngine.ts', 'lib/veda/interviewTypes.ts', 'lib/veda/reportPdf.ts', 'components/interview/InterviewRoom.tsx', 'components/interview/InterviewReportView.tsx', 'components/interview/InterviewTrend.tsx'],
         greps=[('lib/veda/prompts.ts', 'technical interviewer'), ('lib/veda/prompts.ts', "Let's move on"), ('lib/veda/interviewEngine.ts', 'Attempted to influence the score'), ('lib/veda/interviewEngine.ts', 'lockedHash'), ('lib/veda/rateLimit.ts', 'INTERVIEWS_PER_DAY')],
         cmds=['npm run build', 'npm run lint', 'npm run typecheck', 'npm run test:bundle']),
    dict(n=8, name="pylearn-deploy", file="08_extras_qa_deploy.md",
         desc="Finish and ship PyLearn: interview bank, playground, teacher demo view, accessibility/performance/security-header pass, Playwright e2e + CI, README, and deploy to pylearn.vercel.app (fallback pylearn-demo). Use for 'deploy PyLearn', 'phase 8', 'ship to Vercel', 'QA pass'.",
         paths=['app/(app)/interview/page.tsx', 'app/(app)/playground/page.tsx', 'app/(app)/teacher/page.tsx', 'lib/demoClass.ts', 'lib/veda/usage.ts', 'components/interview/InterviewBank.tsx', 'components/playground/PlaygroundView.tsx', 'components/teacher/TeacherView.tsx', 'app/error.tsx', 'app/(app)/error.tsx', 'components/layout/OfflineBanner.tsx', 'tests/e2e', 'playwright.config.ts', '.github/workflows/ci.yml', 'README.md', 'docs/screenshot.png', 'next.config.ts', '.env.example'],
         greps=[('next.config.ts', 'Content-Security-Policy'), ('next.config.ts', 'X-Frame-Options'), ('next.config.ts', '/api/veda/**'), ('.env.example', 'NEXT_PUBLIC_SITE_URL'), ('.env.example', 'AUTH_URL'), ('README.md', 'Not affiliated with the Python Software Foundation'), ('package.json', 'test:e2e')],
         cmds=['npm run lint', 'npm run typecheck', 'npm run validate:content', 'npm run build', 'npm run test:bundle', 'python python-programs/run_all.py'],
         nostatic="ANTHROPIC_API_KEY", live=True),
]

CHECKER = '''"""
PyLearn skill checker - Phase {n}: {name}
Verifies the acceptance items of prompts/{file} that a script can check.

Usage (from the PyLearn project root):
    python .claude/skills/{name}/check_phase{n}.py          # file + content checks (fast)
    python .claude/skills/{name}/check_phase{n}.py --run    # also runs build/lint/test commands
    python .claude/skills/{name}/check_phase{n}.py --url https://pylearn.vercel.app   # live smoke test
Exit code 0 = all checks passed.
"""
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]          # .claude/skills/<name>/ -> project root
PATHS = {paths!r}
GREPS = {greps!r}                                    # (file, text that must appear)
COMMANDS = {cmds!r}
NO_STATIC = {nostatic!r}                             # text that must NOT appear in .next/static
LIVE_PAGES = ["/", "/learn", "/login"]


def check_paths(results):
    for p in PATHS:
        results.append((f"exists  {{p}}", (ROOT / p).exists()))


def check_greps(results):
    for f, text in GREPS:
        fp = ROOT / f
        ok = fp.exists() and text in fp.read_text(encoding="utf-8", errors="ignore")
        results.append((f"contains {{f}} -> {{text!r}}", ok))


def check_no_secret_in_bundle(results):
    if not NO_STATIC:
        return
    static = ROOT / ".next" / "static"
    if not static.exists():
        results.append(("bundle   .next/static not built yet (run with --run)", False))
        return
    leaked = [p for p in static.rglob("*.js") if NO_STATIC in p.read_text(encoding="utf-8", errors="ignore")]
    results.append((f"bundle   '{{NO_STATIC}}' absent from client JS", not leaked))


def run_commands(results):
    for cmd in COMMANDS:
        print(f"  running: {{cmd}} ...", flush=True)
        proc = subprocess.run(cmd, cwd=ROOT, shell=True, capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
        ok = proc.returncode == 0
        if not ok:
            tail = "\\n".join((proc.stdout + proc.stderr).strip().splitlines()[-8:])
            print(f"    -> failed:\\n{{tail}}")
        results.append((f"command  {{cmd}}", ok))


def check_live(results, base):
    for page in LIVE_PAGES:
        try:
            with urllib.request.urlopen(base.rstrip("/") + page, timeout=20) as r:
                results.append((f"live     {{page}} -> {{r.status}}", r.status == 200))
        except Exception as e:  # noqa: BLE001
            results.append((f"live     {{page}} -> {{e}}", False))


def main():
    results = []
    check_paths(results)
    check_greps(results)
    if "--run" in sys.argv:
        run_commands(results)
    check_no_secret_in_bundle(results)
    if "--url" in sys.argv:
        check_live(results, sys.argv[sys.argv.index("--url") + 1])

    print(f"\\nPhase {n} - {name}")
    print("-" * 72)
    for label, ok in results:
        print(("PASS  " if ok else "FAIL  ") + label)
    failed = sum(not ok for _, ok in results)
    print("-" * 72)
    print(f"{{len(results) - failed}}/{{len(results)}} checks passed")
    if failed:
        print("Fix the FAIL items, then re-run. Manual browser checks are listed in SKILL.md.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
'''

for ph in PHASES:
    d = SKILLS / ph["name"]
    d.mkdir(parents=True, exist_ok=True)
    prompt = (PROMPTS / ph["file"]).read_text(encoding="utf-8")
    body = prompt.split("\n---\n", 1)[1].strip() if "\n---\n" in prompt else prompt
    n, name = ph["n"], ph["name"]
    skill = f"""---
name: {name}
description: "{ph['desc']}"
---

# {name}: PyLearn phase {n} of 8

This is the project skill version of [`prompts/{ph['file']}`](../../../prompts/{ph['file']}). The app plan is in [`PLAN.md`](../../../PLAN.md).

## How to use this skill
1. Work from the PyLearn project root (`C:\\Users\\lh\\Desktop\\PyLearn`). Check that the earlier phases (1–{n - 1 if n > 1 else 1}) are done before you start.
2. Follow the **Build spec** below exactly. Do only this phase.
3. When you finish, run the checker and fix every FAIL:
   ```bash
   python .claude/skills/{name}/check_phase{n}.py --run
   ```
4. Then do the manual browser checks in the spec's **Acceptance** list, which the script can't verify.
5. Stop, summarise the files you changed, and suggest committing (`git commit -m "phase {n}: {name}"`).

---

## Build spec

{body}
"""
    (d / "SKILL.md").write_text(skill, encoding="utf-8")
    (d / f"check_phase{n}.py").write_text(
        CHECKER.format(n=n, name=name, file=ph["file"], paths=ph["paths"], greps=ph["greps"],
                       cmds=ph["cmds"], nostatic=ph.get("nostatic", "")),
        encoding="utf-8")
    print("wrote", d)
