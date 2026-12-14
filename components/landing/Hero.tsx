import Link from "next/link";
import { ArrowRight, Check } from "lucide-react";
import { Button } from "@/components/ui/button";

const OUTPUT = ["Over 1", "Over 2", "Over 3"];
const DELAYS = ["delay-500", "delay-1000", "delay-1500"];

/** Static, Monaco-like code card. Output lines fade in with CSS only (instant under reduced motion). */
function CodeCard() {
  return (
    <div className="ink -rotate-2 overflow-hidden rounded-2xl bg-card shadow-hard-lg" role="img" aria-label="Example: a Python for loop printing Over 1, Over 2, Over 3, with a matching-output check">
      <div className="flex items-center gap-2.5 border-b-3 border-outline bg-muted px-4 py-3">
        <span className="ink-2 size-3.5 rounded-full bg-primary" />
        <span className="ink-2 size-3.5 rounded-full bg-highlight" />
        <span className="ink-2 size-3.5 rounded-full bg-teal" />
        <span className="ml-2 text-sm font-bold">Unit I · Looping</span>
      </div>
      <div className="flex flex-col gap-4 p-5">
        <div className="flex flex-wrap gap-2 text-xs font-bold">
          {["Theory", "Code", "Practice", "Interview", "Coding"].map((t) => (
            <span key={t} className={`ink-2 rounded-full px-3 py-1 ${t === "Code" ? "bg-highlight text-on-accent" : ""}`}>
              {t}
            </span>
          ))}
        </div>
        <pre className="ink overflow-x-auto rounded-lg bg-code-bg p-4 font-mono text-sm leading-7 text-code-fg">
          <code>
            <span className="text-code-keyword">for</span> over <span className="text-code-keyword">in</span>{" "}
            <span className="text-code-function">range</span>(<span className="text-code-number">1</span>,{" "}
            <span className="text-code-number">4</span>):{"\n"}
            {"    "}
            <span className="text-code-function">print</span>(<span className="text-code-string">&quot;Over&quot;</span>, over)
          </code>
        </pre>
        <div className="ink rounded-lg bg-muted p-4 font-mono text-sm leading-7">
          {OUTPUT.map((line, i) => (
            <div key={line} className={`animate-in fade-in slide-in-from-left-2 fill-mode-both duration-300 ${DELAYS[i]}`}>
              {line}
            </div>
          ))}
        </div>
        <span className="ink-2 inline-flex w-fit animate-in items-center gap-1.5 rounded-full bg-teal px-3 py-1 text-sm font-bold text-on-accent fade-in fill-mode-both delay-2000 duration-300">
          <Check className="size-4" aria-hidden="true" /> Matches expected output
        </span>
      </div>
    </div>
  );
}

export function Hero() {
  return (
    <section className="mx-auto grid max-w-7xl items-center gap-14 px-4 pt-14 pb-24 sm:px-6 lg:grid-cols-[1.05fr_0.95fr] lg:px-10">
      <div className="flex flex-col items-start gap-7">
        <span className="ink inline-flex items-center gap-2 rounded-full bg-veda px-4 py-1.5 text-xs font-bold tracking-wider text-veda-foreground uppercase shadow-hard-sm">
          <span className="ink-2 size-2.5 rounded-full bg-highlight" aria-hidden="true" />
          Free demo · 27 topics · AI tutor
        </span>
        <h1 className="text-5xl leading-[0.98] sm:text-6xl lg:text-[76px]">
          Learn Python by <span className="marker">running</span> it, right in your{" "}
          <span className="marker marker-teal">browser.</span>
        </h1>
        <p className="max-w-xl text-lg text-muted-foreground sm:text-[19px]">
          Theory, live code, practice, interview questions and coding challenges for every topic in your syllabus, with
          Veda, an AI tutor who gives you hints before answers.
        </p>
        <div className="flex flex-wrap gap-5">
          <Button asChild size="lg">
            <Link href="/login">
              Try the demo <ArrowRight aria-hidden="true" />
            </Link>
          </Button>
          <Button asChild size="lg" variant="secondary">
            <Link href="/learn">See the syllabus</Link>
          </Button>
        </div>
      </div>
      <CodeCard />
    </section>
  );
}
