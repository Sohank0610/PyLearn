import type { Metadata } from "next";
import { Suspense } from "react";
import { requireUser } from "@/lib/auth";
import { Skeleton } from "@/components/ui/skeleton";
import { VedaPageView } from "@/components/veda/VedaPageView";

export const metadata: Metadata = { title: "Veda", robots: { index: false } };

async function Veda() {
  const user = await requireUser("/veda");
  return <VedaPageView user={user} />;
}

function VedaSkeleton() {
  return (
    <div className="mx-auto w-full max-w-6xl space-y-4" aria-busy="true" aria-label="Loading Veda">
      <Skeleton className="h-10 w-48" />
      <Skeleton className="h-[60vh] w-full rounded-2xl" />
    </div>
  );
}

export default function VedaPage() {
  return (
    <Suspense fallback={<VedaSkeleton />}>
      <Veda />
    </Suspense>
  );
}
