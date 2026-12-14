import type { Metadata } from "next";
import { Suspense } from "react";
import { requireUser } from "@/lib/auth";
import { DashboardSkeleton, DashboardView } from "@/components/dashboard/DashboardView";

export const metadata: Metadata = { title: "Dashboard", robots: { index: false } };

async function Dashboard() {
  const user = await requireUser("/dashboard");
  return <DashboardView user={user} />;
}

export default function DashboardPage() {
  return (
    <Suspense fallback={<DashboardSkeleton />}>
      <Dashboard />
    </Suspense>
  );
}
