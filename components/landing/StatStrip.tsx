const STATS = [
  ["5", "Units"],
  ["27", "Topics"],
  ["270+", "Interview Q&A"],
  ["80+", "Coding problems"],
  ["0", "Installs"],
] as const;

/** Full-bleed black band, the Memphis "logo strip", carrying the syllabus numbers. */
export function StatStrip() {
  return (
    <section aria-label="PyLearn in numbers" className="border-y-3 border-outline bg-foreground text-background">
      <dl className="mx-auto grid max-w-7xl grid-cols-2 gap-6 px-4 py-8 sm:grid-cols-3 sm:px-6 lg:grid-cols-5 lg:px-10">
        {STATS.map(([value, label]) => (
          <div key={label} className="flex flex-col">
            <dt className="order-2 text-sm font-bold tracking-widest text-highlight uppercase">{label}</dt>
            <dd className="order-1 font-display text-4xl font-extrabold">{value}</dd>
          </div>
        ))}
      </dl>
    </section>
  );
}
