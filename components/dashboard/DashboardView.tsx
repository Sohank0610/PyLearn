"use client";

import Link from "next/link";
import { useEffect } from "react";
import { usePathname, useRouter, useSearchParams } from "next/navigation";
import { toast } from "sonner";
import { ArrowRight, Flame, Mic, Sparkles, Trophy, Zap, BookCheck, Percent, type LucideIcon } from "lucide-react";
import type { ClientUser } from "@/components/auth/UserProvider";
import { UNITS, ALL_TOPICS, topicHref } from "@/lib/syllabus";
import { UNIT_STYLE } from "@/lib/design";
import {
  lastVisitedTopic,
  overallPercentOf,
  recentPractice,
  topicKey,
  topicPercentOf,
  topicsCompletedOf,
  unitPercentOf,
  useProgress,
} from "@/lib/progress";
import { useInterviews } from "@/lib/settings";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import dynamic from "next/dynamic";

const InterviewTrend = dynamic(() => import("@/components/interview/InterviewTrend"), {
  ssr: false,
  loading: () => <div className="h-52 w-full animate-pulse rounded-xl bg-surface" />,
});

const NOTICES: Record<string, string> = {
  "teachers-only": "Teachers only. That page is for teacher and admin accounts.",
  "admins-only": "Admins only. That page is for the admin account.",
};

function greeting(d: Date) {
  const h = d.getHours();
  return h < 12 ? "Good morning" : h < 17 ? "Good afternoon" : "Good evening";
}

function Card({ className, children }: { className?: string; children: React.ReactNode }) {
  return <section className={cn("ink rounded-2xl bg-card p-6 shadow-hard-lg", className)}>{children}</section>;
}

function Stat({ icon: Icon, label, value, sub, tone }: { icon: LucideIcon; label: string; value: string; sub: string; tone?: string }) {
  return (
    <div className={cn("ink flex flex-col gap-1 rounded-2xl bg-card p-5 shadow-hard", tone)}>
      <span className="flex items-center gap-2 text-xs font-bold tracking-widest uppercase">
        <Icon className="size-4" aria-hidden="true" />
        {label}
      </span>
      <span className="font-display text-4xl font-extrabold">{value}</span>
      <span className="text-sm">{sub}</span>
    </div>
  );
}

/** Shows ?notice=... once (from the proxy / requireRole redirect), then cleans the URL. */
function useNoticeToast() {
  const params = useSearchParams();
  const router = useRouter();
  const pathname = usePathname();
  const notice = params.get("notice");
  useEffect(() => {
    if (!notice) return;
    toast.error(NOTICES[notice] ?? "You don't have access to that page.");
    router.replace(pathname);
  }, [notice, pathname, router]);
}

export function DashboardSkeleton() {
  return (
    <div className="mx-auto grid max-w-6xl gap-7" aria-busy="true" aria-label="Loading your dashboard">
      <Skeleton className="h-20 w-2/3 rounded-xl" />
      <Skeleton className="h-36 rounded-2xl" />
      <div className="grid grid-cols-2 gap-5 lg:grid-cols-5">
        {Array.from({ length: 5 }, (_, i) => (
          <Skeleton key={i} className="h-32 rounded-2xl" />
        ))}
      </div>
      <div className="grid gap-7 lg:grid-cols-2">
        <Skeleton className="h-72 rounded-2xl" />
        <Skeleton className="h-72 rounded-2xl" />
      </div>
    </div>
  );
}

