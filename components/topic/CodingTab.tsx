"use client";

import { useEffect, useRef, useState, type ReactNode } from "react";
import { ArrowLeft, CheckCircle2, Eye, FlaskConical, Lightbulb, PartyPopper, RotateCcw, XCircle } from "lucide-react";
import type { CodingProblem } from "@/lib/content/schema";
import { runTests, useRunnerState, type RunResult } from "@/lib/pyodide/runner";
import { topicKey } from "@/lib/progress";
import { useStore, writeStore } from "@/lib/localStore";
import { burstConfetti } from "@/lib/confetti";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";
import {
  Dialog,
  DialogClose,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog";
import { CodeEditor } from "@/components/code/CodeEditor";
import { AskVedaButton, RunOutput, StatusPill, askVedaAboutRun } from "@/components/code/CodeRunner";
import { askVeda } from "@/lib/veda/client";
import { MAX_CODE_CHARS } from "@/lib/veda/types";
import { extraKey, useTopic } from "./TopicContext";
import { InlineText } from "./InlineText";

const DIFF_STYLE: Record<CodingProblem["difficulty"], string> = {
  easy: "bg-success text-on-accent",
  medium: "bg-highlight text-on-accent",
  hard: "bg-destructive text-on-accent",
};

const emptyIds = (): string[] => [];
const isStringArray = (v: unknown): v is string[] => Array.isArray(v) && v.every((s) => typeof s === "string");

/** "([3, 1], 2)" -> "[3, 1], 2" so a test reads as fn([3, 1], 2); a bare literal ("10") is shown as is. */
export function displayArgs(src: string): string {
  const s = src.trim();
  if (!s.startsWith("(") || !s.endsWith(")")) return s;
  let depth = 0;
  let quote = "";
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (quote) {
      if (c === "\\") i++;
      else if (c === quote) quote = "";
      continue;
    }
    if (c === "'" || c === '"') quote = c;
    else if (c === "(" || c === "[" || c === "{") depth++;
    else if (c === ")" || c === "]" || c === "}") {
      depth--;
      if (depth === 0 && i < s.length - 1) return s; // outer parens close early: not one wrapping tuple
    }
  }
  return s.slice(1, -1).trim().replace(/,$/, "");
}

function readSaved(key: string, fallback: string) {
  try {
    return window.localStorage.getItem(key) ?? fallback;
  } catch {
    return fallback;
  }
}

