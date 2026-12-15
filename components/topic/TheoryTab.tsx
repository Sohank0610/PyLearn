"use client";

import { useEffect, useRef, type ReactNode } from "react";
import { CheckCircle2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import { topicKey } from "@/lib/progress";
import { useTopic } from "./TopicContext";

/**
 * Wraps the server-rendered theory. Counts as read when the reader scrolls past 80% of it,
 * or clicks "Mark as read". Shows an "On this page" contents list at >= 1280px.
 */
export function TheoryTab({ children, toc }: { children: ReactNode; toc: { id: string; heading: string }[] }) {
  const { unit, slug, progress, actions } = useTopic();
  const read = !!progress?.topics[topicKey(unit, slug)]?.theoryRead;
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (read || !progress) return;
    let frame = 0;
    const check = () => {
      frame = 0;
      const el = ref.current;
      if (!el || el.offsetParent === null) return;
      const rect = el.getBoundingClientRect();
      if (rect.top + rect.height * 0.8 <= window.innerHeight) actions.markTheoryRead(unit, slug);
    };
    const onScroll = () => {
      if (!frame) frame = requestAnimationFrame(check);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => {
      window.removeEventListener("scroll", onScroll);
      if (frame) cancelAnimationFrame(frame);
    };
  }, [read, progress, actions, unit, slug]);

  return (
    <div className="grid gap-8 xl:grid-cols-[minmax(0,1fr)_220px]">
      <div ref={ref} className="min-w-0 space-y-8">
        {children}
        <div className="flex flex-wrap items-center gap-3" aria-live="polite">
          {read ? (
            <p className="ink-2 inline-flex items-center gap-2 rounded-full bg-success-soft px-3 py-1 text-sm font-bold text-success-text">
              <CheckCircle2 className="size-4" aria-hidden="true" /> Theory read
            </p>
          ) : (
            <Button type="button" variant="teal" onClick={() => actions.markTheoryRead(unit, slug)} disabled={!progress}>
              <CheckCircle2 aria-hidden="true" /> Mark as read
            </Button>
          )}
        </div>
      </div>
      <nav aria-label="On this page" className="hidden xl:block">
        <div className="ink-2 sticky top-24 rounded-xl bg-card p-4">
          <p className="text-xs font-bold tracking-wide uppercase">On this page</p>
          <ul className="mt-2 space-y-1.5 text-sm">
            {toc.map((t) => (
              <li key={t.id}>
                <a href={`#${t.id}`} className="underline-offset-4 hover:underline">
                  {t.heading}
                </a>
              </li>
            ))}
          </ul>
        </div>
      </nav>
    </div>
  );
}
