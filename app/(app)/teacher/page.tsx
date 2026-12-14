import type { Metadata } from "next";
import { Suspense } from "react";
import { requireRole } from "@/lib/auth";
import { ComingSoon } from "@/components/layout/ComingSoon";
import { Skeleton } from "@/components/ui/skeleton";

export const metadata: Metadata = { title: "Teacher view", robots: { index: false } };

/** Teacher and admin only (proxy.ts checks first; this re-checks on the server). */
async function Teacher() {
  const user = await requireRole("teacher", "/teacher");
  return (
    <ComingSoon
      phase={8}
      title="Class progress (demo data)"
      body={`Hi ${user.name}. The class heatmap, student table and Veda usage stats for admins arrive in phase 8.`}
    />
  );
}

export default function TeacherPage() {
  return (
    <Suspense fallback={<Skeleton className="mx-auto h-64 max-w-3xl rounded-2xl" />}>
      <Teacher />
    </Suspense>
  );
}
