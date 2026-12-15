"use client";

import { useCallback, useEffect, useRef, useState, type KeyboardEvent } from "react";
import Link from "next/link";
import { AlertTriangle, CheckCircle2, Clock, LogIn, Plus, Send, Square, XCircle } from "lucide-react";
import { cn } from "@/lib/utils";
import { useStore, writeStore } from "@/lib/localStore";
import { useSettings } from "@/lib/settings";
import { MAX_STORED, chatKey, chatScope, isChat, type VedaAsk } from "@/lib/veda/client";
import { ACTION_LABEL, MAX_INPUT_CHARS, parseQuiz, type ChatMessage, type VedaAction, type VedaQuiz } from "@/lib/veda/types";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import { VedaMarkdown } from "./VedaMarkdown";

export type ChatTopic = { unit: number; slug: string; title: string };

export type Starter = { label: string; ask: VedaAsk };

export type VedaChatProps = {
  email: string;
  name: string;
  topic: ChatTopic | null;
  /** a request from elsewhere on the page (code runner, practice, coding); sent once */
  pending?: VedaAsk | null;
  onPendingDone?: () => void;
  variant?: "page" | "sheet";
  starters?: Starter[];
};

type Notice = { kind: "rate"; retryAfterSec: number; limit: number } | { kind: "login" } | null;

const emptyChat = (): ChatMessage[] => [];
/** "Prof. Meera Iyer" -> "Meera": skip titles so the greeting uses the first name. */
const firstName = (full: string) => full.split(/\s+/).find((w) => w && !/^(prof|dr|mr|mrs|ms|sir)\.?$/i.test(w)) ?? "there";
const newId = () => (typeof crypto !== "undefined" && "randomUUID" in crypto ? crypto.randomUUID() : `${Date.now()}-${Math.random()}`);

export function VedaAvatar({ size = "sm" }: { size?: "sm" | "lg" }) {
  return (
    <span
      aria-hidden="true"
      className={cn(
        "ink-2 flex shrink-0 items-center justify-center rounded-full bg-linear-to-br from-veda to-primary font-bold text-veda-foreground",
        size === "lg" ? "size-20 text-4xl" : "size-8 text-sm"
      )}
    >
      V
    </span>
  );
}

/** Loads the saved chat for this user + topic, then mounts a session for it. */
export function VedaChat(props: VedaChatProps) {
  const scope = chatScope(props.topic);
  const key = chatKey(props.email, scope);
  const stored = useStore(key, emptyChat, isChat);
  if (stored === null) {
    return (
      <div className="flex h-full flex-col gap-3 p-4" aria-busy="true" aria-label="Loading chat">
        <Skeleton className="h-16 w-3/4 rounded-xl" />
        <Skeleton className="ml-auto h-10 w-1/2 rounded-xl" />
        <Skeleton className="mt-auto h-24 w-full rounded-xl" />
      </div>
    );
  }
  return <ChatSession key={key} storeKey={key} initial={stored} {...props} />;
}

