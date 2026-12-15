"use client";

import { useEffect } from "react";
import Link from "next/link";
import { RefreshCw, TriangleAlert } from "lucide-react";
import { Button } from "@/components/ui/button";

/** Shared body for error.tsx boundaries: "Something broke. Try again / Go to dashboard". */
export function RouteError({ error, reset, home = "/dashboard", homeLabel = "Go to dashboard" }: { error: Error & { digest?: string }; reset: () => void; home?: string; homeLabel?: string }) {
  useEffect(() => {
    console.error(error.digest ? `[route error] ${error.digest}` : error);
  }, [error]);
  return (
    <div role="alert" className="ink mx-auto my-12 max-w-xl space-y-4 rounded-2xl bg-card p-6 text-center shadow-hard">
      <TriangleAlert className="mx-auto size-10 text-danger-text" aria-hidden="true" />
      <h1 className="text-3xl">Something broke.</h1>
      <p className="text-muted-foreground">This part of the page hit an error. Your progress is safe. Try again, or head back.</p>
      {error.digest ? <p className="font-mono text-xs text-muted-foreground">Error id: {error.digest}</p> : null}
      <div className="flex flex-wrap justify-center gap-2">
        <Button type="button" onClick={reset}>
          <RefreshCw aria-hidden="true" /> Try again
        </Button>
        <Button asChild variant="secondary">
          <Link href={home}>{homeLabel}</Link>
        </Button>
      </div>
    </div>
  );
}
