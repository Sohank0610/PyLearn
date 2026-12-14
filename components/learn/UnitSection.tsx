import type { Topic, Unit } from "@/lib/syllabus";
import { formatHours } from "@/lib/syllabus";
import { UNIT_STYLE } from "@/lib/design";
import { cn } from "@/lib/utils";
import { TopicCard } from "./TopicCard";

export function UnitSection({ unit, topics }: { unit: Unit; topics: Topic[] }) {
  return (
    <section id={`unit-${unit.number}`} aria-labelledby={`unit-${unit.number}-title`} className="scroll-mt-24">
      <div className="mb-6 flex flex-wrap items-center gap-4">
        <span
          className={cn(
            "ink rounded-lg px-4 py-1.5 font-display text-lg font-extrabold shadow-hard-sm",
            UNIT_STYLE[unit.number].bg,
            UNIT_STYLE[unit.number].text
          )}
        >
          Unit {unit.roman}
        </span>
        <h2 id={`unit-${unit.number}-title`} className="text-3xl">
          {unit.title}
        </h2>
        <span className="font-medium text-muted-foreground">
          {formatHours(unit.hours)} · {topics.length} {topics.length === 1 ? "topic" : "topics"}
        </span>
      </div>
      <ul className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
        {topics.map((t) => (
          <li key={t.slug}>
            <TopicCard topic={t} />
          </li>
        ))}
      </ul>
    </section>
  );
}
