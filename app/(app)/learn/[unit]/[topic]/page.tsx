import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { Suspense } from "react";
import { AlertTriangle, ArrowLeft, ArrowRight, CheckSquare, ChevronRight, Clock } from "lucide-react";
import {
  ALL_TOPICS,
  RUNNABLE_LABEL,
  formatHours,
  getTopic,
  getUnit,
  nextTopic,
  prevTopic,
  programPath,
  topicHref,
} from "@/lib/syllabus";
import { RUNNABLE_STYLE, UNIT_STYLE } from "@/lib/design";
import { getTopicContent } from "@/lib/content/load";
import type { TopicContent } from "@/lib/content/schema";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";
import { CodeBlock, Markdown } from "@/components/topic/Markdown";
import { Mermaid } from "@/components/topic/Mermaid";
import { TopicProgressRing } from "@/components/topic/ProgressRing";
import { TopicView, TopicViewSkeleton } from "@/components/topic/TopicView";
import { VedaFab } from "@/components/veda/VedaFab";

/**
 * All 27 topics are prerendered. Every content JSON is validated here, outside Suspense, so an invalid
 * file fails `next build` with its path and field (an error inside a Suspense boundary would not).
 */
export async function generateStaticParams() {
  await Promise.all(ALL_TOPICS.map((t) => getTopicContent(t.unit, t.slug)));
  return ALL_TOPICS.map((t) => ({ unit: String(t.unit), topic: t.slug }));
}

export async function generateMetadata(props: PageProps<"/learn/[unit]/[topic]">): Promise<Metadata> {
  const { unit, topic } = await props.params;
  const t = getTopic(unit, topic);
  return t ? { title: t.title, description: `${t.title}: ${t.subPoints.join(", ")}.` } : {};
}

const anchor = (s: string) =>
  s
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");

/** Theory, rendered on the server: markdown, Shiki syntax boxes, Mermaid diagrams, key points, mistakes. */
function Theory({ theory }: { theory: TopicContent["theory"] }) {
  return (
    <>
      <Markdown className="text-lg">{theory.intro}</Markdown>
      {theory.sections.map((s) => (
        <section key={s.heading} id={anchor(s.heading)} aria-labelledby={`${anchor(s.heading)}-h`} className="scroll-mt-24 space-y-4">
          <h2 id={`${anchor(s.heading)}-h`} className="text-3xl">
            {s.heading}
          </h2>
          <Markdown>{s.body}</Markdown>
          {s.code ? (
            <div className="ink overflow-hidden rounded-xl bg-code-bg shadow-hard">
              <p className="border-b-2 border-code-comment/40 px-4 py-2 text-xs font-bold tracking-wide text-code-number uppercase">Syntax</p>
              <CodeBlock code={s.code} label={`${s.heading} syntax`} />
            </div>
          ) : null}
          {s.diagram ? <Mermaid chart={s.diagram} label={`Flow diagram: ${s.heading}`} /> : null}
        </section>
      ))}
      <section id="key-points" aria-labelledby="key-points-h" className="ink scroll-mt-24 rounded-2xl bg-card p-5 shadow-hard">
        <h2 id="key-points-h" className="flex items-center gap-2 text-2xl">
          <CheckSquare className="size-6 text-teal" aria-hidden="true" /> Key points
        </h2>
        <ul className="mt-3 space-y-2">
          {theory.keyPoints.map((k) => (
            <li key={k} className="flex gap-2.5">
              <span className="ink-2 mt-1 flex size-5 shrink-0 items-center justify-center rounded bg-teal text-xs font-bold text-on-accent" aria-hidden="true">
                ✓
              </span>
              <Markdown className="min-w-0">{k}</Markdown>
            </li>
          ))}
        </ul>
      </section>
      {theory.commonMistakes.length ? (
        <section id="common-mistakes" aria-labelledby="mistakes-h" className="ink scroll-mt-24 rounded-2xl bg-warning-soft p-5 shadow-hard">
          <h2 id="mistakes-h" className="flex items-center gap-2 text-2xl">
            <AlertTriangle className="size-6" aria-hidden="true" /> Common mistakes
          </h2>
          <ul className="mt-3 list-disc space-y-2 pl-5">
            {theory.commonMistakes.map((m) => (
              <li key={m}>
                <Markdown>{m}</Markdown>
              </li>
            ))}
          </ul>
        </section>
      ) : null}
    </>
  );
}

/** The route params are read inside Suspense, as Cache Components requires; all 27 still prerender. */
export default function TopicPage(props: PageProps<"/learn/[unit]/[topic]">) {
  return (
    <Suspense fallback={<TopicPageSkeleton />}>
      <TopicBody params={props.params} />
    </Suspense>
  );
}

function TopicPageSkeleton() {
  return (
    <div className="mx-auto w-full max-w-6xl space-y-8">
      <div className="space-y-3">
        <div className="h-5 w-48 animate-pulse rounded bg-surface" />
        <div className="h-12 w-2/3 animate-pulse rounded bg-surface" />
      </div>
      <TopicViewSkeleton />
    </div>
  );
}

