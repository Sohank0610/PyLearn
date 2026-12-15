"use client";

import { Suspense } from "react";
import { useUser } from "@/components/auth/UserProvider";
import { useProgress } from "@/lib/progress";

export function Ring({ percent, size = 56 }: { percent: number | null; size?: number }) {
  const r = 22;
  const c = 2 * Math.PI * r;
  const p = percent ?? 0;
  return (
    <span
      className="relative inline-flex shrink-0 items-center justify-center"
      style={{ width: size, height: size }}
      role="img"
      aria-label={percent === null ? "Topic progress loading" : `Topic progress ${p}%`}
    >
      <svg viewBox="0 0 56 56" className="absolute inset-0 -rotate-90" aria-hidden="true">
        <circle cx="28" cy="28" r={r} fill="none" strokeWidth="7" className="stroke-surface" />
        <circle cx="28" cy="28" r={r} fill="none" strokeWidth="7" className="stroke-outline" strokeOpacity="0.15" />
        <circle
          cx="28"
          cy="28"
          r={r}
          fill="none"
          strokeWidth="7"
          strokeLinecap="round"
          className="stroke-teal transition-[stroke-dashoffset] duration-500"
          strokeDasharray={c}
          strokeDashoffset={c - (c * p) / 100}
        />
      </svg>
      <span className="text-xs font-bold">{percent === null ? "…" : `${p}%`}</span>
    </span>
  );
}

function LiveRing({ unit, slug }: { unit: number; slug: string }) {
  const user = useUser();
  const { progress, topicPercent } = useProgress(user?.email ?? "anonymous");
  return <Ring percent={progress ? topicPercent(unit, slug) : null} />;
}

export function TopicProgressRing({ unit, slug }: { unit: number; slug: string }) {
  return (
    <Suspense fallback={<Ring percent={null} />}>
      <LiveRing unit={unit} slug={slug} />
    </Suspense>
  );
}
