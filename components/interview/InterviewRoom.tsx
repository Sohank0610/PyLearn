"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { AlertTriangle, CheckCircle2, FlaskConical, LogOut, MessageCircle, Mic, RefreshCw, Send, WifiOff, XCircle } from "lucide-react";
import { cn } from "@/lib/utils";
import { createProgressActions } from "@/lib/progress";
import { readInterviews, saveInterview } from "@/lib/settings";
import { runTests } from "@/lib/pyodide/runner";
import { draftKey, interviewApi } from "@/lib/veda/interviewClient";
import {
  CODING_SECONDS,
  MAX_ANSWER_CHARS,
  THEORY_SECONDS,
  scoreTone,
  type AnswerResponse,
  type ChatLine,
  type InterviewReport,
  type InterviewState,
  type PublicQuestion,
} from "@/lib/veda/interviewTypes";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import {
  Dialog,
  DialogClose,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";
import { CodeEditor } from "@/components/code/CodeEditor";
import { displayArgs } from "@/components/topic/CodingTab";
import { VedaMarkdown } from "@/components/veda/VedaMarkdown";
import { VedaAvatar } from "@/components/veda/VedaChat";
import type { ClientUser } from "@/components/auth/UserProvider";

type Draft = { index: number; text: string; code?: string };
type VisibleRun = { pass: boolean; input: string; expected: string; got?: string; error?: string }[];

function readDraft(key: string): Draft | null {
  try {
    const raw = window.localStorage.getItem(key);
    return raw ? (JSON.parse(raw) as Draft) : null;
  } catch {
    return null;
  }
}
function writeDraft(key: string, d: Draft | null) {
  try {
    if (d) window.localStorage.setItem(key, JSON.stringify(d));
    else window.localStorage.removeItem(key);
  } catch {
    /* storage blocked: the answer stays in memory */
  }
}

const LEVEL_NAME = { basic: "Basic", intermediate: "Intermediate", advanced: "Advanced" } as const;

function TimerRing({ left, total }: { left: number; total: number }) {
  const r = 18;
  const c = 2 * Math.PI * r;
  const frac = Math.max(0, Math.min(1, left / total));
  const mm = Math.floor(left / 60);
  const ss = String(left % 60).padStart(2, "0");
  return (
    <div className="relative size-14 shrink-0" role="timer" aria-label={`${mm} minutes ${ss} seconds left`}>
      <svg viewBox="0 0 44 44" className="size-14 -rotate-90" aria-hidden="true">
        <circle cx="22" cy="22" r={r} fill="none" stroke="var(--surface)" strokeWidth="5" />
        <circle
          cx="22"
          cy="22"
          r={r}
          fill="none"
          stroke={left <= 20 ? "var(--destructive)" : "var(--veda)"}
          strokeWidth="5"
          strokeDasharray={c}
          strokeDashoffset={c * (1 - frac)}
          strokeLinecap="round"
        />
      </svg>
      <span className="absolute inset-0 flex items-center justify-center font-mono text-xs font-bold">
        {mm}:{ss}
      </span>
    </div>
  );
}

export function InterviewRoom({ user, id }: { user: ClientUser; id: string }) {
  const router = useRouter();
  const [st, setSt] = useState<InterviewState | null>(null);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [blocked, setBlocked] = useState(false);
  const [notice, setNotice] = useState<string | null>(null);
  const [text, setText] = useState("");
  const [code, setCode] = useState("");
  const [busy, setBusy] = useState<false | "testing" | "sending" | "finishing">(false);
  const [net, setNet] = useState<{ retry: () => void } | null>(null);
  const [visible, setVisible] = useState<VisibleRun | null>(null);
  const [left, setLeft] = useState<number | null>(null);
  const [leaveOpen, setLeaveOpen] = useState(false);
  const [pauseOpen, setPauseOpen] = useState(false);
  const logRef = useRef<HTMLDivElement | null>(null);
  const firedTimeout = useRef(false);
  /** latest submit(), for retry closures created inside submit itself */
  const submitRef = useRef<(timedOut: boolean) => void>(() => {});
  const dKey = draftKey(user.email, id);

  // ---------- one tab per interview ----------
  useEffect(() => {
    if (typeof BroadcastChannel === "undefined") return;
    const ch = new BroadcastChannel(`pylearn-interview-${id}`);
    const me = Math.random().toString(36).slice(2);
    let mine = true;
    ch.onmessage = (e: MessageEvent<{ type: string; from: string }>) => {
      if (e.data.from === me) return;
      if (e.data.type === "hello" && mine) ch.postMessage({ type: "taken", from: me });
      if (e.data.type === "taken") {
        mine = false;
        setBlocked(true);
      }
    };
    ch.postMessage({ type: "hello", from: me });
    return () => ch.close();
  }, [id]);

  const applyQuestion = useCallback(
    (q: PublicQuestion | null, secondsLeft: number | null) => {
      const d = readDraft(dKey);
      const same = d && q && d.index === q.index;
      setText(same ? d.text : "");
      setCode(q?.coding ? (same && d.code ? d.code : q.coding.starter) : "");
      setVisible(null);
      setLeft(secondsLeft);
      firedTimeout.current = false;
    },
    [dKey]
  );

  // ---------- load / resume ----------
  const load = useCallback(async () => {
    const res = await interviewApi<InterviewState>({ action: "state", id });
    if (!res.ok) {
      if (res.network) {
        setNet({ retry: () => void load() });
        return;
      }
      setLoadError(res.status === 404 ? "expired" : "error");
      return;
    }
    setNet(null);
    setNotice(res.notice);
    setSt(res.data);
    applyQuestion(res.data.question, res.data.secondsLeft);
  }, [applyQuestion, id]);

  useEffect(() => {
    void load();
  }, [load]);

  useEffect(() => {
    const el = logRef.current;
    if (el) el.scrollTop = el.scrollHeight;
  }, [st?.chat.length]);

  const q = st?.question ?? null;
  const codingMain = !!q?.coding && !!st?.awaitingTests;

  // keep the typed answer if the network drops or the tab reloads
  useEffect(() => {
    if (q) writeDraft(dKey, { index: q.index, text, code: q.coding ? code : undefined });
  }, [code, dKey, q, text]);

  // ---------- finish ----------
  const finish = useCallback(async () => {
    setBusy("finishing");
    const res = await interviewApi<InterviewReport>({ action: "finish", id });
    if (!res.ok) {
      setBusy(false);
      setNet({ retry: () => void finish() });
      return;
    }
    const before = readInterviews(user.email).find((r) => r.id === id);
    saveInterview(user.email, res.data);
    if (before?.status !== "completed") createProgressActions(user.email).recordInterviewFinished();
    writeDraft(dKey, null);
    router.replace(`/veda/interview/${id}/report`);
  }, [dKey, id, router, user.email]);

  // ---------- submit an answer ----------
  const submit = useCallback(
    async (timedOut = false) => {
      if (!st || !q || busy) return;
      const answerText = text.trim().slice(0, MAX_ANSWER_CHARS);
      if (!timedOut && !answerText && !codingMain) return;
      setNet(null);
      let body: Record<string, unknown> = { action: "answer", id, index: q.index, text: answerText, timedOut };

      if (codingMain && q.coding) {
        setBusy("testing");
        const lock = await interviewApi<{ tests: { input: string; output: string }[]; visibleCount: number }>({ action: "tests", id, index: q.index, code });
        if (!lock.ok) {
          setBusy(false);
          if (lock.network) setNet({ retry: () => submitRef.current(timedOut) });
          else if (lock.error === "code_locked") setLoadError("locked");
          return;
        }
        const run = await runTests(code, q.coding.functionName, lock.data.tests);
        const results = run.tests ?? [];
        const passed = run.error ? 0 : results.filter((r) => r.pass).length;
        const failedVisible = lock.data.tests
          .slice(0, lock.data.visibleCount)
          .map((t, i) => (results[i]?.pass ? null : `${q.coding!.functionName}(${displayArgs(t.input)})`))
          .filter((x): x is string => !!x);
        body = { ...body, code, tests: { passed, total: lock.data.tests.length, failedVisible } };
      }

      setBusy("sending");
      const res = await interviewApi<AnswerResponse>(body);
      setBusy(false);
      if (!res.ok) {
        if (res.network) {
          setNet({ retry: () => submitRef.current(timedOut) });
        } else if (res.error === "wrong_question" || res.error === "not_active") void load();
        else if (res.error === "not_found") setLoadError("expired");
        return;
      }
      if (res.notice) setNotice(res.notice);
      const r = res.data;
      if (r.kind === "followup") {
        setSt((prev) => (prev ? { ...prev, chat: r.chat, awaitingTests: false } : prev));
        setText("");
        return;
      }
      setSt((prev) =>
        prev ? { ...prev, chat: r.chat, current: r.done ? prev.n : r.index + 1, question: r.next, awaitingTests: r.next?.kind === "coding" } : prev
      );
      if (r.done) {
        writeDraft(dKey, null);
        void finish();
      } else applyQuestion(r.next, r.secondsLeft);
    },
    [applyQuestion, busy, code, codingMain, dKey, finish, id, load, q, st, text]
  );

  useEffect(() => {
    submitRef.current = (t) => void submit(t);
  }, [submit]);

  // auto-retry once after a network drop
  useEffect(() => {
    if (!net) return;
    const t = setTimeout(() => net.retry(), 4000);
    return () => clearTimeout(t);
  }, [net]);

  // ---------- timer ----------
  useEffect(() => {
    if (left === null || !q) return;
    if (left <= 0) {
      if (!firedTimeout.current && !busy) {
        firedTimeout.current = true;
        void submit(true);
      }
      return;
    }
    const t = setTimeout(() => setLeft((x) => (x === null ? x : x - 1)), 1000);
    return () => clearTimeout(t);
  }, [busy, left, q, submit]);

  const runVisible = async () => {
    if (!q?.coding) return;
    setBusy("testing");
    const r = await runTests(code, q.coding.functionName, q.coding.visibleTests);
    setBusy(false);
    setVisible(
      q.coding.visibleTests.map((t, i) => ({
        pass: !r.error && !!r.tests?.[i]?.pass,
        input: t.input,
        expected: t.output,
        got: r.tests?.[i]?.got,
        error: r.error ? `${r.error.type}: ${r.error.message}` : r.tests?.[i]?.error,
      }))
    );
  };

  const leave = async () => {
    setLeaveOpen(false);
    const res = await interviewApi<InterviewReport>({ action: "abandon", id });
    if (res.ok) saveInterview(user.email, res.data);
    writeDraft(dKey, null);
    router.push("/veda/interview/history");
  };

  // ---------- states ----------
  if (blocked) {
    return (
      <Notice title="This interview is open in another tab." body="Continue it there, or close the other tab and reload this one.">
        <Button type="button" onClick={() => window.location.reload()}>
          <RefreshCw aria-hidden="true" /> Reload
        </Button>
      </Notice>
    );
  }
  if (loadError) {
    return (
      <Notice
        title={loadError === "expired" ? "This interview can't be resumed." : loadError === "locked" ? "Your code was already submitted." : "Something went wrong."}
        body={
          loadError === "expired"
            ? "The demo server keeps interviews in memory, so they end when it restarts or after 24 hours. Start a new one."
            : loadError === "locked"
              ? "The solution was locked when you submitted it. Reload to continue."
              : "Reload the page to try again."
        }
      >
        <Button asChild variant="veda">
          <Link href="/veda/interview">New interview</Link>
        </Button>
        <Button asChild variant="secondary">
          <Link href="/veda/interview/history">History</Link>
        </Button>
      </Notice>
    );
  }
  if (!st) {
    return (
      <div className="mx-auto w-full max-w-6xl space-y-4" aria-busy="true" aria-label="Loading interview">
        {net ? <NetBanner onRetry={net.retry} /> : null}
        <Skeleton className="h-10 w-64" />
        <div className="grid gap-4 lg:grid-cols-2">
          <Skeleton className="h-[60vh] rounded-2xl" />
          <Skeleton className="h-[60vh] rounded-2xl" />
        </div>
      </div>
    );
  }
  if (st.status !== "active" || !q) {
    return (
      <Notice title={st.status === "abandoned" ? "You left this interview." : "This interview is finished."} body="Open the report to see your scores and feedback.">
        {st.status === "completed" || st.current >= st.n ? (
          <Button type="button" variant="veda" onClick={() => void finish()} disabled={!!busy}>
            View report
          </Button>
        ) : null}
        <Button asChild variant="secondary">
          <Link href="/veda/interview/history">History</Link>
        </Button>
      </Notice>
    );
  }

  const total = q.kind === "coding" ? CODING_SECONDS : THEORY_SECONDS;
  const submitLabel = codingMain ? (busy === "testing" ? "Running all tests…" : "Submit solution") : busy === "sending" ? "Sending…" : "Submit answer";

  return (
    <div className="mx-auto flex w-full max-w-7xl flex-col gap-4">
      {/* header */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="flex items-center gap-2 text-2xl sm:text-3xl">
          <Mic className="size-6 text-veda" aria-hidden="true" /> Mock interview
        </h1>
        <div className="flex flex-wrap items-center gap-2">
          <nav aria-label="Veda mode" className="ink-2 inline-flex rounded-full bg-card p-1">
            <button type="button" onClick={() => setPauseOpen(true)} className="inline-flex items-center gap-1.5 rounded-full px-4 py-1.5 text-sm font-bold hover:bg-surface">
              <MessageCircle className="size-4" aria-hidden="true" /> Tutor
            </button>
            <span aria-current="page" className="inline-flex items-center gap-1.5 rounded-full bg-veda px-4 py-1.5 text-sm font-bold text-veda-foreground">
              <Mic className="size-4" aria-hidden="true" /> Interviewer
            </span>
          </nav>
          <Button type="button" variant="secondary" size="sm" onClick={() => setLeaveOpen(true)}>
            <LogOut aria-hidden="true" /> Leave interview
          </Button>
        </div>
      </div>

      {notice ? (
        <p className="ink-2 rounded-xl bg-warning-soft px-3 py-2 text-sm font-medium" role="note">
          <AlertTriangle className="mr-1 inline size-4 align-[-3px]" aria-hidden="true" /> {notice}
        </p>
      ) : null}
      {net ? <NetBanner onRetry={net.retry} /> : null}

      <div className="grid gap-4 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.1fr)]">
        {/* question panel (first on mobile) */}
        <section aria-label="Current question" className="ink order-first flex min-w-0 flex-col gap-3 rounded-2xl bg-card p-4 shadow-hard lg:order-last">
          <div className="flex flex-wrap items-center gap-2">
            <span className="ink-2 rounded-full bg-highlight px-3 py-1 text-sm font-bold text-on-accent">
              {q.index + 1} / {st.n}
            </span>
            <span className="ink-2 rounded-full bg-surface px-3 py-1 text-xs font-bold">{q.topicTitle}</span>
            <span className="ink-2 rounded-full bg-surface px-3 py-1 text-xs font-bold">{LEVEL_NAME[q.level]}</span>
            {q.kind === "coding" ? <span className="ink-2 rounded-full bg-veda px-3 py-1 text-xs font-bold text-veda-foreground">Coding</span> : null}
            <span className="ml-auto">{left !== null ? <TimerRing left={left} total={total} /> : null}</span>
          </div>
          {q.coding ? (
            <>
              <div className="max-h-56 overflow-y-auto">
                <VedaMarkdown text={`**${q.coding.title}**\n\n${q.coding.statement}`} />
              </div>
              <div className="ink-2 overflow-hidden rounded-xl">
                <CodeEditor
                  value={code}
                  onChange={setCode}
                  onRun={codingMain ? runVisible : undefined}
                  readOnly={!codingMain}
                  ariaLabel={`${q.coding.title} solution editor`}
                  minHeight={220}
                />
              </div>
              {codingMain ? (
                <div className="flex flex-wrap items-center gap-2">
                  <Button type="button" size="sm" variant="secondary" onClick={runVisible} disabled={!!busy}>
                    <FlaskConical aria-hidden="true" /> Run visible tests
                  </Button>
                  <span className="text-xs text-muted-foreground">
                    {q.coding.visibleTests.length} visible + {q.coding.hiddenCount} hidden tests run when you submit.
                  </span>
                </div>
              ) : (
                <p className="text-sm font-bold">Solution submitted. Answer Veda&apos;s follow-up in the chat.</p>
              )}
              {visible ? (
                <ul className="space-y-1 text-sm" aria-live="polite">
                  {visible.map((v, i) => (
                    <li key={i} className={cn("ink-2 flex flex-wrap items-center gap-2 rounded-lg px-2 py-1 font-mono text-xs", v.pass ? "bg-success-soft" : "bg-danger-soft")}>
                      {v.pass ? <CheckCircle2 className="size-4 text-success-text" aria-label="passed" /> : <XCircle className="size-4 text-danger-text" aria-label="failed" />}
                      {q.coding!.functionName}({displayArgs(v.input)}) → expected {v.expected}
                      {!v.pass ? <span>, got {v.error ?? v.got ?? "nothing"}</span> : null}
                    </li>
                  ))}
                </ul>
              ) : null}
            </>
          ) : (
            <VedaMarkdown text={q.text} />
          )}
        </section>

        {/* chat */}
        <section aria-label="Interview conversation" className="ink flex h-[70vh] min-h-[420px] min-w-0 flex-col overflow-hidden rounded-2xl bg-card shadow-hard">
          <div ref={logRef} role="log" aria-live="polite" className="min-h-0 flex-1 space-y-3 overflow-y-auto p-3 sm:p-4">
            {st.chat.map((line, i) => (
              <ChatBubble key={i} line={line} />
            ))}
            {busy === "sending" || busy === "testing" ? (
              <p className="flex items-center gap-2 text-sm text-muted-foreground">
                <VedaAvatar /> {busy === "testing" ? "Running all tests…" : "Veda is thinking…"}
              </p>
            ) : null}
            {busy === "finishing" ? <p className="text-sm font-bold">Preparing your report card…</p> : null}
          </div>
          <form
            className="space-y-2 border-t-3 border-outline p-3"
            onSubmit={(e) => {
              e.preventDefault();
              void submit(false);
            }}
          >
            <label htmlFor="iv-answer" className="text-sm font-bold">
              {codingMain ? "Explain your approach (optional)" : "Your answer"}
            </label>
            <textarea
              id="iv-answer"
              value={text}
              onChange={(e) => setText(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
                  e.preventDefault();
                  void submit(false);
                }
              }}
              rows={3}
              maxLength={MAX_ANSWER_CHARS}
              disabled={!!busy}
              placeholder={codingMain ? "Optional: how does your solution work?" : "Type your answer. Think aloud if you like."}
              className="ink-2 w-full resize-y rounded-lg bg-background px-3 py-2 text-sm"
            />
            <div className="flex items-center justify-between gap-2">
              <span className="text-xs text-muted-foreground">
                {text.length}/{MAX_ANSWER_CHARS} · Ctrl+Enter to submit · No hints in interview mode
              </span>
              <Button type="submit" variant="veda" size="sm" disabled={!!busy || (!codingMain && !text.trim())}>
                <Send aria-hidden="true" /> {submitLabel}
              </Button>
            </div>
          </form>
        </section>
      </div>

      <Dialog open={leaveOpen} onOpenChange={setLeaveOpen}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>Leave this interview?</DialogTitle>
            <DialogDescription>It will be saved as abandoned, with the questions you&apos;ve answered so far.</DialogDescription>
          </DialogHeader>
          <DialogFooter>
            <DialogClose asChild>
              <Button type="button" variant="secondary">
                Keep going
              </Button>
            </DialogClose>
            <Button type="button" variant="destructive" onClick={() => void leave()}>
              Leave interview
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>

      <Dialog open={pauseOpen} onOpenChange={setPauseOpen}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>Pause the interview?</DialogTitle>
            <DialogDescription>You can resume it from your interview history. Your typed answer is kept.</DialogDescription>
          </DialogHeader>
          <DialogFooter>
            <DialogClose asChild>
              <Button type="button" variant="secondary">
                Stay here
              </Button>
            </DialogClose>
            <Button type="button" variant="veda" onClick={() => router.push("/veda")}>
              Pause and go to Tutor
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>
    </div>
  );
}

function ChatBubble({ line }: { line: ChatLine }) {
  if (line.role === "veda" && line.score !== undefined) {
    return (
      <p className="flex justify-center">
        <span className={cn("ink-2 rounded-full px-3 py-1 text-sm font-bold", scoreTone(line.score))}>
          Question {line.index + 1}: {line.score === null ? "not scored" : `${line.score.toFixed(1)} / 10`}
        </span>
      </p>
    );
  }
  if (line.role === "student") {
    return (
      <div className="flex justify-end">
        <div className="ink-2 max-w-[85%] rounded-2xl rounded-br-sm bg-primary px-3 py-2 text-primary-foreground">
          <VedaMarkdown text={line.text} />
        </div>
      </div>
    );
  }
  return (
    <div className="flex items-start gap-2">
      <VedaAvatar />
      <div className="min-w-0 max-w-[90%] rounded-2xl rounded-tl-sm border-l-4 border-veda bg-surface px-3 py-2">
        <VedaMarkdown text={line.text} />
      </div>
    </div>
  );
}

function NetBanner({ onRetry }: { onRetry: () => void }) {
  return (
    <div className="ink-2 flex flex-wrap items-center gap-3 rounded-xl bg-warning-soft px-3 py-2" role="alert">
      <WifiOff className="size-5" aria-hidden="true" />
      <p className="text-sm font-bold">Reconnecting… Your answer is saved on this device.</p>
      <Button type="button" size="xs" variant="secondary" onClick={onRetry}>
        <RefreshCw aria-hidden="true" /> Retry now
      </Button>
    </div>
  );
}

function Notice({ title, body, children }: { title: string; body: string; children?: React.ReactNode }) {
  return (
    <div className="ink mx-auto max-w-xl space-y-3 rounded-2xl bg-card p-6 text-center shadow-hard" role="status">
      <h1 className="text-2xl">{title}</h1>
      <p className="text-muted-foreground">{body}</p>
      <div className="flex flex-wrap justify-center gap-2">{children}</div>
    </div>
  );
}
