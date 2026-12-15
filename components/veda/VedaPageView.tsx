"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { BookOpen, MessageCircle, MessagesSquare, Mic, Sparkles } from "lucide-react";
import { cn } from "@/lib/utils";
import { getTopic } from "@/lib/syllabus";
import { useChatScopes } from "@/lib/veda/client";
import type { ClientUser } from "@/components/auth/UserProvider";
import { VedaChat, type ChatTopic, type Starter } from "./VedaChat";

const STARTERS: Starter[] = [
  { label: "Explain list vs tuple", ask: { action: "chat", text: "Explain list vs tuple" } },
  { label: "Why do I get IndentationError?", ask: { action: "chat", text: "Why do I get IndentationError?" } },
  { label: "Quiz me on loops", ask: { action: "quiz", text: "Quiz me on loops", topic: { unit: 1, slug: "looping" } } },
  { label: "What is inheritance like I'm 10?", ask: { action: "eli10", text: "What is inheritance like I'm 10?", topic: { unit: 2, slug: "single-inheritance" } } },
];

function toTopic(scope: string | null): ChatTopic | null {
  if (!scope || scope === "general") return null;
  const [unit, slug] = scope.split("/");
  const t = getTopic(unit, slug ?? "");
  return t ? { unit: t.unit, slug: t.slug, title: t.title } : null;
}

/** /veda: left rail of chats (desktop), mode toggle, and the chat. */
export function VedaPageView({ user }: { user: ClientUser }) {
  const params = useSearchParams();
  const [scope, setScope] = useState<string>(() => (toTopic(params.get("topic")) ? (params.get("topic") as string) : "general"));
  const scopes = useChatScopes(user.email);
  const topic = useMemo(() => toTopic(scope), [scope]);

  const topicChats = useMemo(() => {
    const list = (scopes ?? []).filter((s) => s !== "general" && toTopic(s));
    if (scope !== "general" && !list.includes(scope)) list.push(scope);
    return list.map((s) => ({ scope: s, topic: toTopic(s)! }));
  }, [scopes, scope]);

  const choose = (s: string) => {
    setScope(s);
    const url = new URL(window.location.href);
    if (s === "general") url.searchParams.delete("topic");
    else url.searchParams.set("topic", s);
    window.history.replaceState(window.history.state, "", url);
  };

  return (
    <div className="mx-auto flex w-full max-w-6xl flex-col gap-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="flex items-center gap-2 text-3xl sm:text-4xl">
          <Sparkles className="size-7 text-veda" aria-hidden="true" /> Veda
        </h1>
        <nav aria-label="Veda mode" className="ink-2 inline-flex rounded-full bg-card p-1">
          <span aria-current="page" className="inline-flex items-center gap-1.5 rounded-full bg-veda px-4 py-1.5 text-sm font-bold text-veda-foreground">
            <MessageCircle className="size-4" aria-hidden="true" /> Tutor
          </span>
          <Link href="/veda/interview" className="inline-flex items-center gap-1.5 rounded-full px-4 py-1.5 text-sm font-bold hover:bg-surface">
            <Mic className="size-4" aria-hidden="true" /> Interviewer
          </Link>
        </nav>
      </div>

      {/* mobile chat picker */}
      <label className="flex items-center gap-2 text-sm font-bold md:hidden">
        Chat
        <select value={scope} onChange={(e) => choose(e.target.value)} className="ink-2 min-w-0 flex-1 rounded-lg bg-card px-2 py-1.5 text-sm">
          <option value="general">General</option>
          {topicChats.map((c) => (
            <option key={c.scope} value={c.scope}>
              {c.topic.title}
            </option>
          ))}
        </select>
      </label>

      <div className="grid gap-4 md:grid-cols-[230px_minmax(0,1fr)]">
        <aside aria-label="Your chats" className="ink hidden h-[calc(100dvh-12rem)] flex-col gap-1 overflow-y-auto rounded-2xl bg-card p-3 shadow-hard md:flex">
          <RailButton active={scope === "general"} onClick={() => choose("general")} icon={<MessagesSquare className="size-4" aria-hidden="true" />}>
            General
          </RailButton>
          <p className="mt-3 mb-1 px-2 text-xs font-bold tracking-wide text-muted-foreground uppercase">Topic chats</p>
          {scopes === null ? null : topicChats.length ? (
            topicChats.map((c) => (
              <RailButton key={c.scope} active={scope === c.scope} onClick={() => choose(c.scope)} icon={<BookOpen className="size-4" aria-hidden="true" />}>
                {c.topic.title}
              </RailButton>
            ))
          ) : (
            <p className="px-2 text-xs text-muted-foreground">
              Chats you start from a topic page (the ✨ Ask Veda button) show up here.
            </p>
          )}
        </aside>

        <section aria-label="Chat" className="ink h-[calc(100dvh-22rem)] min-h-[380px] overflow-hidden rounded-2xl bg-card shadow-hard md:h-[calc(100dvh-12rem)]">
          <VedaChat email={user.email} name={user.name} topic={topic} variant="page" starters={topic ? undefined : STARTERS} />
        </section>
      </div>
    </div>
  );
}

function RailButton({ active, onClick, icon, children }: { active: boolean; onClick: () => void; icon: React.ReactNode; children: React.ReactNode }) {
  return (
    <button
      type="button"
      onClick={onClick}
      aria-current={active ? "true" : undefined}
      className={cn(
        "flex items-center gap-2 rounded-lg px-2 py-2 text-left text-sm font-bold",
        active ? "ink-2 bg-highlight text-on-accent" : "hover:bg-surface"
      )}
    >
      {icon}
      <span className="min-w-0 truncate">{children}</span>
    </button>
  );
}