function ProblemView({
  problem,
  statement,
  onBack,
  solved,
}: {
  problem: CodingProblem;
  statement: ReactNode;
  onBack: () => void;
  solved: boolean;
}) {
  const { unit, slug, email, actions, fontSize } = useTopic();
  const codeKey = extraKey(email, `code:${problem.id}`);
  const viewedKey = extraKey(email, `solutionViewed:${unit}/${slug}`);
  const viewed = useStore(viewedKey, emptyIds, isStringArray);
  const [code, setCode] = useState(() => readSaved(codeKey, problem.starter));
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState<RunResult | null>(null);
  const [hintsShown, setHintsShown] = useState(0);
  const [showSolution, setShowSolution] = useState(false);
  const runner = useRunnerState();
  const saveTimer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  const resultsRef = useRef<HTMLDivElement>(null);

  useEffect(() => () => clearTimeout(saveTimer.current), []);

  const onChange = (v: string) => {
    setCode(v);
    clearTimeout(saveTimer.current);
    saveTimer.current = setTimeout(() => {
      try {
        window.localStorage.setItem(codeKey, v);
      } catch {
        /* storage full or blocked */
      }
    }, 400);
  };

  const run = async () => {
    if (busy) return;
    setBusy(true);
    const r = await runTests(
      code,
      problem.functionName,
      problem.tests.map((t) => ({ input: t.input, output: t.output }))
    );
    setResult(r);
    setBusy(false);
    const allPass = !r.error && !!r.tests?.length && r.tests.every((t) => t.pass);
    if (allPass) {
      actions.recordCodingSolved(unit, slug, problem.id);
      const box = resultsRef.current?.getBoundingClientRect();
      burstConfetti(box ? { x: box.left + box.width / 2, y: box.top + 40 } : undefined);
    }
  };

  const revealSolution = () => {
    setShowSolution(true);
    const cur = viewed ?? [];
    if (!cur.includes(problem.id)) writeStore(viewedKey, [...cur, problem.id]);
  };

  const tests = result?.tests;
  const passed = tests?.filter((t) => t.pass).length ?? 0;
  const allPass = !!tests && !result?.error && passed === problem.tests.length;
  const hiddenNo = problem.tests.map((_, i) => problem.tests.slice(0, i + 1).filter((x) => x.hidden).length);

  return (
    <div className="space-y-4">
      <Button type="button" variant="ghost" size="xs" onClick={onBack}>
        <ArrowLeft aria-hidden="true" /> All problems
      </Button>
      <div className="grid gap-6 lg:grid-cols-2">
        {/* statement */}
        <section aria-labelledby={`${problem.id}-title`} className="min-w-0 space-y-4">
          <div className="flex flex-wrap items-center gap-2">
            <span className={cn("ink-2 rounded-full px-2.5 text-xs font-bold capitalize", DIFF_STYLE[problem.difficulty])}>
              {problem.difficulty}
            </span>
            {solved ? (
              <span className="ink-2 inline-flex items-center gap-1 rounded-full bg-success-soft px-2.5 text-xs font-bold text-success-text">
                <CheckCircle2 className="size-3.5" aria-hidden="true" /> Solved
              </span>
            ) : null}
          </div>
          <h3 id={`${problem.id}-title`} className="text-3xl">
            {problem.title}
          </h3>
          <div className="ink rounded-xl bg-card p-4">{statement}</div>

          <div className="space-y-2">
            {problem.hints.slice(0, hintsShown).map((h, i) => (
              <div key={i} className="ink-2 flex gap-2 rounded-lg bg-warning-soft p-3" aria-live="polite">
                <Lightbulb className="mt-0.5 size-4 shrink-0" aria-hidden="true" />
                <p>
                  <b>Hint {i + 1}:</b> <InlineText text={h} />
                </p>
              </div>
            ))}
            <div className="flex flex-wrap gap-2">
              {hintsShown < problem.hints.length ? (
                <Button type="button" size="xs" variant="highlight" onClick={() => setHintsShown((n) => n + 1)}>
                  <Lightbulb aria-hidden="true" /> {hintsShown ? "Next hint" : "Show a hint"} ({hintsShown}/{problem.hints.length})
                </Button>
              ) : null}
              <AskVedaButton
                label="Stuck? Ask Veda for a hint"
                onClick={() =>
                  askVeda({
                    action: "hint",
                    text: `Give me a hint for "${problem.title}"`,
                    problemId: problem.id,
                    code: code.slice(0, MAX_CODE_CHARS),
                  })
                }
              />
              {showSolution ? null : (
                <Dialog>
                  <DialogTrigger asChild>
                    <Button type="button" size="xs" variant="secondary">
                      <Eye aria-hidden="true" /> Reveal solution
                    </Button>
                  </DialogTrigger>
                  <DialogContent>
                    <DialogHeader>
                      <DialogTitle>Reveal the solution?</DialogTitle>
                      <DialogDescription>Revealing marks this as viewed, not solved.</DialogDescription>
                    </DialogHeader>
                    <DialogFooter>
                      <DialogClose asChild>
                        <Button type="button" variant="secondary">
                          Keep trying
                        </Button>
                      </DialogClose>
                      <DialogClose asChild>
                        <Button type="button" onClick={revealSolution}>
                          Show solution
                        </Button>
                      </DialogClose>
                    </DialogFooter>
                  </DialogContent>
                </Dialog>
              )}
            </div>
          </div>
          {showSolution ? (
            <div className="space-y-2">
              <p className="text-sm font-bold">Reference solution (viewed, not solved)</p>
              <div className="ink overflow-hidden rounded-xl">
                <CodeEditor value={problem.solution} readOnly ariaLabel={`${problem.title} solution (read only)`} fontSize={fontSize} />
              </div>
            </div>
          ) : null}
        </section>

        {/* editor + tests */}
        <section aria-label="Your solution" className="min-w-0 space-y-3">
          <div className="ink overflow-hidden rounded-xl bg-card shadow-hard">
            <div className="flex flex-wrap items-center gap-2 border-b-3 border-outline bg-surface p-2" role="toolbar" aria-label="Solution toolbar">
              <Button type="button" size="xs" onClick={run} disabled={busy} title="Run tests (Ctrl/Cmd+Enter)">
                <FlaskConical aria-hidden="true" /> {busy ? "Testing" : "Run tests"}
              </Button>
              <Button
                type="button"
                size="xs"
                variant="secondary"
                onClick={() => {
                  onChange(problem.starter);
                  setResult(null);
                }}
              >
                <RotateCcw aria-hidden="true" /> Reset
              </Button>
              <span className="ml-auto flex items-center gap-2">
                <StatusPill status={busy ? runner.status : result ? (result.error ? "error" : "done") : "idle"} packages={runner.packages} />
                <AskVedaButton onClick={() => askVedaAboutRun(code, result)} />
              </span>
            </div>
            <CodeEditor
              value={code}
              onChange={onChange}
              onRun={run}
              errorLine={result?.error?.line}
              ariaLabel={`${problem.title} solution editor`}
              fontSize={fontSize}
              minHeight={240}
            />
            {result && (result.error || result.stdout || result.stderr) ? <RunOutput result={result} onAskVedaWhy={() => askVedaAboutRun(code, result)} /> : null}
          </div>

          <div ref={resultsRef} aria-live="polite" className="space-y-2">
            {allPass ? (
              <div className="ink flex items-center gap-3 rounded-xl bg-success p-4 text-on-accent shadow-hard">
                <PartyPopper className="size-6" aria-hidden="true" />
                <p className="text-lg font-bold">Solved! All {problem.tests.length} tests passed.</p>
              </div>
            ) : tests ? (
              <p className="font-bold">
                {passed}/{problem.tests.length} tests passed
              </p>
            ) : (
              <p className="text-sm text-muted-foreground">
                Run tests calls <code className="font-mono">{problem.functionName}()</code> with {problem.tests.length} inputs. Hidden tests show
                only pass or fail.
              </p>
            )}
            {tests ? (
              <ul className="space-y-2">
                {problem.tests.map((t, i) => {
                  const r = tests[i];
                  if (!r) return null;
                  return (
                    <li
                      key={i}
                      className={cn("ink-2 rounded-lg p-3 text-sm", r.pass ? "bg-success-soft text-success-text" : "bg-danger-soft text-danger-text")}
                    >
                      <p className="flex items-center gap-1.5 font-bold">
                        {r.pass ? <CheckCircle2 className="size-4" aria-hidden="true" /> : <XCircle className="size-4" aria-hidden="true" />}
                        {t.hidden ? `Hidden test ${hiddenNo[i]}: ${r.pass ? "passed" : "failed"}` : `Test ${i + 1}: ${r.pass ? "passed" : "failed"}`}
                      </p>
                      {!t.hidden ? (
                        <dl className="mt-1 grid grid-cols-[auto_1fr] gap-x-3 font-mono text-xs text-foreground">
                          <dt className="font-sans font-bold">Input</dt>
                          <dd className="break-all">
                            {problem.functionName}({displayArgs(t.input)})
                          </dd>
                          <dt className="font-sans font-bold">Expected</dt>
                          <dd className="break-all">{t.output}</dd>
                          <dt className="font-sans font-bold">Got</dt>
                          <dd className="break-all">{r.error ?? r.got}</dd>
                        </dl>
                      ) : null}
                    </li>
                  );
                })}
              </ul>
            ) : null}
          </div>
        </section>
      </div>
    </div>
  );
}

