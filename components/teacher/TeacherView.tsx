"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { ArrowDown, ArrowUp, Activity, BarChart3, Info, Link2, Mic, Search, TrendingDown, Users } from "lucide-react";
import { toast } from "sonner";
import { cn } from "@/lib/utils";
import { ALL_TOPICS, UNITS } from "@/lib/syllabus";
import { UNIT_STYLE } from "@/lib/design";
import { demoClass, topicAverages, unitAverages, type DemoStudent } from "@/lib/demoClass";
import { emptyProgress, isProgress, localDay, practiceCorrect, topicKey, topicPercentOf } from "@/lib/progress";
import { storeKey, useStore } from "@/lib/localStore";
import type { InterviewRecord } from "@/lib/settings";
import { Button } from "@/components/ui/button";
import { Sheet, SheetContent, SheetDescription, SheetHeader, SheetTitle } from "@/components/ui/sheet";
import type { ClientUser } from "@/components/auth/UserProvider";

export type UsageInfo = {
  since: string;
  total: number;
  requests: Record<string, number>;
  demo: number;
  live: number;
  inputTokens: number;
  outputTokens: number;
  costUsd: number;
  interviewsStarted: number;
  rateLimited: number;
  settings: { perUserPerHour: number; perIpPerHour: number; interviewsPerDay: number; modelMain: string; modelFast: string; live: boolean };
};

type Row = DemoStudent & { you?: boolean };
type SortKey = "name" | "overall" | "xp" | "streak" | "practiceAvg" | "lastInterview";

const DEMO_STUDENT = "student@pylearn.demo";
const emptyList = (): InterviewRecord[] => [];
const isList = (v: unknown): v is InterviewRecord[] => Array.isArray(v);

/** The demo student's real progress from this browser, shaped like a class row. */
function useYouRow(): Row | null {
  const progress = useStore(storeKey(DEMO_STUDENT, "progress"), emptyProgress, isProgress);
  const interviews = useStore(storeKey(DEMO_STUDENT, "interviews"), emptyList, isList);
  return useMemo(() => {
    if (!progress || !interviews) return null;
    const topics = ALL_TOPICS.map((t) => topicPercentOf(progress.topics[topicKey(t.unit, t.slug)]));
    const practised = Object.values(progress.topics).filter((tp) => Object.keys(tp.practice).length);
    const scores = interviews
      .filter((r) => r.status === "completed" && r.overall !== null)
      .slice(0, 5)
      .reverse()
      .map((r) => r.overall as number);
    const last = progress.streak.lastDay;
    const days = last ? Math.max(0, Math.round((Date.parse(localDay()) - Date.parse(last)) / 86_400_000)) : 99;
    return {
      id: "you",
      you: true,
      name: "You (demo)",
      topics,
      unitPercent: unitAverages(topics),
      overall: Math.round(topics.reduce((a, b) => a + b, 0) / topics.length),
      xp: progress.xp,
      streak: progress.streak.count,
      practiceAvg: practised.length ? Math.round((practised.reduce((s, tp) => s + practiceCorrect(tp), 0) / practised.length) * 10) / 10 : 0,
      interviews: scores,
      lastInterview: scores.at(-1) ?? null,
      lastActiveDays: days,
    };
  }, [interviews, progress]);
}

const heat = (pct: number) => ({
  background: `color-mix(in oklab, var(--primary) ${Math.round(pct)}%, var(--surface))`,
  color: pct > 55 ? "var(--primary-foreground)" : "var(--foreground)",
});

function Tile({ icon: Icon, label, value, sub }: { icon: typeof Users; label: string; value: string; sub: string }) {
  return (
    <div className="ink rounded-2xl bg-card p-4 shadow-hard">
      <p className="flex items-center gap-1.5 text-xs font-bold tracking-wide text-muted-foreground uppercase">
        <Icon className="size-4" aria-hidden="true" /> {label}
      </p>
      <p className="mt-1 font-display text-3xl font-bold">{value}</p>
      <p className="text-sm text-muted-foreground">{sub}</p>
    </div>
  );
}

