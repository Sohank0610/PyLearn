"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { CheckCircle2, ChevronLeft, ChevronRight, Clock, History, Mic, MessageCircle, Search } from "lucide-react";
import { toast } from "sonner";
import { cn } from "@/lib/utils";
import { ALL_TOPICS, UNITS, getTopic } from "@/lib/syllabus";
import { saveInterview } from "@/lib/settings";
import { interviewApi } from "@/lib/veda/interviewClient";
import {
  COUNTS,
  LEVELS,
  LEVEL_LABEL,
  QTYPES,
  TYPE_LABEL,
  scopeLabelOf,
  type InterviewSettings,
  type InterviewState,
} from "@/lib/veda/interviewTypes";
import { Button } from "@/components/ui/button";
import type { ClientUser } from "@/components/auth/UserProvider";

type Scope = InterviewSettings["scope"];

/** Read ?scope=topic&unit=1&topic=looping (and the retake settings) into a valid starting state. */
function initialSettings(p: URLSearchParams): InterviewSettings {
  const scope = (["topic", "unit", "all"] as const).find((s) => s === p.get("scope")) ?? "unit";
  const unit = Math.min(5, Math.max(1, Number(p.get("unit")) || 1));
  const topic = p.get("topic") && getTopic(unit, p.get("topic") ?? "") ? (p.get("topic") as string) : "looping";
  const level = LEVELS.find((l) => l === p.get("level")) ?? "fresher";
  const count = COUNTS.find((c) => String(c) === p.get("count")) ?? 10;
  const type = QTYPES.find((t) => t === p.get("type")) ?? "mixed";
  return {
    scope,
    unit: scope === "topic" ? (getTopic(unit, topic)?.unit ?? 1) : unit,
    topic: scope === "topic" ? topic : undefined,
    level,
    count,
    type,
    timer: p.get("timer") === "1",
  };
}

function Choice({ active, onClick, children, label }: { active: boolean; onClick: () => void; children: React.ReactNode; label?: string }) {
  return (
    <button
      type="button"
      role="radio"
      aria-checked={active}
      aria-label={label}
      onClick={onClick}
      className={cn(
        "ink-2 rounded-xl px-3 py-2 text-left text-sm font-bold transition-transform",
        active ? "bg-veda text-veda-foreground shadow-hard-sm" : "bg-card hover:-translate-y-0.5"
      )}
    >
      {children}
    </button>
  );
}

const STEPS = ["What to cover", "How hard", "Format"] as const;