export function CodingTab({ problems, statements }: { problems: CodingProblem[]; statements: ReactNode[] }) {
  const { unit, slug, progress, email } = useTopic();
  const [open, setOpen] = useState<number | null>(null);
  const solvedIds = progress?.topics[topicKey(unit, slug)]?.codingSolved ?? [];
  const viewed = useStore(extraKey(email, `solutionViewed:${unit}/${slug}`), emptyIds, isStringArray);

  if (open !== null && problems[open]) {
    return (
      <ProblemView
        key={problems[open].id}
        problem={problems[open]}
        statement={statements[open]}
        solved={solvedIds.includes(problems[open].id)}
        onBack={() => setOpen(null)}
      />
    );
  }

  return (
    <ul className="grid gap-4 md:grid-cols-3">
      {problems.map((p, i) => {
        const solved = solvedIds.includes(p.id);
        return (
          <li key={p.id}>
            <button
              type="button"
              onClick={() => setOpen(i)}
              className="press ink flex h-full w-full flex-col gap-3 rounded-2xl bg-card p-5 text-left shadow-hard"
            >
              <span className="flex items-center justify-between gap-2">
                <span className={cn("ink-2 rounded-full px-2.5 text-xs font-bold capitalize", DIFF_STYLE[p.difficulty])}>{p.difficulty}</span>
                {solved ? (
                  <CheckCircle2 className="size-6 text-success-text" aria-label="Solved" />
                ) : viewed?.includes(p.id) ? (
                  <span className="text-xs font-bold text-muted-foreground">Solution viewed</span>
                ) : null}
              </span>
              <span className="font-display text-xl font-extrabold">{p.title}</span>
              <span className="text-sm text-muted-foreground">
                {p.tests.length} tests · {p.hints.length} hints
              </span>
              <span className="mt-auto text-sm font-bold underline underline-offset-4">{solved ? "Solve again" : "Open problem"}</span>
            </button>
          </li>
        );
      })}
    </ul>
  );
}
