import Link from "next/link";
import { Button } from "@/components/ui/button";
import { Eyebrow } from "./SectionHeading";

const ABILITIES = ["Explain topic", "Debug my code", "Give me a hint", "Quiz me", "Explain like I'm 10"];

export function MeetVeda() {
  return (
    <section aria-labelledby="veda-title" className="mx-auto max-w-7xl px-4 py-24 sm:px-6 lg:px-10">
      <div className="ink grid gap-12 rounded-2xl bg-veda p-8 shadow-hard-lg sm:p-12 lg:grid-cols-2 lg:items-center">
        <div className="flex flex-col gap-5 text-veda-foreground">
          <Eyebrow tone="highlight">Meet Veda · AI tutor</Eyebrow>
          <h2 id="veda-title" className="text-4xl sm:text-[46px]">
            Hints first.
            <br />
            Answers when you&apos;re ready.
          </h2>
          <p className="text-lg">
            Veda knows your syllabus and the topic you&apos;re on. Ask anything, paste broken code, or let it run a mock
            interview.
          </p>
          <ul className="flex flex-wrap gap-2.5" aria-label="What Veda can do">
            {ABILITIES.map((a) => (
              <li key={a} className="ink rounded-full bg-surface px-4 py-2 text-sm font-bold text-foreground">
                {a}
              </li>
            ))}
          </ul>
          <Button asChild size="lg" variant="highlight" className="w-fit">
            <Link href="/login?next=/veda">Log in to talk to Veda</Link>
          </Button>
        </div>

        <div className="flex flex-col gap-4" aria-label="Example conversation with Veda">
          <p className="ink max-w-[80%] self-end rounded-[18px_18px_4px_18px] bg-highlight px-4 py-3 text-on-accent shadow-hard">
            Why does my loop never stop?
          </p>
          <div className="flex items-end gap-3">
            <span className="ink flex size-11 shrink-0 items-center justify-center rounded-full bg-surface font-display text-lg font-extrabold">
              V
            </span>
            <p className="ink rounded-[18px_18px_18px_4px] bg-surface px-4 py-3 shadow-hard">
              Let&apos;s check: what changes <code className="rounded bg-muted px-1.5 font-mono">i</code> inside your{" "}
              <code className="rounded bg-muted px-1.5 font-mono">while</code>? Hint: look at line 3.
            </p>
          </div>
          <div className="ink flex items-center gap-4 rounded-[18px] bg-surface p-5 shadow-hard">
            <span className="ink flex size-16 shrink-0 items-center justify-center rounded-full bg-teal font-display text-xl font-extrabold text-on-accent">
              8.4
            </span>
            <div>
              <h3 className="text-lg font-bold">AI Mock Interviewer</h3>
              <p className="text-sm text-muted-foreground">
                Scores every answer 0 to 10 on correctness, clarity, code quality and edge cases, then gives you a
                report card.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
