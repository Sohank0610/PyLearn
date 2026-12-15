"use client";

import { useSearchParams } from "next/navigation";
import { useEffect, useMemo, useState, type ReactNode } from "react";
import { BookOpen, Code2, ListChecks, MessagesSquare, Puzzle } from "lucide-react";
import type { CodingProblem, Example, InterviewQA, PracticeQuestion } from "@/lib/content/schema";
import { createProgressActions, useProgress } from "@/lib/progress";
import { useSettings } from "@/lib/settings";
import { prefetchPython } from "@/lib/pyodide/runner";
import { cn } from "@/lib/utils";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Skeleton } from "@/components/ui/skeleton";
import { useUser } from "@/components/auth/UserProvider";
import { TopicContext, type TopicCtx } from "./TopicContext";
import { TheoryTab } from "./TheoryTab";
import { CodeTab } from "./CodeTab";
import { PracticeTab } from "./PracticeTab";
import { InterviewTab } from "./InterviewTab";
import { CodingTab } from "./CodingTab";

export const TABS = [
  { id: "theory", label: "Theory", icon: BookOpen },
  { id: "code", label: "Code", icon: Code2 },
  { id: "practice", label: "Practice", icon: ListChecks },
  { id: "interview", label: "Interview Q&A", icon: MessagesSquare },
  { id: "coding", label: "Coding Questions", icon: Puzzle },
] as const;
export type TabId = (typeof TABS)[number]["id"];
const isTab = (v: string | null): v is TabId => TABS.some((t) => t.id === v);

export type TopicViewProps = {
  unit: number;
  slug: string;
  title: string;
  tkinter: boolean;
  programFile?: string;
  examples: Example[];
  practice: PracticeQuestion[];
  interview: InterviewQA[];
  coding: CodingProblem[];
  /** server-rendered pieces */
  theory: ReactNode;
  toc: { id: string; heading: string }[];
  practiceCode: (ReactNode | null)[];
  interviewAnswers: ReactNode[];
  codingStatements: ReactNode[];
};

export function TopicViewSkeleton() {
  return (
    <div className="space-y-6" aria-busy="true" aria-label="Loading topic">
      <div className="flex gap-2 overflow-hidden">
        {TABS.map((t) => (
          <Skeleton key={t.id} className="h-11 w-32 shrink-0 rounded-lg" />
        ))}
      </div>
      <Skeleton className="h-8 w-2/3" />
      <Skeleton className="h-40 w-full rounded-2xl" />
      <Skeleton className="h-64 w-full rounded-2xl" />
    </div>
  );
}

export function TopicView(props: TopicViewProps) {
  const { unit, slug, title } = props;
  const user = useUser();
  const email = user?.email ?? "anonymous";
  const searchParams = useSearchParams();
  const initial = searchParams.get("tab");
  const [tab, setTab] = useState<TabId>(isTab(initial) ? initial : "theory");
  const [visited, setVisited] = useState<Set<TabId>>(() => new Set([isTab(initial) ? initial : "theory"]));
  const { progress } = useProgress(email);
  const { settings } = useSettings(email);

  const actions = useMemo(() => createProgressActions(email), [email]);

  // record the visit once per topic page view
  useEffect(() => {
    actions.recordVisit(unit, slug);
  }, [actions, unit, slug]);

  const change = (v: string) => {
    if (!isTab(v)) return;
    setTab(v);
    setVisited((s) => (s.has(v) ? s : new Set(s).add(v)));
    const url = new URL(window.location.href);
    url.searchParams.set("tab", v);
    window.history.replaceState(window.history.state, "", url);
  };

  const ctx: TopicCtx = { unit, slug, title, email, progress, actions, fontSize: settings?.codeFontSize ?? 14 };

  return (
    <TopicContext value={ctx}>
      <Tabs value={tab} onValueChange={change} className="gap-6">
        <div className="-mx-4 overflow-x-auto px-4 pb-2 sm:mx-0 sm:px-0">
          <TabsList variant="line" className="h-auto w-max gap-2 p-0" aria-label="Topic sections">
            {TABS.map((t) => (
              <TabsTrigger
                key={t.id}
                value={t.id}
                onPointerEnter={t.id === "code" || t.id === "coding" ? prefetchPython : undefined}
                onFocus={t.id === "code" || t.id === "coding" ? prefetchPython : undefined}
                className={cn(
                  "ink h-11 flex-none rounded-lg bg-card px-4 text-sm font-bold text-foreground shadow-hard-sm after:hidden",
                  "data-active:bg-highlight data-active:text-on-accent dark:data-active:bg-highlight dark:data-active:text-on-accent"
                )}
              >
                <t.icon aria-hidden="true" /> {t.label}
              </TabsTrigger>
            ))}
          </TabsList>
        </div>

        <TabsContent value="theory" forceMount className="data-[state=inactive]:hidden">
          {visited.has("theory") ? <TheoryTab toc={props.toc}>{props.theory}</TheoryTab> : null}
        </TabsContent>
        <TabsContent value="code" forceMount className="data-[state=inactive]:hidden">
          {visited.has("code") ? <CodeTab examples={props.examples} tkinter={props.tkinter} programFile={props.programFile} /> : null}
        </TabsContent>
        <TabsContent value="practice" forceMount className="text-base data-[state=inactive]:hidden">
          {visited.has("practice") ? <PracticeTab questions={props.practice} codeNodes={props.practiceCode} /> : null}
        </TabsContent>
        <TabsContent value="interview" forceMount className="data-[state=inactive]:hidden">
          {visited.has("interview") ? <InterviewTab items={props.interview} answers={props.interviewAnswers} /> : null}
        </TabsContent>
        <TabsContent value="coding" forceMount className="text-base data-[state=inactive]:hidden">
          {visited.has("coding") ? <CodingTab problems={props.coding} statements={props.codingStatements} /> : null}
        </TabsContent>
      </Tabs>
    </TopicContext>
  );
}