function Sparkline({ values, label }: { values: number[]; label: string }) {
  if (values.length < 2) return <p className="text-sm text-muted-foreground">{values.length ? `One interview: ${values[0]} / 10` : "No mock interviews yet."}</p>;
  const w = 260;
  const h = 80;
  const pts = values.map((v, i) => `${(i / (values.length - 1)) * (w - 16) + 8},${h - 8 - (v / 10) * (h - 16)}`).join(" ");
  const ready = h - 8 - 0.75 * (h - 16);
  return (
    <svg viewBox={`0 0 ${w} ${h}`} className="h-20 w-full max-w-xs" role="img" aria-label={label}>
      <line x1="0" x2={w} y1={ready} y2={ready} stroke="var(--success)" strokeDasharray="4 4" />
      <polyline points={pts} fill="none" stroke="var(--veda)" strokeWidth="3" strokeLinejoin="round" />
      {values.map((v, i) => (
        <circle key={i} cx={(i / (values.length - 1)) * (w - 16) + 8} cy={h - 8 - (v / 10) * (h - 16)} r="4" fill="var(--veda)" stroke="var(--outline)" strokeWidth="1.5" />
      ))}
    </svg>
  );
}

export function TeacherView({ user, usage }: { user: ClientUser; usage: UsageInfo | null }) {
  const params = useSearchParams();
  const [tab, setTab] = useState<"class" | "usage">(usage && params.get("tab") === "usage" ? "usage" : "class");
  const [query, setQuery] = useState("");
  const [sort, setSort] = useState<{ key: SortKey; dir: 1 | -1 }>({ key: "overall", dir: -1 });
  const [selected, setSelected] = useState<Row | null>(null);
  const you = useYouRow();
  const klass = demoClass();

  const rows: Row[] = useMemo(() => (you ? [you, ...klass] : klass), [klass, you]);
  const avgs = useMemo(() => topicAverages(klass), [klass]);
  const weakest = useMemo(
    () =>
      ALL_TOPICS.map((t, i) => ({ t, avg: avgs[i] }))
        .sort((a, b) => a.avg - b.avg)
        .slice(0, 5),
    [avgs]
  );
  const activeWeek = klass.filter((s) => s.lastActiveDays <= 7).length;
  const withInterviews = klass.filter((s) => s.lastInterview !== null);
  const avgInterview = withInterviews.length ? withInterviews.reduce((a, s) => a + (s.lastInterview ?? 0), 0) / withInterviews.length : 0;
  const classAvg = Math.round(klass.reduce((a, s) => a + s.overall, 0) / klass.length);

  const tableRows = useMemo(() => {
    const q = query.trim().toLowerCase();
    const list = rows.filter((r) => !q || r.name.toLowerCase().includes(q));
    return [...list].sort((a, b) => {
      if (a.you) return -1;
      if (b.you) return 1;
      const av = a[sort.key];
      const bv = b[sort.key];
      if (typeof av === "string" && typeof bv === "string") return av.localeCompare(bv) * sort.dir;
      return (((av as number | null) ?? -1) - ((bv as number | null) ?? -1)) * sort.dir;
    });
  }, [query, rows, sort]);

  const switchTab = (t: "class" | "usage") => {
    setTab(t);
    const url = new URL(window.location.href);
    if (t === "usage") url.searchParams.set("tab", "usage");
    else url.searchParams.delete("tab");
    window.history.replaceState(window.history.state, "", url);
  };

  const shareSet = async () => {
    const text = [
      "PyLearn practice set: this week's weakest topics",
      ...weakest.map(({ t }) => `- ${t.title}: ${window.location.origin}/learn/${t.unit}/${t.slug}?tab=practice`),
    ].join("\n");
    try {
      await navigator.clipboard.writeText(text);
      toast.success("Practice set copied. Paste it into your class group.");
    } catch {
      toast.error("Couldn't copy the links.");
    }
  };

  const th = (key: SortKey, label: string, cls = "") => (
    <th scope="col" aria-sort={sort.key === key ? (sort.dir === 1 ? "ascending" : "descending") : "none"} className={cn("px-3 py-2", cls)}>
      <button
        type="button"
        className="inline-flex min-h-11 min-w-11 items-center gap-1 font-bold"
        onClick={() => setSort((s) => (s.key === key ? { key, dir: (s.dir * -1) as 1 | -1 } : { key, dir: key === "name" ? 1 : -1 }))}
      >
        {label}
        {sort.key === key ? sort.dir === 1 ? <ArrowUp className="size-3.5" aria-hidden="true" /> : <ArrowDown className="size-3.5" aria-hidden="true" /> : null}
      </button>
    </th>
  );

  return (
    <div className="mx-auto w-full max-w-7xl space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="text-3xl sm:text-4xl">Class progress</h1>
        {usage ? (
          <div className="ink-2 inline-flex rounded-full bg-card p-1" role="tablist" aria-label="Teacher view sections">
            {(["class", "usage"] as const).map((t) => (
              <button
                key={t}
                type="button"
                role="tab"
                aria-selected={tab === t}
                onClick={() => switchTab(t)}
                className={cn("min-h-9 rounded-full px-4 text-sm font-bold", tab === t ? "bg-veda text-veda-foreground" : "hover:bg-surface")}
              >
                {t === "class" ? "Class" : "Veda usage"}
              </button>
            ))}
          </div>
        ) : null}
      </div>
      <p className="ink-2 flex items-start gap-2 rounded-xl bg-warning-soft px-3 py-2 text-sm font-medium" role="note">
        <Info className="mt-0.5 size-4 shrink-0" aria-hidden="true" />
        Demo data: in a real deployment this would come from a database. &ldquo;You (demo)&rdquo; is the demo student&apos;s real progress from this browser.
      </p>

      {tab === "usage" && usage ? (
        <UsagePanel usage={usage} />
      ) : (
        <>
          <section aria-label="Class summary" className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
            <Tile icon={Users} label="Class average" value={`${classAvg}%`} sub={`of the syllabus · ${klass.length} students`} />
            <Tile icon={Activity} label="Active this week" value={`${activeWeek}/${klass.length}`} sub="studied in the last 7 days" />
            <Tile icon={Mic} label="Interview average" value={avgInterview ? `${avgInterview.toFixed(1)} / 10` : "–"} sub={`last mock interview · ${withInterviews.length} students`} />
            <Tile icon={TrendingDown} label="Lowest topic" value={`${weakest[0].avg}%`} sub={weakest[0].t.title} />
          </section>

          {/* heatmap */}
          <section aria-labelledby="heat-h" className="ink space-y-3 rounded-2xl bg-card p-4 shadow-hard">
            <h2 id="heat-h" className="text-2xl">
              Topic heatmap
            </h2>
            <p className="text-sm text-muted-foreground">Each cell is a student&apos;s completion of a topic (darker = more complete). Scroll sideways on small screens.</p>
            <div className="overflow-x-auto">
              <table className="border-separate border-spacing-0.5 text-xs">
                <caption className="sr-only">Completion percentage for each student and topic</caption>
                <thead>
                  <tr>
                    <th scope="col" className="sticky left-0 z-10 min-w-36 bg-card px-2 text-left">
                      Student
                    </th>
                    {ALL_TOPICS.map((t, i) => (
                      <th key={t.slug} scope="col" className="w-8 px-0.5 font-bold">
                        <abbr title={`${i + 1}. ${t.title} (Unit ${t.unit})`} className={cn("ink-2 block rounded px-1 no-underline", UNIT_STYLE[t.unit].bg, UNIT_STYLE[t.unit].text)}>
                          {i + 1}
                        </abbr>
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {rows.map((r) => (
                    <tr key={r.id}>
                      <th scope="row" className={cn("sticky left-0 z-10 bg-card px-2 py-0.5 text-left font-bold whitespace-nowrap", r.you && "text-veda")}>
                        {r.name}
                      </th>
                      {r.topics.map((pct, i) => (
                        <td key={i} className={cn("h-7 w-8 rounded text-center font-mono", r.you && "outline-2 outline-veda")} style={heat(pct)} title={`${r.name}: ${ALL_TOPICS[i].title} ${pct}%`}>
                          {pct >= 100 ? "✓" : pct ? pct : ""}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <div className="grid gap-5 lg:grid-cols-[minmax(0,1fr)_320px]">
            {/* student table */}
            <section aria-labelledby="students-h" className="ink min-w-0 space-y-3 rounded-2xl bg-card p-4 shadow-hard">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <h2 id="students-h" className="text-2xl">
                  Students
                </h2>
                <div className="relative">
                  <Search className="pointer-events-none absolute top-1/2 left-2.5 size-4 -translate-y-1/2 text-muted-foreground" aria-hidden="true" />
                  <label htmlFor="student-search" className="sr-only">
                    Search students
                  </label>
                  <input
                    id="student-search"
                    type="search"
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    placeholder="Search by name"
                    className="ink-2 h-10 w-56 rounded-lg bg-background pr-2 pl-8 text-sm"
                  />
                </div>
              </div>
              <div className="overflow-x-auto">
                <table className="w-full min-w-[620px] text-sm">
                  <caption className="sr-only">Students, sortable by each column. Select a name to see details.</caption>
                  <thead className="border-b-3 border-outline text-left">
                    <tr>
                      {th("name", "Name")}
                      {th("overall", "Progress")}
                      {th("xp", "XP")}
                      {th("streak", "Streak")}
                      {th("practiceAvg", "Practice")}
                      {th("lastInterview", "Interview")}
                    </tr>
                  </thead>
                  <tbody>
                    {tableRows.map((r) => (
                      <tr key={r.id} className={cn("border-b-2 border-border last:border-0", r.you && "bg-veda/10")}>
                        <td className="px-3 py-1.5">
                          <button type="button" className="min-h-9 text-left font-bold underline-offset-4 hover:underline" onClick={() => setSelected(r)}>
                            {r.name}
                          </button>
                        </td>
                        <td className="px-3 py-1.5">
                          <span className="flex items-center gap-2">
                            <span className="ink-2 h-2.5 w-20 overflow-hidden rounded-full bg-surface">
                              <span className="block h-full bg-primary" style={{ width: `${r.overall}%` }} />
                            </span>
                            {r.overall}%
                          </span>
                        </td>
                        <td className="px-3 py-1.5">{r.xp}</td>
                        <td className="px-3 py-1.5">{r.streak} 🔥</td>
                        <td className="px-3 py-1.5">{r.practiceAvg}/10</td>
                        <td className="px-3 py-1.5">{r.lastInterview === null ? "–" : `${r.lastInterview.toFixed(1)}`}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>

            {/* weakest topics */}
            <section aria-labelledby="weak-h" className="ink h-fit space-y-3 rounded-2xl bg-card p-4 shadow-hard">
              <h2 id="weak-h" className="text-2xl">
                Weakest topics this week
              </h2>
              <ol className="space-y-2">
                {weakest.map(({ t, avg }, i) => (
                  <li key={t.slug} className="flex items-center gap-2 text-sm">
                    <span className="ink-2 flex size-7 shrink-0 items-center justify-center rounded-full bg-danger-soft font-bold">{i + 1}</span>
                    <Link href={`/learn/${t.unit}/${t.slug}?tab=practice`} className="min-w-0 flex-1 font-bold underline-offset-4 hover:underline">
                      {t.title}
                    </Link>
                    <span className="font-mono">{avg}%</span>
                  </li>
                ))}
              </ol>
              <Button type="button" variant="veda" onClick={() => void shareSet()}>
                <Link2 aria-hidden="true" /> Share practice set
              </Button>
            </section>
          </div>
        </>
      )}

      <Sheet open={!!selected} onOpenChange={(o) => !o && setSelected(null)}>
        <SheetContent side="right" className="w-full gap-0 border-l-3 border-outline data-[side=right]:sm:max-w-[420px]">
          {selected ? (
            <>
              <SheetHeader className="border-b-3 border-outline">
                <SheetTitle className="text-2xl">{selected.name}</SheetTitle>
                <SheetDescription>
                  {selected.overall}% of the syllabus · {selected.xp} XP · {selected.streak}-day streak ·{" "}
                  {selected.lastActiveDays === 0 ? "active today" : `active ${selected.lastActiveDays} days ago`}
                </SheetDescription>
              </SheetHeader>
              <div className="space-y-5 overflow-y-auto p-4">
                <div>
                  <h3 className="mb-2 font-bold">Progress by unit</h3>
                  <ul className="space-y-2">
                    {UNITS.map((u, i) => (
                      <li key={u.number} className="grid grid-cols-[64px_1fr_44px] items-center gap-2 text-sm">
                        <span className="font-bold">Unit {u.roman}</span>
                        <span className="ink-2 h-3 overflow-hidden rounded-full bg-surface">
                          <span className={cn("block h-full", UNIT_STYLE[u.number].bg)} style={{ width: `${selected.unitPercent[i]}%` }} />
                        </span>
                        <b className="text-right">{selected.unitPercent[i]}%</b>
                      </li>
                    ))}
                  </ul>
                </div>
                <div>
                  <h3 className="mb-2 font-bold">Mock interview trend</h3>
                  <Sparkline values={selected.interviews} label={`Interview scores for ${selected.name}: ${selected.interviews.join(", ")} out of 10`} />
                </div>
                <p className="text-sm">
                  Practice average: <b>{selected.practiceAvg}/10</b>
                </p>
              </div>
            </>
          ) : null}
        </SheetContent>
      </Sheet>
      <span className="sr-only">Signed in as {user.name}</span>
    </div>
  );
}

const SAMPLE: Pick<UsageInfo, "total" | "requests" | "demo" | "live" | "inputTokens" | "outputTokens" | "costUsd" | "interviewsStarted" | "rateLimited"> = {
  total: 412,
  requests: { chat: 168, explain: 74, debug: 61, hint: 52, quiz: 31, eli10: 12, interview: 14 },
  demo: 0,
  live: 412,
  inputTokens: 1_284_000,
  outputTokens: 196_500,
  costUsd: 4.33,
  interviewsStarted: 9,
  rateLimited: 3,
};

function UsagePanel({ usage }: { usage: UsageInfo }) {
  const sample = usage.total === 0;
  const u = sample ? { ...usage, ...SAMPLE } : usage;
  const max = Math.max(1, ...Object.values(u.requests));
  return (
    <div className="space-y-5">
      <p className="text-sm text-muted-foreground">
        {sample
          ? "Sample numbers: no Veda requests have reached this server since it started."
          : `Since the server started (${new Date(usage.since).toLocaleString("en-IN")}). Counters are in memory and reset on restart.`}
      </p>
      <section aria-label="Usage summary" className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <Tile icon={BarChart3} label="Veda requests" value={String(u.total)} sub={`${u.live} live · ${u.demo} demo`} />
        <Tile icon={Mic} label="Interviews started" value={String(u.interviewsStarted)} sub={`${u.rateLimited} requests rate-limited`} />
        <Tile icon={Activity} label="Tokens" value={`${(u.inputTokens / 1000).toFixed(1)}k`} sub={`in · ${(u.outputTokens / 1000).toFixed(1)}k out`} />
        <Tile icon={TrendingDown} label="Estimated cost" value={`$${u.costUsd.toFixed(2)}`} sub="at list prices per million tokens" />
      </section>
      <div className="grid gap-5 lg:grid-cols-2">
        <section aria-labelledby="by-action-h" className="ink space-y-3 rounded-2xl bg-card p-4 shadow-hard">
          <h2 id="by-action-h" className="text-xl">
            Requests by action
          </h2>
          <ul className="space-y-2">
            {Object.entries(u.requests)
              .sort((a, b) => b[1] - a[1])
              .map(([k, v]) => (
                <li key={k} className="grid grid-cols-[80px_1fr_44px] items-center gap-2 text-sm">
                  <span className="font-bold capitalize">{k}</span>
                  <span className="ink-2 h-3 overflow-hidden rounded-full bg-surface">
                    <span className="block h-full bg-veda" style={{ width: `${(v / max) * 100}%` }} />
                  </span>
                  <b className="text-right">{v}</b>
                </li>
              ))}
          </ul>
        </section>
        <section aria-labelledby="limits-h" className="ink space-y-2 rounded-2xl bg-card p-4 shadow-hard">
          <h2 id="limits-h" className="text-xl">
            Rate limits and models
          </h2>
          <dl className="grid grid-cols-[1fr_auto] gap-x-4 gap-y-1.5 text-sm">
            <dt>Messages per user per hour</dt>
            <dd className="font-bold">{usage.settings.perUserPerHour}</dd>
            <dt>Messages per IP per hour</dt>
            <dd className="font-bold">{usage.settings.perIpPerHour}</dd>
            <dt>Mock interviews per user per day</dt>
            <dd className="font-bold">{usage.settings.interviewsPerDay}</dd>
            <dt>Main model (chat, explain, debug, interviews)</dt>
            <dd className="font-mono font-bold">{usage.settings.modelMain}</dd>
            <dt>Fast model (hints, quizzes)</dt>
            <dd className="font-mono font-bold">{usage.settings.modelFast}</dd>
            <dt>Mode</dt>
            <dd className="font-bold">{usage.settings.live ? "Live AI" : "Demo (no API key)"}</dd>
          </dl>
          <p className="text-xs text-muted-foreground">Set VEDA_RATE_LIMIT_PER_HOUR, VEDA_MODEL_MAIN and VEDA_MODEL_FAST in the environment.</p>
        </section>
      </div>
    </div>
  );
}
