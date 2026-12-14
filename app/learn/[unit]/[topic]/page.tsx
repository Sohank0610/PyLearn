import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowLeft, ArrowRight } from "lucide-react";
import { ALL_TOPICS, RUNNABLE_LABEL, formatHours, getTopic, getUnit, nextTopic, prevTopic, topicHref } from "@/lib/syllabus";
import { RUNNABLE_STYLE, UNIT_STYLE } from "@/lib/design";
import { cn } from "@/lib/utils";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { Button } from "@/components/ui/button";

/** Prerender all 27 topic URLs at build time. The 5-tab topic page replaces this placeholder in phase 3. */
export function generateStaticParams() {
  return ALL_TOPICS.map((t) => ({ unit: String(t.unit), topic: t.slug }));
}

export async function generateMetadata(props: PageProps<"/learn/[unit]/[topic]">): Promise<Metadata> {
  const { unit, topic } = await props.params;
  const t = getTopic(unit, topic);
  return t ? { title: t.title, description: `${t.title}: ${t.subPoints.join(", ")}.` } : {};
}

export default async function TopicPlaceholderPage(props: PageProps<"/learn/[unit]/[topic]">) {
  const { unit, topic } = await props.params;
  const t = getTopic(unit, topic);
  const u = getUnit(Number(unit));
  if (!t || !u) notFound();

  const prev = prevTopic(t);
  const next = nextTopic(t);

  return (
    <>
      <Navbar />
      <main id="main" className="mx-auto flex w-full max-w-4xl flex-1 flex-col gap-8 px-4 py-14 sm:px-6">
        <nav aria-label="Breadcrumb" className="text-sm font-medium text-muted-foreground">
          <Link href="/learn" className="underline underline-offset-4">
            Syllabus
          </Link>{" "}
          / Unit {u.roman} / <span className="text-foreground">{t.title}</span>
        </nav>
        <div className="flex flex-wrap gap-2.5 text-xs font-bold">
          <span className={cn("ink-2 rounded-full px-3 py-1", UNIT_STYLE[u.number].bg, UNIT_STYLE[u.number].text)}>
            UNIT {u.roman}
          </span>
          <span className="ink-2 rounded-full bg-surface px-3 py-1">{formatHours(t.hours)}</span>
          <span className={cn("ink-2 rounded-full px-3 py-1", RUNNABLE_STYLE[t.runnable])}>{RUNNABLE_LABEL[t.runnable]}</span>
        </div>
        <h1 className="text-5xl sm:text-6xl">{t.title}</h1>
        <p className="text-lg text-muted-foreground">{t.subPoints.join(" · ")}</p>
        <div className="ink rounded-2xl bg-highlight p-8 text-on-accent shadow-hard-lg">
          <h2 className="text-3xl">Coming in phase 3</h2>
          <p className="mt-2 text-lg">
            Theory, runnable code, practice, interview Q&amp;A and coding questions for this topic arrive with the topic
            page engine.
          </p>
        </div>
        <div className="flex flex-wrap justify-between gap-4">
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
      </main>
      <Footer />
    </>
  );
}
