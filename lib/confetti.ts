"use client";

const COLORS = ["bg-primary", "bg-teal", "bg-highlight", "bg-veda", "bg-sky"];

/** A short Memphis confetti burst from a point. Does nothing when the user prefers reduced motion. */
export function burstConfetti(origin?: { x: number; y: number }, count = 70) {
  if (typeof window === "undefined" || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const x = origin?.x ?? window.innerWidth / 2;
  const y = origin?.y ?? window.innerHeight / 3;
  const pieces: HTMLElement[] = [];
  for (let i = 0; i < count; i++) {
    const el = document.createElement("span");
    el.className = `pl-confetti ${COLORS[i % COLORS.length]}`;
    const angle = Math.random() * Math.PI * 2;
    const dist = 120 + Math.random() * 260;
    el.style.left = `${x}px`;
    el.style.top = `${y}px`;
    el.style.setProperty("--dx", `${Math.cos(angle) * dist}px`);
    el.style.setProperty("--dy", `${Math.sin(angle) * dist + 160}px`);
    el.style.setProperty("--rot", `${Math.round(Math.random() * 720 - 360)}deg`);
    el.style.borderRadius = i % 3 === 0 ? "999px" : "2px";
    document.body.appendChild(el);
    pieces.push(el);
  }
  window.setTimeout(() => pieces.forEach((p) => p.remove()), 1500);
}
