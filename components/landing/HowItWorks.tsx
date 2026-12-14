import { SectionHeading } from "./SectionHeading";

const STEPS = [
  { n: "1", title: "Pick a demo account", body: "One click as a Student, Teacher or Admin. No sign-up.", fill: "bg-primary" },
  { n: "2", title: "Learn and run code", body: "Read the theory, then press Run on real examples in your browser.", fill: "bg-teal" },
  { n: "3", title: "Practise with Veda", body: "Check yourself with questions, coding tests and an AI mock interview.", fill: "bg-highlight" },
];

export function HowItWorks() {
  return (
    <section aria-labelledby="how-title" className="mx-auto flex max-w-7xl flex-col gap-12 px-4 py-24 sm:px-6 lg:px-10">
      <SectionHeading id="how-title" eyebrow="How it works" tone="primary" title="Three steps to your first loop." />
      <ol className="grid gap-8 md:grid-cols-3">
        {STEPS.map((s) => (
          <li key={s.n} className="ink flex flex-col gap-3 rounded-2xl bg-card p-8 shadow-hard-lg">
            <span className={`ink flex size-14 items-center justify-center rounded-full font-display text-2xl font-extrabold text-on-accent ${s.fill}`}>
              {s.n}
            </span>
            <h3 className="text-2xl font-bold">{s.title}</h3>
            <p className="text-muted-foreground">{s.body}</p>
          </li>
        ))}
      </ol>
    </section>
  );
}
