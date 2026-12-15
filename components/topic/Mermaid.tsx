"use client";

import { useEffect, useId, useRef, useState } from "react";
import { useTheme } from "next-themes";
import { Skeleton } from "@/components/ui/skeleton";

/**
 * Mermaid diagram rendered in the browser. Mermaid (with its ELK layout engine) is ~650 KB gzipped, so it
 * loads only when a diagram scrolls into view, never with the rest of the page.
 */
export function Mermaid({ chart, label }: { chart: string; label: string }) {
  const ref = useRef<HTMLDivElement>(null);
  const figRef = useRef<HTMLElement>(null);
  const [near, setNear] = useState(false);
  const [state, setState] = useState<"loading" | "ready" | "error">("loading");
  const { resolvedTheme } = useTheme();
  const id = `mmd-${useId().replace(/[^a-zA-Z0-9]/g, "")}`;

  useEffect(() => {
    const el = figRef.current;
    if (!el || near) return;
    const io = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) setNear(true);
      },
      { rootMargin: "0px" }
    );
    io.observe(el);
    return () => io.disconnect();
  }, [near]);

  useEffect(() => {
    if (!near) return;
    let cancelled = false;
    (async () => {
      const mermaid = (await import("mermaid")).default;
      const css = getComputedStyle(document.documentElement);
      const v = (n: string) => css.getPropertyValue(n).trim();
      mermaid.initialize({
        startOnLoad: false,
        securityLevel: "strict",
        theme: "base",
        fontFamily: "inherit",
        themeVariables: {
          primaryColor: v("--highlight"),
          primaryTextColor: v("--on-accent"),
          primaryBorderColor: v("--outline"),
          lineColor: v("--foreground"),
          secondaryColor: v("--teal"),
          tertiaryColor: v("--surface"),
          background: v("--card"),
          mainBkg: v("--highlight"),
          nodeBorder: v("--outline"),
          textColor: v("--foreground"),
          edgeLabelBackground: v("--card"),
        },
      });
      const { svg } = await mermaid.render(`${id}-${resolvedTheme ?? "light"}`, chart);
      if (cancelled || !ref.current) return;
      ref.current.innerHTML = svg;
      setState("ready");
    })().catch(() => {
      if (!cancelled) setState("error");
    });
    return () => {
      cancelled = true;
    };
  }, [near, chart, id, resolvedTheme]);

  return (
    <figure ref={figRef} className="ink-2 rounded-xl bg-card p-4">
      {state === "loading" ? <Skeleton className="h-48 w-full" /> : null}
      {state === "error" ? <pre className="overflow-x-auto font-mono text-xs">{chart}</pre> : null}
      <div ref={ref} role="img" aria-label={label} className="flex justify-center [&_svg]:h-auto [&_svg]:max-w-full" />
      <figcaption className="sr-only">{label}</figcaption>
    </figure>
  );
}