export function InterviewSetup({ user }: { user: ClientUser }) {
  const params = useSearchParams();
  const router = useRouter();
  const [s, setS] = useState<InterviewSettings>(() => initialSettings(params));
  const [query, setQuery] = useState("");
  const [step, setStep] = useState(0);
  const [busy, setBusy] = useState(false);
  const set = (patch: Partial<InterviewSettings>) => setS((prev) => ({ ...prev, ...patch }));

  const topic = s.scope === "topic" ? getTopic(s.unit ?? 1, s.topic ?? "") : undefined;
  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return ALL_TOPICS.filter((t) => !q || t.title.toLowerCase().includes(q) || t.subPoints.some((x) => x.toLowerCase().includes(q)));
  }, [query]);

  const coding = s.type === "theory" ? 0 : s.type === "coding" ? s.count : Math.max(1, Math.round(s.count * 0.3));
  const minutes = (s.count - coding) * 2 + coding * 5;
  const scopeText = scopeLabelOf(s, topic?.title);
  const summary = `${s.count} ${TYPE_LABEL[s.type]} questions on ${scopeText}, ${LEVEL_LABEL[s.level]}, ~${minutes} min`;
  const smallPool = s.scope === "topic" && (s.count > 13 || (s.type === "coding" && s.count > 3));

  const start = async () => {
    setBusy(true);
    const res = await interviewApi<InterviewState>({ action: "start", settings: s });
    setBusy(false);
    if (!res.ok) {
      if (res.status === 429) {
        toast.error(
          res.reason === "daily"
            ? "You've taken 10 interviews today. Come back tomorrow."
            : `You've reached your Veda limit this hour. Try again in ${Math.ceil((res.retryAfterSec ?? 3600) / 60)} min.`
        );
      } else toast.error("Veda couldn't start the interview. Check your connection and try again.");
      return;
    }
    const st = res.data;
    saveInterview(user.email, {
      id: st.id,
      date: new Date().toISOString(),
      settings: st.settings,
      scopeLabel: st.scopeLabel,
      n: st.n,
      demo: st.demo,
      status: "in_progress",
      durationSec: 0,
      overall: null,
      criteriaAvg: { correctness: null, clarity: null, codeQuality: null, edgeCases: null },
      perTopic: [],
      questions: [],
    });
    router.push(`/veda/interview/${st.id}`);
  };

  const section = (k: number) => cn("space-y-3", step !== k && "hidden md:block");

  return (
    <div className="mx-auto w-full max-w-6xl space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="flex items-center gap-2 text-3xl sm:text-4xl">
          <Mic className="size-7 text-veda" aria-hidden="true" /> Mock interview
        </h1>
        <div className="flex flex-wrap items-center gap-2">
          <Button asChild variant="secondary" size="sm">
            <Link href="/veda/interview/history">
              <History aria-hidden="true" /> History
            </Link>
          </Button>
          <nav aria-label="Veda mode" className="ink-2 inline-flex rounded-full bg-card p-1">
            <Link href="/veda" className="inline-flex items-center gap-1.5 rounded-full px-4 py-1.5 text-sm font-bold hover:bg-surface">
              <MessageCircle className="size-4" aria-hidden="true" /> Tutor
            </Link>
            <span aria-current="page" className="inline-flex items-center gap-1.5 rounded-full bg-veda px-4 py-1.5 text-sm font-bold text-veda-foreground">
              <Mic className="size-4" aria-hidden="true" /> Interviewer
            </span>
          </nav>
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-[minmax(0,1fr)_300px]">
        <div className="ink space-y-6 rounded-2xl bg-card p-5 shadow-hard sm:p-6">
          {/* mobile step indicator */}
          <p className="text-sm font-bold md:hidden" aria-live="polite">
            Step {step + 1} of {STEPS.length}: {STEPS[step]}
          </p>

          {/* 1. scope */}
          <fieldset className={section(0)}>
            <legend className="mb-2 text-xl font-bold">1. Scope</legend>
            <div role="radiogroup" aria-label="Scope" className="grid gap-2 sm:grid-cols-3">
              {(
                [
                  ["topic", "One topic"],
                  ["unit", "One unit"],
                  ["all", "Whole syllabus"],
                ] as [Scope, string][]
              ).map(([v, l]) => (
                <Choice key={v} active={s.scope === v} onClick={() => set({ scope: v, topic: v === "topic" ? (s.topic ?? "looping") : undefined, unit: v === "topic" ? (getTopic(s.unit ?? 1, s.topic ?? "looping")?.unit ?? 1) : (s.unit ?? 1) })}>
                  {l}
                </Choice>
              ))}
            </div>
            {s.scope === "topic" ? (
              <div className="space-y-2">
                <label htmlFor="iv-topic-search" className="flex items-center gap-2 text-sm font-bold">
                  <Search className="size-4" aria-hidden="true" /> Find a topic
                </label>
                <input
                  id="iv-topic-search"
                  type="search"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="Type to search, e.g. loops"
                  className="ink-2 w-full rounded-lg bg-background px-3 py-2 text-sm"
                />
                <select
                  aria-label="Topic"
                  size={6}
                  value={`${s.unit}/${s.topic}`}
                  onChange={(e) => {
                    const [u, slug] = e.target.value.split("/");
                    set({ unit: Number(u), topic: slug });
                  }}
                  className="ink-2 w-full rounded-lg bg-background p-1 text-sm"
                >
                  {UNITS.map((u) => {
                    const ts = filtered.filter((t) => t.unit === u.number);
                    return ts.length ? (
                      <optgroup key={u.number} label={`Unit ${u.roman}: ${u.title}`}>
                        {ts.map((t) => (
                          <option key={t.slug} value={`${t.unit}/${t.slug}`}>
                            {t.title}
                          </option>
                        ))}
                      </optgroup>
                    ) : null;
                  })}
                </select>
                {topic ? <p className="text-sm">Selected: <b>{topic.title}</b></p> : null}
              </div>
            ) : s.scope === "unit" ? (
              <div role="radiogroup" aria-label="Unit" className="grid grid-cols-5 gap-2">
                {UNITS.map((u) => (
                  <Choice key={u.number} active={s.unit === u.number} onClick={() => set({ unit: u.number })} label={`Unit ${u.roman}: ${u.title}`}>
                    <span className="block text-center">Unit {u.roman}</span>
                  </Choice>
                ))}
              </div>
            ) : null}
            {s.scope === "unit" ? <p className="text-sm text-muted-foreground">{UNITS.find((u) => u.number === s.unit)?.title}</p> : null}
          </fieldset>

          {/* 2. level */}
          <fieldset className={section(1)}>
            <legend className="mb-2 text-xl font-bold">2. Level</legend>
            <div role="radiogroup" aria-label="Level" className="grid gap-2 sm:grid-cols-3">
              {LEVELS.map((l) => (
                <Choice key={l} active={s.level === l} onClick={() => set({ level: l })}>
                  {LEVEL_LABEL[l]}
                  <span className="block text-xs font-medium opacity-80">
                    {l === "fresher" ? "Basic questions" : l === "intermediate" ? "Intermediate questions" : "All levels, harder ones more often"}
                  </span>
                </Choice>
              ))}
            </div>
          </fieldset>

          {/* 3. format */}
          <div className={section(2)}>
            <fieldset className="space-y-2">
              <legend className="mb-2 text-xl font-bold">3. Number of questions</legend>
              <div role="radiogroup" aria-label="Number of questions" className="grid grid-cols-3 gap-2">
                {COUNTS.map((c) => (
                  <Choice key={c} active={s.count === c} onClick={() => set({ count: c })}>
                    <span className="block text-center">{c}</span>
                  </Choice>
                ))}
              </div>
            </fieldset>
            <fieldset className="space-y-2">
              <legend className="mb-2 text-xl font-bold">4. Type</legend>
              <div role="radiogroup" aria-label="Question type" className="grid gap-2 sm:grid-cols-3">
                {QTYPES.map((t) => (
                  <Choice key={t} active={s.type === t} onClick={() => set({ type: t })}>
                    {TYPE_LABEL[t]}
                    <span className="block text-xs font-medium opacity-80">
                      {t === "theory" ? "Explain concepts" : t === "coding" ? "Write functions, tested" : "70% theory, 30% coding"}
                    </span>
                  </Choice>
                ))}
              </div>
            </fieldset>
            <fieldset className="space-y-2">
              <legend className="mb-2 text-xl font-bold">5. Timer</legend>
              <div role="radiogroup" aria-label="Timer" className="grid gap-2 sm:grid-cols-2">
                <Choice active={!s.timer} onClick={() => set({ timer: false })}>
                  Off
                </Choice>
                <Choice active={s.timer} onClick={() => set({ timer: true })}>
                  2 min per question
                  <span className="block text-xs font-medium opacity-80">5 min per coding question</span>
                </Choice>
              </div>
            </fieldset>
          </div>

          <div className="flex justify-between gap-2 md:hidden">
            <Button type="button" variant="secondary" onClick={() => setStep((x) => Math.max(0, x - 1))} disabled={step === 0}>
              <ChevronLeft aria-hidden="true" /> Back
            </Button>
            {step < STEPS.length - 1 ? (
              <Button type="button" onClick={() => setStep((x) => x + 1)}>
                Next <ChevronRight aria-hidden="true" />
              </Button>
            ) : null}
          </div>

          <div className={cn("space-y-3 border-t-3 border-outline pt-5", step !== STEPS.length - 1 && "hidden md:block")}>
            <p className="flex items-center gap-2 font-bold" aria-live="polite">
              <Clock className="size-5 shrink-0" aria-hidden="true" /> {summary}
            </p>
            {smallPool ? (
              <p className="text-sm text-muted-foreground">
                One topic has 10 theory and 3 coding questions, so Veda may ask fewer than {s.count}.
              </p>
            ) : null}
            <Button type="button" variant="veda" size="lg" onClick={start} disabled={busy}>
              <Mic aria-hidden="true" /> {busy ? "Starting…" : "Start interview"}
            </Button>
          </div>
        </div>

        <aside className="ink h-fit space-y-3 rounded-2xl bg-veda/10 p-5 shadow-hard" aria-labelledby="scoring-h">
          <h2 id="scoring-h" className="text-xl">
            How you&apos;ll be scored
          </h2>
          <ul className="space-y-2 text-sm">
            {[
              ["Correctness", "Is the answer right?"],
              ["Clarity", "Is it explained clearly?"],
              ["Code quality", "Clean, readable code (coding only)"],
              ["Edge cases", "Empty input, zero, negatives, errors"],
            ].map(([k, v]) => (
              <li key={k} className="flex gap-2">
                <CheckCircle2 className="mt-0.5 size-4 shrink-0 text-veda" aria-hidden="true" />
                <span>
                  <b>{k}</b> (0–10): {v}
                </span>
              </li>
            ))}
          </ul>
          <ul className="list-disc space-y-1 pl-5 text-sm">
            <li>No hints during the interview: full feedback comes at the end.</li>
            <li>Veda may ask up to 2 follow-ups per question.</li>
            <li>Coding answers run against visible and hidden tests.</li>
          </ul>
        </aside>
      </div>
    </div>
  );
}