async function TopicBody({ params }: { params: PageProps<"/learn/[unit]/[topic]">["params"] }) {
  const { unit, topic } = await params;
  const t = getTopic(unit, topic);
  const u = getUnit(Number(unit));
  if (!t || !u) notFound();

  const content = await getTopicContent(t.unit, t.slug);
  const prev = prevTopic(t);
  const next = nextTopic(t);
  const tkinter = t.unit === 4 && t.runnable === "none";

  return (
    <div className="mx-auto w-full max-w-6xl space-y-8">
      {/* header */}
      <header className="space-y-4">
        <nav aria-label="Breadcrumb">
          <ol className="flex flex-wrap items-center gap-1 text-sm font-medium text-muted-foreground">
            <li>
              <Link href="/learn" className="underline underline-offset-4">
                Learn
              </Link>
            </li>
            <ChevronRight className="size-4" aria-hidden="true" />
            <li>
              <Link href={`/learn#unit-${u.number}`} className="underline underline-offset-4">
                Unit {u.roman}
              </Link>
            </li>
            <ChevronRight className="size-4" aria-hidden="true" />
            <li aria-current="page" className="text-foreground">
              {t.title}
            </li>
          </ol>
        </nav>
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div className="min-w-0 space-y-3">
            <div className="flex flex-wrap gap-2 text-xs font-bold">
              <span className={cn("ink-2 rounded-full px-3 py-1", UNIT_STYLE[u.number].bg, UNIT_STYLE[u.number].text)}>UNIT {u.roman}</span>
              <span className="ink-2 inline-flex items-center gap-1 rounded-full bg-surface px-3 py-1">
                <Clock className="size-3.5" aria-hidden="true" /> {formatHours(t.hours)}
              </span>
              <span className={cn("ink-2 rounded-full px-3 py-1", RUNNABLE_STYLE[t.runnable])}>{RUNNABLE_LABEL[t.runnable]}</span>
            </div>
            <h1 className="text-4xl sm:text-5xl">{t.title}</h1>
            <p className="text-muted-foreground">{t.subPoints.join(" · ")}</p>
          </div>
          <div className="flex items-center gap-3">
            <TopicProgressRing unit={t.unit} slug={t.slug} />
            <div className="flex gap-2">
              {prev ? (
                <Button asChild variant="secondary" size="icon" title={`Previous: ${prev.title}`}>
                  <Link href={topicHref(prev)} aria-label={`Previous topic: ${prev.title}`}>
                    <ArrowLeft aria-hidden="true" />
                  </Link>
                </Button>
              ) : null}
              {next ? (
                <Button asChild variant="secondary" size="icon" title={`Next: ${next.title}`}>
                  <Link href={topicHref(next)} aria-label={`Next topic: ${next.title}`}>
                    <ArrowRight aria-hidden="true" />
                  </Link>
                </Button>
              ) : null}
            </div>
          </div>
        </div>
      </header>

      {content ? (
        <Suspense fallback={<TopicViewSkeleton />}>
          <TopicView
            unit={t.unit}
            slug={t.slug}
            title={t.title}
            tkinter={tkinter}
            programFile={`/programs/${programPath(t)}`}
            examples={content.examples}
            practice={content.practice}
            interview={content.interview}
            coding={content.coding}
            theory={<Theory theory={content.theory} />}
            toc={[
              ...content.theory.sections.map((s) => ({ id: anchor(s.heading), heading: s.heading })),
              { id: "key-points", heading: "Key points" },
              ...(content.theory.commonMistakes.length ? [{ id: "common-mistakes", heading: "Common mistakes" }] : []),
            ]}
            practiceCode={content.practice.map((p) => (p.code ? <CodeBlock key={p.q} code={p.code} label="Question code" /> : null))}
            interviewAnswers={content.interview.map((q) => (
              <Markdown key={q.q}>{q.a}</Markdown>
            ))}
            codingStatements={content.coding.map((c) => (
              <Markdown key={c.id}>{c.statement}</Markdown>
            ))}
          />
        </Suspense>
      ) : (
        <div className="ink rounded-2xl bg-highlight p-8 text-on-accent shadow-hard-lg">
          <h2 className="text-3xl">Content coming soon</h2>
          <p className="mt-2 text-lg">
            Theory, runnable code, practice, interview Q&amp;A and coding questions for <b>{t.title}</b> are being written. Try{" "}
            <Link href="/learn/1/looping" className="font-bold underline underline-offset-4">
              Looping
            </Link>{" "}
            to see a finished topic.
          </p>
        </div>
      )}

      <div className="flex flex-wrap justify-between gap-4 border-t-3 border-outline pt-6">
        {prev ? (
          <Button asChild variant="secondary">
            <Link href={topicHref(prev)}>
              <ArrowLeft aria-hidden="true" /> {prev.title}
            </Link>
          </Button>
        ) : (
          <span />
        )}
        {next ? (
          <Button asChild variant="secondary">
            <Link href={topicHref(next)}>
              {next.title} <ArrowRight aria-hidden="true" />
            </Link>
          </Button>
        ) : null}
      </div>

      <VedaFab topic={{ unit: t.unit, slug: t.slug, title: t.title }} />
    </div>
  );
}
