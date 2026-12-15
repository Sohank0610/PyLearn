import type { Metadata } from "next";
import { Suspense } from "react";
import { requireUser } from "@/lib/auth";
import { Skeleton } from "@/components/ui/skeleton";
import { PlaygroundView } from "@/components/playground/PlaygroundView";
import { VedaFab } from "@/components/veda/VedaFab";

export const metadata: Metadata = { title: "Playground", robots: { index: false } };

async function Playground() {
  const user = await requireUser("/playground");
  return (
    <>
      <PlaygroundView user={user} />
      <VedaFab topic={null} />
    </>
  );
}

export default function PlaygroundPage() {
  return (
    <Suspense
      fallback={
        <div className="mx-auto w-full max-w-7xl space-y-4" aria-busy="true" aria-label="Loading playground">
          <Skeleton className="h-10 w-48" />
          <Skeleton className="h-14 rounded-xl" />
          <Skeleton className="h-[520px] rounded-xl" />
        </div>
      }
    >
      <Playground />
    </Suspense>
  );
}