export function DashboardView({ user }: { user: ClientUser }) {
  useNoticeToast();
  const { progress } = useProgress(user.email);
  const { interviews } = useInterviews(user.email);

  if (!progress || !interviews) return <DashboardSkeleton />;

  const now = new Date();
  const firstName = user.name.replace(/^Prof\.\s*/, "").split(" ")[0];
  const last = lastVisitedTopic(progress);
  const lastPct = last ? topicPercentOf(progress.topics[topicKey(last.unit, last.slug)]) : 0;
  const recent = recentPractice(progress);
  const completed = interviews.filter((x) => x.status === "completed");
  const started = Object.keys(progress.topics).length > 0;

  return (
    <div className="mx-auto grid max-w-6xl gap-7">
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="font-medium text-muted-foreground">
            {now.toLocaleDateString("en-IN", { weekday: "long", day: "numeric", month: "long", year: "numeric" })}
          </p>
          <h1 className="text-4xl sm:text-5xl">
            {greeting(now)}, {firstName}.
          </h1>
        </div>
        <Button asChild variant="veda">
          <Link href="/veda">
            <Sparkles aria-hidden="true" /> Ask Veda
          </Link>
        </Button>
      </header>

      {/* Continue learning */}
      <section aria-labelledby="continue-title" className="ink flex flex-wrap items-center justify-between gap-6 rounded-2xl bg-primary p-7 text-on-accent shadow-hard-lg">
        <div className="flex flex-col gap-2">
          <span id="continue-title" className="text-xs font-bold tracking-widest uppercase">
            {last ? "Continue learning" : "Start here"}
          </span>
          <span className="font-display text-3xl font-extrabold">
            {last ? last.title : `Unit I · ${ALL_TOPICS[0].title}`}
          </span>
          {last ? (
            <span className="flex items-center gap-3">
              <span className="ink-2 block h-4 w-56 overflow-hidden rounded-full bg-surface">
                <span className="block h-full bg-foreground" style={{ width: `${lastPct}%` }} />
              </span>
              <b>{lastPct}%</b>
            </span>
          ) : (
            <span>Start with Unit I → Features of Python</span>
          )}
        </div>
        <Button asChild variant="secondary" size="lg">
          <Link href={topicHref(last ?? ALL_TOPICS[0])}>
            {last ? "Resume" : "Start"} <ArrowRight aria-hidden="true" />
          </Link>
        </Button>
      </section>

      {/* Stat tiles */}
      <div className="grid grid-cols-2 gap-5 lg:grid-cols-5">
        <Stat icon={Percent} label="Overall" value={`${overallPercentOf(progress)}%`} sub="of the syllabus" />
        <Stat
          icon={Flame}
          label="Streak"
          value={`${progress.streak.count} ${progress.streak.count === 1 ? "day" : "days"}`}
          sub={progress.streak.count ? "Keep it going" : "Learn today to start"}
          tone="bg-highlight text-on-accent"
        />
        <Stat icon={Zap} label="XP" value={progress.xp.toLocaleString("en-IN")} sub="+5 per example run" />
        <Stat icon={BookCheck} label="Topics done" value={`${topicsCompletedOf(progress)}/27`} sub="at 100% each" />
        <Stat
          icon={Mic}
          label="Interviews"
          value={String(completed.length)}
          sub="mock interviews taken"
          tone="bg-teal text-on-accent"
        />
      </div>

      <div className="grid gap-7 lg:grid-cols-12">
        {/* Progress by unit */}
        <Card className="lg:col-span-7">
          <h2 className="mb-5 text-2xl">Progress by unit</h2>
          <ul className="flex flex-col gap-4">
            {UNITS.map((u) => {
              const pct = unitPercentOf(progress, u.number);
              return (
                <li key={u.number} className="grid grid-cols-[4.5rem_1fr_3rem] items-center gap-3">
                  <b>Unit {u.roman}</b>
                  <span
                    className="ink block h-6 overflow-hidden rounded-md bg-muted"
                    role="progressbar"
                    aria-label={`Unit ${u.roman} progress`}
                    aria-valuenow={pct}
                    aria-valuemin={0}
                    aria-valuemax={100}
                  >
                    <span className={cn("block h-full", UNIT_STYLE[u.number].bg)} style={{ width: `${pct}%` }} />
                  </span>
                  <b className="text-right">{pct}%</b>
                </li>
              );
            })}
          </ul>
        </Card>

        {/* Mock interview history */}
        <Card className="flex flex-col gap-4 lg:col-span-5">
          <div className="flex items-center justify-between gap-2">
            <h2 className="text-2xl">Mock interviews</h2>
            {interviews.length ? (
              <Link href="/veda/interview/history" className="text-sm font-bold underline underline-offset-4">
                History
              </Link>
            ) : null}
          </div>
          {completed.length ? (
            <>
              <div className="flex flex-wrap gap-2 text-sm font-bold">
                <span className="ink-2 rounded-full bg-success-soft px-3 py-1">
                  Best: {Math.max(...completed.map((x) => x.overall ?? 0)).toFixed(1)} / 10
                </span>
                <span className="ink-2 rounded-full bg-surface px-3 py-1">{completed.length} taken</span>
              </div>
              <InterviewTrend records={interviews} />
              <Button asChild variant="veda" className="self-start">
                <Link href="/veda/interview">Start new</Link>
              </Button>
            </>
          ) : (
            <div className="flex flex-1 flex-col items-start justify-center gap-4 rounded-xl border-3 border-dashed border-outline p-6">
              <Trophy className="size-8" aria-hidden="true" />
              <p className="font-display text-xl font-bold">Take your first AI mock interview</p>
              <p className="text-sm text-muted-foreground">Veda asks, scores each answer 0 to 10 and gives you a report card.</p>
              <Button asChild variant="highlight">
                <Link href="/veda/interview">Start an interview</Link>
              </Button>
            </div>
          )}
        </Card>

        {/* Recent practice */}
        <Card className="lg:col-span-7">
          <h2 className="mb-4 text-2xl">Recent practice</h2>
          {recent.length ? (
            <ul className="flex flex-col gap-3">
              {recent.map(({ topic, score }) => (
                <li key={topic.slug}>
                  <Link href={`${topicHref(topic)}?tab=practice`} className="ink-2 flex items-center justify-between rounded-lg px-4 py-3 hover:bg-muted">
                    <span>{topic.title}</span>
                    <b
                      className={cn(
                        "ink-2 rounded-full px-3 text-sm",
                        score >= 8 ? "bg-teal text-on-accent" : score >= 6 ? "bg-highlight text-on-accent" : "bg-primary text-on-accent"
                      )}
                    >
                      {score}/10
                    </b>
                  </Link>
                </li>
              ))}
            </ul>
          ) : (
            <p className="rounded-xl border-3 border-dashed border-outline p-6 text-muted-foreground">
              {started ? "No practice answers yet. Open a topic's Practice tab to check yourself." : "Your practice scores will show up here."}
            </p>
          )}
        </Card>

        {/* Ask Veda */}
        <section className="ink flex flex-col justify-center gap-4 rounded-2xl bg-veda p-7 text-veda-foreground shadow-hard-lg lg:col-span-5">
          <span className="ink flex size-14 items-center justify-center rounded-full bg-surface font-display text-2xl font-extrabold text-foreground">
            V
          </span>
          <h2 className="text-3xl">Stuck? Ask Veda about any topic.</h2>
          <p>Hints first, answers when you&apos;re ready. Veda knows the topic you&apos;re on.</p>
          <Button asChild variant="highlight" className="w-fit">
            <Link href="/veda">Open Veda</Link>
          </Button>
        </section>
      </div>
    </div>
  );
}
