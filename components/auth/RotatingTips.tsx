"use client";

import { useEffect, useState } from "react";

const TIPS = [
  { label: "Tip of the day", text: "Stuck on a bug? Press Ctrl + K on any topic page to ask Veda." },
  { label: "From a BCA student", text: "Running the code next to the theory is what finally made loops click for me." },
  { label: "Interview tip", text: "Take a Veda mock interview before the real one. The report card shows exactly what to revise." },
];

/** Rotates every 6s. Pauses for users who prefer reduced motion (they can still use the dots). */
export function RotatingTips() {
  const [i, setI] = useState(0);

  useEffect(() => {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const id = window.setInterval(() => setI((n) => (n + 1) % TIPS.length), 6000);
    return () => window.clearInterval(id);
  }, []);

  const tip = TIPS[i];
  return (
    <figure className="ink relative flex max-w-md flex-col gap-3 rounded-2xl bg-surface p-5 text-foreground shadow-hard">
      <figcaption className="text-xs font-bold tracking-widest text-veda uppercase dark:text-foreground">{tip.label}</figcaption>
      <blockquote key={i} className="animate-in text-base leading-relaxed fade-in duration-300" aria-live="polite">
        {tip.text}
      </blockquote>
      <div className="flex gap-2" role="group" aria-label="Choose tip">
        {TIPS.map((t, n) => (
          <button
            key={t.label}
            type="button"
            onClick={() => setI(n)}
            aria-label={`Show tip ${n + 1}`}
            aria-pressed={n === i}
            className="ink-2 size-4 cursor-pointer rounded-full bg-surface aria-pressed:bg-highlight"
          />
        ))}
      </div>
    </figure>
  );
}
