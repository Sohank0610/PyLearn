"use client";

import { useDeferredValue, useState } from "react";
import { Search } from "lucide-react";
import { UNITS, matchesQuery } from "@/lib/syllabus";
import { RUNNABLE_STYLE } from "@/lib/design";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { UnitSection } from "./UnitSection";

export function SyllabusSearch() {
  const [query, setQuery] = useState("");
  const deferred = useDeferredValue(query);

  const filtered = UNITS.map((u) => ({ unit: u, topics: u.topics.filter((t) => matchesQuery(t, deferred)) })).filter(
    (x) => x.topics.length > 0
  );
  const count = filtered.reduce((n, x) => n + x.topics.length, 0);

  return (
    <div className="flex flex-col gap-14">
      <div className="flex flex-col gap-4">
        <div className="flex flex-wrap items-center gap-4">
          <div className="relative w-full max-w-xl">
            <Label htmlFor="topic-search" className="sr-only">
              Search topics
            </Label>
            <Search className="pointer-events-none absolute top-1/2 left-4 size-5 -translate-y-1/2" aria-hidden="true" />
            <Input
              id="topic-search"
              type="search"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search topics, like loop or inheritance"
              className="ink h-13 rounded-lg bg-card pl-12 text-base shadow-hard dark:bg-card"
            />
          </div>
          <p className="text-muted-foreground" aria-live="polite">
            <b className="text-foreground">{count}</b> of 27 topics
          </p>
        </div>
        <ul className="flex flex-wrap gap-2.5 text-xs font-bold" aria-label="Badge legend">
          <li className={`ink-2 rounded-full px-3 py-1 ${RUNNABLE_STYLE.full}`}>Runs in browser</li>
          <li className={`ink-2 rounded-full px-3 py-1 ${RUNNABLE_STYLE.partial}`}>Partly in browser</li>
          <li className={`ink-2 rounded-full px-3 py-1 ${RUNNABLE_STYLE.none}`}>Code + preview</li>
        </ul>
      </div>

      {filtered.map(({ unit, topics }) => (
        <UnitSection key={unit.number} unit={unit} topics={topics} />
      ))}

      {count === 0 ? (
        <p className="ink rounded-2xl bg-card p-8 text-center text-lg shadow-hard-lg">
          No topic matches &ldquo;{query}&rdquo;. Try <b>list</b>, <b>class</b> or <b>pandas</b>.
        </p>
      ) : null}
    </div>
  );
}
