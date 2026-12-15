"use client";

import Link from "next/link";
import { useRef, useState, type ReactNode } from "react";
import { Check, Copy, Mic } from "lucide-react";
import { toast } from "sonner";
import type { InterviewQA } from "@/lib/content/schema";
import { useStore, writeStore } from "@/lib/localStore";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { extraKey, useTopic } from "./TopicContext";

type Level = InterviewQA["level"] | "all";
const LEVELS: Level[] = ["all", "basic", "intermediate", "advanced"];
const LEVEL_STYLE: Record<InterviewQA["level"], string> = {
  basic: "bg-teal text-on-accent",
  intermediate: "bg-highlight text-on-accent",
  advanced: "bg-primary text-on-accent",
};

const emptyKnew = (): number[] => [];
const isNumberArray = (v: unknown): v is number[] => Array.isArray(v) && v.every((n) => typeof n === "number");

export function InterviewTab({ items, answers }: { items: InterviewQA[]; answers: ReactNode[] }) {
  const { unit, slug, email, actions } = useTopic();
  const [level, setLevel] = useState<Level>("all");
  const key = extraKey(email, `knew:${unit}/${slug}`);
  const knew = useStore(key, emptyKnew, isNumberArray);
  const opened = useRef(new Set<number>());

  const counts = Object.fromEntries(LEVELS.map((l) => [l, l === "all" ? items.length : items.filter((i) => i.level === l).length]));
  const visible = items.map((qa, i) => ({ qa, i })).filter(({ qa }) => level === "all" || qa.level === level);

  const toggleKnew = (i: number) => {
    const cur = knew ?? [];
    writeStore(key, cur.includes(i) ? cur.filter((n) => n !== i) : [...cur, i].sort((a, b) => a - b));
  };

  const copy = async (qa: InterviewQA) => {
    try {
      await navigator.clipboard.writeText(`Q: ${qa.q}\n\nA: ${qa.a}`);
      toast.success("Question and answer copied");
    } catch {
      toast.error("Couldn't copy to the clipboard.");
    }
  };

  const onOpen = (values: string[]) => {
    for (const v of values) {
      const i = Number(v);
      if (!opened.current.has(i)) {
        opened.current.add(i);
        actions.recordInterviewViewed(unit, slug);
      }
    }
  };

  return (
    <div className="mx-auto max-w-3xl space-y-5">
      <div className="ink flex flex-col gap-3 rounded-2xl bg-veda p-5 text-veda-foreground shadow-hard sm:flex-row sm:items-center sm:justify-between">
        <div>
          <p className="text-lg font-bold">Ready for the real thing?</p>
          <p className="text-sm">Veda asks you questions on this topic and scores each answer.</p>
        </div>
        <Button asChild variant="ink" className="shrink-0">
          <Link href={`/veda/interview?scope=topic&unit=${unit}&topic=${slug}`}>
            <Mic aria-hidden="true" /> Mock interview on this topic
          </Link>
        </Button>
      </div>

      <div role="group" aria-label="Filter by level" className="flex flex-wrap gap-2">
        {LEVELS.map((l) => (
          <Button
            key={l}
            type="button"
            size="xs"
            variant={level === l ? "highlight" : "secondary"}
            aria-pressed={level === l}
            onClick={() => setLevel(l)}
            className="capitalize"
          >
            {l} <span className="ink-2 rounded-full bg-card px-1.5 text-xs text-foreground">{counts[l]}</span>
          </Button>
        ))}
      </div>

      <Accordion type="multiple" className="space-y-3" onValueChange={onOpen}>
        {visible.map(({ qa, i }) => {
          const known = !!knew?.includes(i);
          return (
            <AccordionItem key={i} value={String(i)} className="ink rounded-xl bg-card px-4 shadow-hard-sm last:border-b-3">
              <AccordionTrigger className="gap-3 py-4 text-base font-bold hover:no-underline">
                <span className="flex min-w-0 flex-1 items-start gap-3">
                  <span className={cn("ink-2 mt-0.5 shrink-0 rounded-full px-2 text-xs font-bold capitalize", LEVEL_STYLE[qa.level])}>
                    {qa.level}
                  </span>
                  <span className="min-w-0">{qa.q}</span>
                  {known ? <Check className="mt-0.5 size-4 shrink-0 text-success-text" aria-label="You knew this" /> : null}
                </span>
              </AccordionTrigger>
              <AccordionContent className="pb-4 text-base">
                {answers[i]}
                <div className="mt-4 flex flex-wrap gap-2">
                  <Button type="button" size="xs" variant="secondary" onClick={() => copy(qa)}>
                    <Copy aria-hidden="true" /> Copy Q&amp;A
                  </Button>
                  <Button
                    type="button"
                    size="xs"
                    variant={known ? "teal" : "secondary"}
                    aria-pressed={known}
                    onClick={() => toggleKnew(i)}
                    disabled={knew === null}
                  >
                    <Check aria-hidden="true" /> I knew this
                  </Button>
                </div>
              </AccordionContent>
            </AccordionItem>
          );
        })}
      </Accordion>
    </div>
  );
}
