import { BookOpen, Code2, ListChecks, MessagesSquare, Trophy, type LucideIcon } from "lucide-react";
import { SectionHeading } from "./SectionHeading";

const FEATURES: { icon: LucideIcon; title: string; body: string; chip: string; glow: string }[] = [
  { icon: BookOpen, title: "Theory", body: "Short explanations, syntax boxes, key points and the common mistakes to avoid.", chip: "bg-primary", glow: "bg-primary" },
  { icon: Code2, title: "Code", body: "Four runnable examples per topic. Press Run and Python executes in your browser.", chip: "bg-teal", glow: "bg-teal" },
  { icon: ListChecks, title: "Practice", body: "Ten MCQ, predict-the-output and fill-the-blank questions that check themselves.", chip: "bg-veda", glow: "bg-veda" },
  { icon: MessagesSquare, title: "Interview Q&A", body: "Ten interview questions per topic, basic to advanced, with model answers.", chip: "bg-highlight", glow: "bg-highlight" },
  { icon: Trophy, title: "Coding questions", body: "Three problems per topic with hidden test cases, hints and a solution to reveal.", chip: "bg-sky", glow: "bg-sky" },
];

export function FeatureGrid() {
  return (
    <section aria-labelledby="features-title" className="mx-auto flex max-w-7xl flex-col gap-12 px-4 py-24 sm:px-6 lg:px-10">
      <SectionHeading
        id="features-title"
        eyebrow="Every topic, five ways"
        title={
          <>
            Boring notes kill momentum.
            <br />
            PyLearn keeps it loud.
          </>
        }
      />
      <ul className="grid gap-8 sm:grid-cols-2 lg:grid-cols-3">
        {FEATURES.map(({ icon: Icon, title, body, chip, glow }) => (
          <li key={title} className="ink relative flex flex-col gap-3.5 overflow-hidden rounded-2xl bg-card p-8 shadow-hard-lg">
            <span className={`ink flex size-[62px] items-center justify-center rounded-xl shadow-hard ${chip}`}>
              <Icon className="size-7 text-on-accent" aria-hidden="true" />
            </span>
            <h3 className="text-2xl font-bold">{title}</h3>
            <p className="text-[15px] text-muted-foreground">{body}</p>
            <span aria-hidden="true" className={`absolute -right-12 -bottom-12 size-36 rounded-full opacity-15 ${glow}`} />
          </li>
        ))}
      </ul>
    </section>
  );
}