function ChatSession({
  storeKey,
  initial,
  email,
  name,
  topic,
  pending,
  onPendingDone,
  variant = "sheet",
  starters,
}: VedaChatProps & { storeKey: string; initial: ChatMessage[] }) {
  const [messages, setMessages] = useState<ChatMessage[]>(initial);
  const [input, setInput] = useState("");
  const [streaming, setStreaming] = useState(false);
  const [notice, setNotice] = useState<Notice>(null);
  const [demo, setDemo] = useState<string | null>(null);
  const { settings } = useSettings(email);
  const abortRef = useRef<AbortController | null>(null);
  const inputRef = useRef<HTMLTextAreaElement | null>(null);
  const logRef = useRef<HTMLDivElement | null>(null);
  const messagesRef = useRef(messages);
  const consumed = useRef<VedaAsk | null>(null);

  const persist = useCallback(
    (next: ChatMessage[]) => writeStore(storeKey, next.slice(-MAX_STORED)),
    [storeKey]
  );

  const update = useCallback((fn: (prev: ChatMessage[]) => ChatMessage[]) => {
    setMessages((prev) => {
      const next = fn(prev);
      messagesRef.current = next;
      return next;
    });
  }, []);

  // keep the newest message in view
  useEffect(() => {
    const el = logRef.current;
    if (el) el.scrollTop = el.scrollHeight;
  }, [messages, notice]);

  /** Sends one request and streams the reply into the assistant bubble with id `replyId`. */
  const stream = useCallback(
    async (ask: VedaAsk, history: ChatMessage[], replyId: string, isRetry = false): Promise<void> => {
      const controller = new AbortController();
      abortRef.current = controller;
      const reqMessages = [
        ...history.filter((m) => m.content || m.quiz).map((m) => ({ role: m.role, content: m.quiz ? JSON.stringify(m.quiz) : m.content })),
        { role: "user" as const, content: ask.text },
      ];
      let text = "";
      const setReply = (patch: Partial<ChatMessage>) => update((prev) => prev.map((m) => (m.id === replyId ? { ...m, ...patch } : m)));

      try {
        const res = await fetch("/api/veda", {
          method: "POST",
          headers: { "content-type": "application/json" },
          signal: controller.signal,
          body: JSON.stringify({
            mode: "tutor",
            action: ask.action,
            messages: reqMessages,
            topic: ask.topic ?? (topic ? { unit: topic.unit, slug: topic.slug } : undefined),
            code: ask.code,
            error: ask.error,
            problemId: ask.problemId,
            style: settings?.vedaStyle ?? "short",
          }),
        });
        if (res.status === 401) {
          update((prev) => prev.filter((m) => m.id !== replyId));
          setNotice({ kind: "login" });
          return;
        }
        if (res.status === 429) {
          const body = (await res.json().catch(() => ({}))) as { retryAfterSec?: number; limit?: number };
          update((prev) => prev.filter((m) => m.id !== replyId));
          setNotice({ kind: "rate", retryAfterSec: body.retryAfterSec ?? 3600, limit: body.limit ?? 30 });
          return;
        }
        if (!res.ok || !res.body) {
          setReply({ content: "Veda is busy. Try again in a moment.", failed: true });
          return;
        }
        setDemo(res.headers.get("x-veda-mode") === "demo" ? res.headers.get("x-veda-notice") || "Demo mode: Veda is replying with sample answers." : null);
        const reader = res.body.getReader();
        const decoder = new TextDecoder();
        for (;;) {
          const { done, value } = await reader.read();
          if (done) break;
          text += decoder.decode(value, { stream: true });
          setReply({ content: text });
        }
        text += decoder.decode();

        if (ask.action === "quiz") {
          const quiz = parseQuiz(text);
          if (quiz) {
            setReply({ content: `Here's a quick quiz${topic ? ` on ${topic.title}` : ""}. Pick an answer for each question.`, quiz, picked: [null, null, null] });
          } else if (!isRetry && !/Veda is busy/.test(text)) {
            setReply({ content: "" });
            return stream(ask, history, replyId, true); // one retry, then show the text as is
          } else {
            setReply({ content: text });
          }
        } else {
          setReply({ content: text });
        }
      } catch {
        if (controller.signal.aborted) setReply({ content: text, stopped: true });
        else setReply({ content: text ? `${text}\n\n_Veda was interrupted. Try again._` : "Veda is busy. Try again in a moment.", failed: true });
      } finally {
        if (abortRef.current === controller) abortRef.current = null;
      }
    },
    [settings?.vedaStyle, topic, update]
  );

  const send = useCallback(
    async (ask: VedaAsk) => {
      if (streaming || !ask.text.trim()) return;
      setNotice(null);
      const shown = [
        ask.text,
        ask.code?.trim() ? `\`\`\`python\n${ask.code.trim()}\n\`\`\`` : "",
        ask.error?.trim() ? `\`\`\`text\n${ask.error.trim()}\n\`\`\`` : "",
      ]
        .filter(Boolean)
        .join("\n\n");
      const history = messagesRef.current;
      const userMsg: ChatMessage = { id: newId(), role: "user", content: shown, action: ask.action };
      const reply: ChatMessage = { id: newId(), role: "assistant", content: "", action: ask.action };
      update((prev) => [...prev, userMsg, reply]);
      setStreaming(true);
      await stream(ask, history, reply.id);
      setStreaming(false);
      persist(messagesRef.current);
      inputRef.current?.focus();
    },
    [persist, stream, streaming, update]
  );

  // requests from the code runner / practice / coding tabs
  useEffect(() => {
    if (!pending || consumed.current === pending) return;
    consumed.current = pending;
    onPendingDone?.();
    void send(pending);
  }, [pending, onPendingDone, send]);

  const stop = () => abortRef.current?.abort();

  const newChat = () => {
    abortRef.current?.abort();
    update(() => []);
    setNotice(null);
    persist([]);
    inputRef.current?.focus();
  };

  const submitInput = () => {
    const text = input.trim().slice(0, MAX_INPUT_CHARS);
    if (!text) return;
    setInput("");
    if (inputRef.current) inputRef.current.style.height = "";
    void send({ action: "chat", text });
  };

  const chip = (action: Exclude<VedaAction, "chat">) => {
    const typed = input.trim().slice(0, MAX_INPUT_CHARS);
    const what = topic?.title ?? "Python";
    const asks: Record<Exclude<VedaAction, "chat">, VedaAsk> = {
      explain: { action, text: `Explain ${what}` },
      debug: typed ? { action, text: "Help me debug this.", code: typed } : { action, text: "Help me debug my code." },
      hint: { action, text: typed ? `Give me a hint: ${typed}` : `Give me a hint for ${what}` },
      quiz: { action, text: `Quiz me on ${what}` },
      eli10: { action, text: `Explain ${what} like I'm 10` },
    };
    if (action === "debug" || action === "hint") {
      setInput("");
      if (inputRef.current) inputRef.current.style.height = "";
    }
    void send(asks[action]);
  };

  const onKeyDown = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey && !e.nativeEvent.isComposing) {
      e.preventDefault();
      submitInput();
    }
  };

  const pickAnswer = (msgId: string, qi: number, oi: number) => {
    update((prev) =>
      prev.map((m) => {
        if (m.id !== msgId || !m.quiz) return m;
        const picked = [...(m.picked ?? m.quiz.questions.map(() => null))];
        if (picked[qi] !== null && picked[qi] !== undefined) return m;
        picked[qi] = oi;
        return { ...m, picked };
      })
    );
    persist(messagesRef.current);
  };

  const lastId = messages.at(-1)?.id;
  const isPage = variant === "page";

  return (
    <div className="flex h-full min-h-0 flex-col">
      {/* top bar */}
      <div className="flex items-center gap-2 border-b-3 border-outline px-3 py-2">
        <span className="ink-2 inline-flex min-w-0 items-center gap-1.5 truncate rounded-full bg-veda/15 px-3 py-1 text-xs font-bold">
          {topic ? (
            <>
              Talking about: <span className="truncate">{topic.title}</span>
            </>
          ) : (
            "General chat"
          )}
        </span>
        <Button type="button" size="xs" variant="secondary" className="ml-auto" onClick={newChat} disabled={!messages.length && !streaming}>
          <Plus aria-hidden="true" /> New chat
        </Button>
      </div>

      {demo ? (
        <p className="border-b-3 border-outline bg-warning-soft px-3 py-2 text-xs font-medium" role="note">
          <AlertTriangle className="mr-1 inline size-3.5 align-[-2px]" aria-hidden="true" />
          {demo}
        </p>
      ) : null}

      {/* messages */}
      <div ref={logRef} role="log" aria-live="polite" aria-label="Conversation with Veda" className="min-h-0 flex-1 space-y-4 overflow-y-auto p-3 sm:p-4">
        {messages.length === 0 ? (
          <div className={cn("flex flex-col items-center text-center", isPage ? "gap-4 py-10" : "gap-3 py-6")}>
            <VedaAvatar size={isPage ? "lg" : "sm"} />
            <p className={cn("font-bold", isPage ? "text-2xl sm:text-3xl" : "text-lg")}>
              Hi {firstName(name)}, I&apos;m Veda 👋 What shall we learn today?
            </p>
            <p className="max-w-md text-sm text-muted-foreground">
              {topic ? `Ask anything about ${topic.title}, or tap a chip below.` : "Ask me anything from your Python syllabus. I give hints before answers."}
            </p>
            {starters?.length ? (
              <div className="grid w-full max-w-xl gap-2 sm:grid-cols-2">
                {starters.map((s) => (
                  <button
                    key={s.label}
                    type="button"
                    onClick={() => void send(s.ask)}
                    className="ink-2 rounded-xl bg-card p-3 text-left text-sm font-bold shadow-hard-sm transition-transform hover:-translate-y-0.5"
                  >
                    {s.label}
                  </button>
                ))}
              </div>
            ) : null}
          </div>
        ) : (
          messages.map((m) =>
            m.role === "user" ? (
              <div key={m.id} className="flex justify-end">
                <div className="ink-2 max-w-[85%] rounded-2xl rounded-br-sm bg-primary px-3 py-2 text-primary-foreground [&_.prose-pl_:not(pre)>code]:text-foreground">
                  <VedaMarkdown text={m.content} />
                </div>
              </div>
            ) : (
              <div key={m.id} className="flex items-start gap-2">
                <VedaAvatar />
                <div
                  className={cn(
                    "min-w-0 max-w-[90%] rounded-2xl rounded-tl-sm border-l-4 border-veda bg-surface px-3 py-2",
                    m.failed && "border-destructive"
                  )}
                >
                  {m.quiz ? (
                    <>
                      <p className="mb-2 text-sm font-medium">{m.content}</p>
                      <QuizCards quiz={m.quiz} picked={m.picked} onPick={(qi, oi) => pickAnswer(m.id, qi, oi)} />
                    </>
                  ) : m.action === "quiz" && streaming && m.id === lastId ? (
                    <p className="text-sm text-muted-foreground">Writing your quiz… ▍</p>
                  ) : m.content ? (
                    <>
                      <VedaMarkdown text={m.content} />
                      {streaming && m.id === lastId ? <span className="animate-pulse font-bold text-veda" aria-hidden="true">▍</span> : null}
                    </>
                  ) : streaming && m.id === lastId ? (
                    <p className="text-sm text-muted-foreground" aria-label="Veda is typing">
                      <span className="animate-pulse font-bold text-veda">▍</span>
                    </p>
                  ) : (
                    <p className="text-sm text-muted-foreground">(stopped)</p>
                  )}
                  {m.stopped ? <p className="mt-1 text-xs text-muted-foreground">Stopped.</p> : null}
                </div>
              </div>
            )
          )
        )}

        {notice?.kind === "rate" ? (
          <div className="ink flex items-start gap-3 rounded-xl bg-warning-soft p-3 shadow-hard-sm" role="alert">
            <Clock className="mt-0.5 size-5 shrink-0" aria-hidden="true" />
            <p className="text-sm font-medium">
              You&apos;ve reached {notice.limit} messages this hour. Try again in {Math.max(1, Math.ceil(notice.retryAfterSec / 60))} min.
            </p>
          </div>
        ) : null}
        {notice?.kind === "login" ? (
          <div className="ink flex flex-wrap items-center gap-3 rounded-xl bg-card p-3 shadow-hard-sm" role="alert">
            <p className="text-sm font-medium">Please log in to chat with Veda.</p>
            <Button asChild size="xs">
              <Link href={`/login?next=${encodeURIComponent(typeof window !== "undefined" ? window.location.pathname + window.location.search : "/veda")}`}>
                <LogIn aria-hidden="true" /> Log in
              </Link>
            </Button>
          </div>
        ) : null}
      </div>

      {/* chips + input */}
      <div className="space-y-2 border-t-3 border-outline bg-card p-3">
        <div className="-mx-1 flex gap-1.5 overflow-x-auto px-1 pb-1" role="group" aria-label="Quick actions">
          {(Object.keys(ACTION_LABEL) as (keyof typeof ACTION_LABEL)[]).map((a) => (
            <Button key={a} type="button" size="xs" variant="secondary" className="shrink-0 rounded-full" disabled={streaming} onClick={() => chip(a)}>
              <span aria-hidden="true">{ACTION_LABEL[a].emoji}</span> {ACTION_LABEL[a].label}
            </Button>
          ))}
        </div>
        <div className="flex items-end gap-2">
          <label htmlFor={`${storeKey}-input`} className="sr-only">
            Message Veda
          </label>
          <textarea
            id={`${storeKey}-input`}
            ref={inputRef}
            value={input}
            rows={1}
            maxLength={MAX_INPUT_CHARS}
            placeholder={topic ? `Ask about ${topic.title}…` : "Ask Veda anything about Python…"}
            onChange={(e) => {
              setInput(e.target.value);
              e.target.style.height = "auto";
              e.target.style.height = `${Math.min(e.target.scrollHeight, 180)}px`;
            }}
            onKeyDown={onKeyDown}
            className="ink-2 max-h-45 min-h-10 flex-1 resize-none rounded-lg bg-background px-3 py-2 text-sm"
          />
          {streaming ? (
            <Button type="button" variant="secondary" size="icon" onClick={stop} aria-label="Stop Veda's reply" title="Stop">
              <Square aria-hidden="true" />
            </Button>
          ) : (
            <Button type="button" variant="veda" size="icon" onClick={submitInput} disabled={!input.trim()} aria-label="Send message" title="Send (Enter)">
              <Send aria-hidden="true" />
            </Button>
          )}
        </div>
        <div className="flex justify-between gap-2 text-xs text-muted-foreground">
          <span>Veda can make mistakes. Check important answers.</span>
          <span aria-live="off" className={cn(input.length > MAX_INPUT_CHARS * 0.9 && "font-bold text-danger-text")}>
            {input.length}/{MAX_INPUT_CHARS}
          </span>
        </div>
      </div>
    </div>
  );
}

