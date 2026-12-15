"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useState } from "react";
import { AlertTriangle, ArrowRight, CheckCircle2, Download, LayoutDashboard, Mic, RotateCcw } from "lucide-react";
import { toast } from "sonner";
import { cn } from "@/lib/utils";
import { getTopic } from "@/lib/syllabus";
import { useInterviews } from "@/lib/settings";
import { setupHref } from "@/lib/veda/interviewClient";
import { LEVEL_LABEL, TYPE_LABEL, scoreTone, verdict, type InterviewReport } from "@/lib/veda/interviewTypes";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import { VedaMarkdown } from "@/components/veda/VedaMarkdown";
import type { ClientUser } from "@/components/auth/UserProvider";

const ReportCharts = dynamic(() => import("./ReportCharts"), {
  ssr: false,
  loading: () => (
    <div className="grid gap-4 md:grid-cols-2">
      <Skeleton className="h-72 rounded-2xl" />
      <Skeleton className="h-72 rounded-2xl" />
    </div>
  ),
});

function ScoreRing({ score }: { score: number | null }) {
  const r = 52;
  const c = 2 * Math.PI * r;
  const v = score ?? 0;
  const color = score === null ? "var(--muted-foreground)" : v >= 7.5 ? "var(--success)" : v >= 5 ? "var(--highlight)" : "var(--destructive)";
  return (
    <div className="relative size-36 shrink-0" role="img" aria-label={`Overall score ${score === null ? "not scored" : `${v.toFixed(1)} out of 10`}`}>
      <svg viewBox="0 0 120 120" className="size-36 -rotate-90" aria-hidden="true">
        <circle cx="60" cy="60" r={r} fill="none" stroke="var(--surface)" strokeWidth="12" />
        <circle cx="60" cy="60" r={r} fill="none" stroke={color} strokeWidth="12" strokeDasharray={c} strokeDashoffset={c * (1 - v / 10)} strokeLinecap="round" />
      </svg>
      <span className="absolute inset-0 flex flex-col items-center justify-center">
        <span className="font-display text-4xl font-bold">{score === null ? "–" : v.toFixed(1)}</span>
        <span className="text-xs font-bold text-muted-foreground">out of 10</span>
      </span>
    </div>
  );
}

