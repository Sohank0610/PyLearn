import Link from "next/link";
import { RUNNABLE_LABEL, formatHours, topicHref, type Topic } from "@/lib/syllabus";
import { RUNNABLE_STYLE, UNIT_STYLE } from "@/lib/design";
import { cn } from "@/lib/utils";

/** Progress ring placeholder: real progress arrives with the progress store in phase 2. */
function ProgressRing({ percent = 0 }: { percent?: number }) {
  const r = 14;
  const c = 2 * Math.PI * r;
  return (
    <svg viewBox="0 0 36 36" className="size-9 -rotate-90" role="img" aria-label={`${percent}% complete`}>
      <circle cx="18" cy="18" r={r} className="fill-surface stroke-outline" strokeWidth="3" />
      <circle
        cx="18"
        cy="18"
        r={r}
        fill="none"
        className="stroke-teal"
        strokeWidth="5"
        strokeDasharray={`${(percent / 100) * c} ${c}`}
      />
    </svg>
  );
}

export function TopicCard({ topic }: { topic: Topic }) {
  const extra = topic.subPoints.length - 3;
  return (
    <Link
      href={topicHref(topic)}
      className={cn(
        "ink press flex h-full flex-col gap-3 rounded-2xl border-t-[10px] bg-card p-5 text-foreground shadow-hard-lg",
        UNIT_STYLE[topic.unit].borderTop
      )}
    >
      <div className="flex items-center justify-between text-sm">
        <span className="font-mono font-bold">#{topic.order}</span>
        <span className="font-medium text-muted-foreground">{formatHours(topic.hours)}</span>
      </div>
      <h3 className="text-xl leading-snug font-bold">{topic.title}</h3>
      <ul className="flex flex-wrap gap-1.5" aria-label="Sub-points">
        {topic.subPoints.slice(0, 3).map((s) => (
          <li key={s} className="ink-2 rounded-full bg-muted px-2.5 py-0.5 text-xs font-medium">
            {s}
          </li>
        ))}
        {extra > 0 ? <li className="ink-2 rounded-full bg-surface px-2.5 py-0.5 text-xs font-bold">+{extra}</li> : null}
      </ul>
      <div className="mt-auto flex items-center justify-between pt-1">
        <span className={cn("ink-2 rounded-full px-2.5 py-0.5 text-xs font-bold", RUNNABLE_STYLE[topic.runnable])}>
          {RUNNABLE_LABEL[topic.runnable]}
        </span>
        <ProgressRing />
      </div>
    </Link>
  );
}
