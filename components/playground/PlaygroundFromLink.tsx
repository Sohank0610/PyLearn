"use client";

import type { ReactNode } from "react";
import { useSearchParams } from "next/navigation";
import { decodePlaygroundCode } from "@/lib/veda/client";
import { CodeRunner } from "@/components/code/CodeRunner";

/** Opens code sent from Veda (?code=<base64>) in a runner. The full Playground arrives in phase 8. */
export function PlaygroundFromLink({ children }: { children: ReactNode }) {
  const code = decodePlaygroundCode(useSearchParams().get("code"));
  if (!code) return <>{children}</>;
  return (
    <div className="mx-auto w-full max-w-4xl space-y-4">
      <h1 className="text-4xl">Playground</h1>
      <p className="text-muted-foreground">Code from Veda. Edit it and press Run (Ctrl/Cmd+Enter). The full Playground arrives in phase 8.</p>
      <CodeRunner code={code.slice(0, 6000)} title="Playground" />
    </div>
  );
}
