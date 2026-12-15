import type { Metadata } from "next";
import { Suspense } from "react";
import { requireUser } from "@/lib/auth";
import { Skeleton } from "@/components/ui/skeleton";
import { InterviewSetup } from "@/components/interview/InterviewSetup";

export const metadata: Metadata = { title: "Mock interview", robots: { index: false } };

async function Setup() {
  const user = await requireUser("/veda/interview");
  return <InterviewSetup user={user} />;
}

export default function MockInterviewPage() {
  return (
    <Suspense
      fallback={
        <div className="mx-auto w-full max-w-6xl space-y-4" aria-busy="true" aria-label="Loading">
          <Skeleton className="h-10 w-64" />
          <Skeleton className="h-[60vh] rounded-2xl" />
        </div>
      }
    >
      <Setup />
    </Suspense>
  );
}
