"use client";

import { RouteError } from "@/components/layout/RouteError";

export default function RootError({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <main id="main" className="flex-1 px-4">
      <RouteError error={error} reset={reset} home="/" homeLabel="Go home" />
    </main>
  );
}