export function InterviewReportView({ user, id }: { user: ClientUser; id: string }) {
  const { interviews } = useInterviews(user.email);
  const [pdfBusy, setPdfBusy] = useState(false);
  if (!interviews) {
    return (
      <div className="mx-auto w-full max-w-5xl space-y-4" aria-busy="true" aria-label="Loading report">
        <Skeleton className="h-48 rounded-2xl" />
        <Skeleton className="h-72 rounded-2xl" />
      </div>
    );
  }
  const rec = interviews.find((r) => r.id === id);
  if (!rec || rec.status === "in_progress") {
    return (
      <div className="ink mx-auto max-w-xl space-y-3 rounded-2xl bg-card p-6 text-center shadow-hard">
        <h1 className="text-2xl">{rec ? "This interview isn't finished yet." : "Report not found."}</h1>
        <p className="text-muted-foreground">{rec ? "Resume it to get your report card." : "Reports are saved in this browser. It may have been deleted or taken on another device."}</p>
        <div className="flex justify-center gap-2">
          {rec ? (
            <Button asChild variant="veda">
              <Link href={`/veda/interview/${id}`}>Resume</Link>
            </Button>
          ) : null}
          <Button asChild variant="secondary">
            <Link href="/veda/interview/history">History</Link>
          </Button>
        </div>
      </div>
    );
  }
  const report = rec as InterviewReport;
  const strong = report.perTopic.filter((t) => t.avg >= 7.5);
  const weak = report.perTopic.filter((t) => t.avg < 6);
  const next = [
    ...new Set([...weak.map((t) => `${t.unit}/${t.slug}`), ...report.questions.flatMap((q) => q.practiceNext.map((slug) => {
      const t = [1, 2, 3, 4, 5].map((u) => getTopic(u, slug)).find(Boolean);
      return t ? `${t.unit}/${t.slug}` : null;
    }).filter((x): x is string => !!x))]),
  ]
    .map((k) => {
      const [u, slug] = k.split("/");
      return getTopic(u, slug);
    })
    .filter((t): t is NonNullable<typeof t> => !!t)
    .slice(0, 5);
  const date = new Date(report.date);

  const pdf = async () => {
    setPdfBusy(true);
    try {
      const { downloadReportPdf } = await import("@/lib/veda/reportPdf");
      await downloadReportPdf(report, user.name);
    } catch {
      toast.error("Couldn't create the PDF. Try again.");
    } finally {
      setPdfBusy(false);
    }
  };

  return (
    <div className="mx-auto w-full max-w-5xl space-y-6">
      {/* hero */}
      <section className="ink flex flex-col items-center gap-5 rounded-2xl bg-card p-5 shadow-hard sm:flex-row sm:p-6" aria-labelledby="report-h">
        <ScoreRing score={report.overall} />
        <div className="min-w-0 space-y-2 text-center sm:text-left">
          <p className="text-sm font-bold tracking-wide text-muted-foreground uppercase">Mock interview report</p>
          <h1 id="report-h" className="text-3xl sm:text-4xl">
            {verdict(report.overall)}
          </h1>
          <p className="text-sm">
            {date.toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric" })} · {Math.max(1, Math.round(report.durationSec / 60))} min · {report.n} questions on{" "}
            {report.scopeLabel} · {LEVEL_LABEL[report.settings.level]} · {TYPE_LABEL[report.settings.type]}
          </p>
          {report.status === "abandoned" ? (
            <p className="ink-2 inline-block rounded-full bg-warning-soft px-3 py-1 text-xs font-bold">
              Left early: {report.questions.length} of {report.n} answered
            </p>
          ) : null}
          {report.demo ? <p className="text-xs text-muted-foreground">Demo mode: scripted questions and sample scoring.</p> : null}
        </div>
      </section>

      <div className="flex flex-wrap gap-2">
        <Button type="button" variant="veda" onClick={pdf} disabled={pdfBusy}>
          <Download aria-hidden="true" /> {pdfBusy ? "Creating PDF…" : "Download PDF"}
        </Button>
        <Button asChild variant="secondary">
          <Link href={setupHref(report.settings)}>
            <RotateCcw aria-hidden="true" /> Retake with same settings
          </Link>
        </Button>
        <Button asChild variant="secondary">
          <Link href="/veda/interview">
            <Mic aria-hidden="true" /> New interview
          </Link>
        </Button>
        <Button asChild variant="secondary">
          <Link href="/dashboard">
            <LayoutDashboard aria-hidden="true" /> Back to dashboard
          </Link>
        </Button>
      </div>

      {report.questions.length ? <ReportCharts report={report} /> : null}

      {strong.length || weak.length ? (
        <section className="grid gap-4 sm:grid-cols-2" aria-label="Strong and weak topics">
          <div className="ink rounded-2xl bg-card p-4 shadow-hard">
            <h2 className="mb-2 text-lg">Strong topics</h2>
            <div className="flex flex-wrap gap-2">
              {strong.length ? strong.map((t) => <span key={t.slug} className="ink-2 rounded-full bg-success-soft px-3 py-1 text-sm font-bold">{t.title} · {t.avg.toFixed(1)}</span>) : <p className="text-sm text-muted-foreground">None above 7.5 yet.</p>}
            </div>
          </div>
          <div className="ink rounded-2xl bg-card p-4 shadow-hard">
            <h2 className="mb-2 text-lg">Weak topics</h2>
            <div className="flex flex-wrap gap-2">
              {weak.length ? weak.map((t) => <span key={t.slug} className="ink-2 rounded-full bg-danger-soft px-3 py-1 text-sm font-bold">{t.title} · {t.avg.toFixed(1)}</span>) : <p className="text-sm text-muted-foreground">No topic below 6. Nice!</p>}
            </div>
          </div>
        </section>
      ) : null}

      {/* question by question */}
      <section aria-labelledby="review-h" className="space-y-3">
        <h2 id="review-h" className="text-2xl">
          Question-by-question review
        </h2>
        <Accordion type="multiple" className="space-y-3">
          {report.questions.map((q) => (
            <AccordionItem key={q.index} value={String(q.index)} className="ink overflow-hidden rounded-xl bg-card shadow-hard-sm">
              <AccordionTrigger className="gap-3 px-4 py-3 text-left hover:no-underline">
                <span className="flex min-w-0 flex-1 flex-wrap items-center gap-2">
                  <span className={cn("ink-2 shrink-0 rounded-full px-2.5 py-0.5 text-sm font-bold", scoreTone(q.score))}>
                    {q.score === null ? "–" : q.score.toFixed(1)}
                  </span>
                  <span className="min-w-0 font-bold">
                    Q{q.index + 1}. <span className="font-medium">{q.question.replace(/\*\*|`/g, "").split("\n")[0].slice(0, 110)}</span>
                  </span>
                </span>
              </AccordionTrigger>
              <AccordionContent className="space-y-4 px-4 pb-4">
                <p className="text-xs font-bold text-muted-foreground">
                  {q.topicTitle} · {q.kind === "coding" ? "Coding" : "Theory"}
                  {q.timedOut ? " · time ran out" : ""}
                </p>
                <div className="space-y-2">
                  <h3 className="text-sm font-bold">Your answers</h3>
                  {q.turns.map((t, i) => (
                    <div key={i} className={cn("rounded-lg px-3 py-2 text-sm", t.role === "veda" ? "border-l-4 border-veda bg-surface" : "ink-2 bg-background")}>
                      <span className="mb-1 block text-xs font-bold">{t.role === "veda" ? "Veda's follow-up" : "You"}</span>
                      <VedaMarkdown text={t.text || "_(no answer)_"} />
                    </div>
                  ))}
                  {q.code ? (
                    <>
                      <VedaMarkdown text={`\`\`\`python\n${q.code}\n\`\`\``} />
                      {q.tests ? <p className="text-sm font-bold">Tests: {q.tests.passed}/{q.tests.total} passed{q.tests.failedVisible.length ? ` · failed: ${q.tests.failedVisible.join(", ")}` : ""}</p> : null}
                    </>
                  ) : null}
                </div>
                {q.strengths.length ? (
                  <ul className="space-y-1">
                    {q.strengths.map((s) => (
                      <li key={s} className="flex gap-2 text-sm">
                        <CheckCircle2 className="mt-0.5 size-4 shrink-0 text-success-text" aria-label="Strength" /> {s}
                      </li>
                    ))}
                  </ul>
                ) : null}
                {q.gaps.length ? (
                  <ul className="space-y-1">
                    {q.gaps.map((g) => (
                      <li key={g} className="flex gap-2 text-sm">
                        <AlertTriangle className="mt-0.5 size-4 shrink-0 text-danger-text" aria-label="Gap" /> {g}
                      </li>
                    ))}
                  </ul>
                ) : null}
                <div className="rounded-xl bg-success-soft/50 p-3">
                  <h3 className="mb-1 text-sm font-bold">Ideal answer</h3>
                  <VedaMarkdown text={q.idealAnswer} />
                </div>
                <Link href={`/learn/${q.unit}/${q.slug}?tab=practice`} className="inline-flex items-center gap-1 text-sm font-bold underline underline-offset-4">
                  Practise this topic <ArrowRight className="size-4" aria-hidden="true" />
                </Link>
              </AccordionContent>
            </AccordionItem>
          ))}
        </Accordion>
      </section>

      {next.length ? (
        <section aria-labelledby="next-h" className="space-y-3">
          <h2 id="next-h" className="text-2xl">
            Practise these next
          </h2>
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
            {next.map((t) => (
              <Link key={t.slug} href={`/learn/${t.unit}/${t.slug}?tab=practice`} className="ink rounded-xl bg-card p-4 shadow-hard-sm transition-transform hover:-translate-y-0.5">
                <p className="text-xs font-bold text-muted-foreground">Unit {t.unit}</p>
                <p className="font-bold">{t.title}</p>
                <p className="mt-1 text-sm text-muted-foreground">{t.subPoints.slice(0, 3).join(" · ")}</p>
              </Link>
            ))}
          </div>
        </section>
      ) : null}
    </div>
  );
}