function QuizCards({ quiz, picked, onPick }: { quiz: VedaQuiz; picked?: (number | null)[]; onPick: (qi: number, oi: number) => void }) {
  const score = quiz.questions.reduce((s, q, i) => s + (picked?.[i] === q.answerIndex ? 1 : 0), 0);
  const done = quiz.questions.every((_, i) => picked?.[i] !== null && picked?.[i] !== undefined);
  return (
    <div className="space-y-3">
      {quiz.questions.map((q, qi) => {
        const chosen = picked?.[qi];
        const answered = chosen !== null && chosen !== undefined;
        return (
          <fieldset key={qi} className="ink-2 rounded-xl bg-card p-3">
            <legend className="sr-only">Question {qi + 1}</legend>
            <p className="mb-2 text-sm font-bold">
              {qi + 1}. <VedaInline text={q.q} />
            </p>
            <div className="grid gap-1.5">
              {q.options.map((o, oi) => {
                const correct = oi === q.answerIndex;
                return (
                  <button
                    key={oi}
                    type="button"
                    disabled={answered}
                    aria-pressed={chosen === oi}
                    onClick={() => onPick(qi, oi)}
                    className={cn(
                      "ink-2 flex items-center gap-2 rounded-lg px-3 py-1.5 text-left text-sm transition-colors",
                      !answered && "bg-background hover:bg-veda/15",
                      answered && correct && "bg-success-soft font-bold",
                      answered && chosen === oi && !correct && "bg-danger-soft",
                      answered && !correct && chosen !== oi && "bg-background opacity-70"
                    )}
                  >
                    <span className="font-mono text-xs font-bold">{String.fromCharCode(65 + oi)}</span>
                    <VedaInline text={o} />
                    {answered && correct ? <CheckCircle2 className="ml-auto size-4 text-success-text" aria-label="Correct answer" /> : null}
                    {answered && chosen === oi && !correct ? <XCircle className="ml-auto size-4 text-danger-text" aria-label="Your answer" /> : null}
                  </button>
                );
              })}
            </div>
            {answered ? (
              <p className={cn("mt-2 text-sm", chosen === q.answerIndex ? "text-success-text" : "text-danger-text")} aria-live="polite">
                <b>{chosen === q.answerIndex ? "Correct!" : "Not quite."}</b> <VedaInline text={q.explain} />
              </p>
            ) : null}
          </fieldset>
        );
      })}
      {done ? (
        <p className="text-sm font-bold">
          Score: {score}/{quiz.questions.length} {score === quiz.questions.length ? "🎉" : "Ask me about the ones you missed!"}
        </p>
      ) : null}
    </div>
  );
}

/** `code` spans inside short quiz text; everything else as plain text. */
function VedaInline({ text }: { text: string }) {
  return (
    <span>
      {text.split(/(`[^`]+`)/g).map((part, i) =>
        part.startsWith("`") && part.endsWith("`") && part.length > 2 ? (
          <code key={i} className="ink-2 rounded bg-surface px-1 font-mono text-[0.9em]">
            {part.slice(1, -1)}
          </code>
        ) : (
          <span key={i}>{part}</span>
        )
      )}
    </span>
  );
}
