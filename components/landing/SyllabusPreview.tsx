import Link from "next/link";
import { ArrowRight } from "lucide-react";
import { UNITS, formatHours } from "@/lib/syllabus";
import { UNIT_STYLE } from "@/lib/design";
import { Button } from "@/components/ui/button";
import { SectionHeading } from "./SectionHeading";

export function SyllabusPreview() {
  return (
    <section aria-labelledby="syllabus-title" className="mx-auto flex max-w-7xl flex-col gap-10 px-4 py-24 sm:px-6 lg:px-10">
      <div className="flex flex-wrap items-end justify-between gap-6">
        <SectionHeading id="syllabus-title" eyebrow="The syllabus" tone="teal" align="left" title="5 units. 27 topics. 45 hours." />
        <Button asChild variant="secondary">
          <Link href="/learn">
            View all topics <ArrowRight aria-hidden="true" />
          </Link>
        </Button>
      </div>
      <ul className="grid gap-6 sm:grid-cols-2 lg:grid-cols-5">
        {UNITS.map((u) => (
          <li key={u.number}>
            <Link
              href={`/learn#unit-${u.number}`}
              className={`ink press flex h-full flex-col gap-3 rounded-2xl border-t-[14px] bg-card p-5 text-foreground shadow-hard-lg ${UNIT_STYLE[u.number].borderTop}`}
            >
              <span className="text-xs font-bold tracking-widest uppercase">
                Unit {u.roman} · {formatHours(u.hours)}
              </span>
              <span className="font-display text-xl leading-tight font-bold">{u.title}</span>
              <ul className="text-sm text-muted-foreground">
                {u.topics.slice(0, 3).map((t) => (
                  <li key={t.slug}>{t.title}</li>
                ))}
              </ul>
              <span className="mt-auto text-sm font-bold">
                {u.topics.length} topics · View all →
              </span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  );
}
