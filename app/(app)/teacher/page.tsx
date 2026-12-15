import type { Metadata } from "next";
import { Suspense } from "react";
import { requireRole } from "@/lib/auth";
import { userLimit } from "@/lib/veda/rateLimit";
import { usageSnapshot } from "@/lib/veda/usage";
import { Skeleton } from "@/components/ui/skeleton";
import { TeacherView, type UsageInfo } from "@/components/teacher/TeacherView";

export const metadata: Metadata = { title: "Teacher view", robots: { index: false } };

/** Teacher and admin only (proxy.ts checks first; this re-checks on the server). Admins also get Veda usage. */
async function Teacher() {
  const user = await requireRole("teacher", "/teacher");
  const usage: UsageInfo | null =
    user.role === "admin"
      ? {
          ...usageSnapshot(),
          settings: {
            perUserPerHour: userLimit(),
            perIpPerHour: 60,
            interviewsPerDay: 10,
            modelMain: process.env.VEDA_MODEL_MAIN || "claude-sonnet-5-5",
            modelFast: process.env.VEDA_MODEL_FAST || "claude-haiku-5-5",
            live: !!process.env.ANTHROPIC_API_KEY,
          },
        }
      : null;
  return <TeacherView user={user} usage={usage} />;
}

export default function TeacherPage() {
  return (
    <Suspense
      fallback={
        <div className="mx-auto w-full max-w-7xl space-y-4" aria-busy="true" aria-label="Loading teacher view">
          <Skeleton className="h-10 w-72" />
          <Skeleton className="h-28 rounded-2xl" />
          <Skeleton className="h-96 rounded-2xl" />
        </div>
      }
    >
      <Teacher />
    </Suspense>
  );
}
