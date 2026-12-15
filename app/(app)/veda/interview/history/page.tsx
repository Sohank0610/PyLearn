import type { Metadata } from "next";
import { Suspense } from "react";
import { requireUser } from "@/lib/auth";
import { Skeleton } from "@/components/ui/skeleton";
import { InterviewHistory } from "@/components/interview/InterviewHistory";

export const metadata: Metadata = { title: "Interview history", robots: { index: false } };

async function History() {
  const user = await requireUser("/veda/interview/history");
  return <InterviewHistory user={user} />;
}

export default function HistoryPage() {
  return (
    <Suspense fallback={<Skeleton className="mx-auto h-[50vh] w-full max-w-5xl rounded-2xl" />}>
      <History />
    </Suspense>
  );
}
