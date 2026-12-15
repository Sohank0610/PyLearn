import type { Metadata } from "next";
import { Suspense } from "react";
import { requireUser } from "@/lib/auth";
import { getTopicContent } from "@/lib/content/load";
import { ALL_TOPICS } from "@/lib/syllabus";
import { Skeleton } from "@/components/ui/skeleton";
import { InterviewBank, type BankItem } from "@/components/interview/InterviewBank";

export const metadata: Metadata = { title: "Interview bank", robots: { index: false } };

/** Every interview[] question from the 27 topics, read from the content JSON at build time. */
async function loadBank(): Promise<BankItem[]> {
  "use cache";
  const all = await Promise.all(
    ALL_TOPICS.map(async (t) => {
      const c = await getTopicContent(t.unit, t.slug);
      return (c?.interview ?? []).map((qa, i) => ({
        id: `${t.unit}/${t.slug}#${i}`,
        unit: t.unit,
        slug: t.slug,
        topicTitle: t.title,
        index: i,
        level: qa.level,
        q: qa.q,
        a: qa.a,
      }));
    })
  );
  return all.flat();
}

async function Bank() {
  const [user, items] = await Promise.all([requireUser("/interview"), loadBank()]);
  return <InterviewBank user={user} items={items} />;
}

export default function InterviewBankPage() {
  return (
    <Suspense
      fallback={
        <div className="mx-auto w-full max-w-5xl space-y-4" aria-busy="true" aria-label="Loading interview bank">
          <Skeleton className="h-10 w-72" />
          <Skeleton className="h-28 rounded-2xl" />
          <Skeleton className="h-40 rounded-2xl" />
          <Skeleton className="h-40 rounded-2xl" />
        </div>
      }
    >
      <Bank />
    </Suspense>
  );
}
