/**
 * Design constants for PyLearn's Memphis look.
 * Colours live in design-system/ (tokens -> app-tokens.css -> Tailwind theme). This file only maps
 * meaning to Tailwind classes. Class names are written out in full so Tailwind can detect them.
 */
import type { Runnable, UnitNumber } from "./syllabus";

export const SITE = {
  name: "PyLearn",
  /** NEXT_PUBLIC_SITE_URL overrides it (e.g. https://pylearn-demo.vercel.app if the name is taken) */
  url: (process.env.NEXT_PUBLIC_SITE_URL || "https://pylearn-demo.vercel.app").replace(/\/$/, ""),
  tagline: "Learn Python. Practise. Ace the interview.",
  description:
    "Learn Python by running it in your browser: theory, live code, practice, interview Q&A and coding challenges for all 27 syllabus topics, with Veda, an AI tutor.",
} as const;

/** Unit colour classes: background fill, top border and label colour on the fill. */
export const UNIT_STYLE: Record<UnitNumber, { bg: string; borderTop: string; text: string }> = {
  1: { bg: "bg-unit-1", borderTop: "border-t-unit-1", text: "text-veda-foreground" },
  2: { bg: "bg-unit-2", borderTop: "border-t-unit-2", text: "text-on-accent" },
  3: { bg: "bg-unit-3", borderTop: "border-t-unit-3", text: "text-on-accent" },
  4: { bg: "bg-unit-4", borderTop: "border-t-unit-4", text: "text-on-accent" },
  5: { bg: "bg-unit-5", borderTop: "border-t-unit-5", text: "text-on-accent" },
};

export const RUNNABLE_STYLE: Record<Runnable, string> = {
  full: "bg-teal text-on-accent",
  partial: "bg-highlight text-on-accent",
  none: "bg-surface text-foreground",
};

export const PUBLIC_NAV = [
  { href: "/learn", label: "Syllabus" },
  { href: "/interview", label: "Interview Q&A" },
  { href: "/playground", label: "Playground" },
  { href: "/veda", label: "Veda", ai: true },
] as const;

export const APP_NAV = [
  { href: "/dashboard", label: "Dashboard", icon: "LayoutDashboard" },
  { href: "/learn", label: "Learn", icon: "BookOpen" },
  { href: "/veda", label: "Veda", icon: "Sparkles", ai: true },
  { href: "/veda/interview", label: "Mock Interview", icon: "Mic" },
  { href: "/interview", label: "Interview Bank", icon: "MessagesSquare" },
  { href: "/playground", label: "Playground", icon: "Code2" },
  { href: "/profile", label: "Profile", icon: "UserRound" },
] as const;

/** Public demo account list. Passwords are checked on the server in phase 2; showing them here is intended. */
export const DEMO_ACCOUNTS = [
  { role: "Student", name: "Aarav Sharma", email: "student@pylearn.demo", initial: "S", fill: "bg-primary text-on-accent", blurb: "Learn, practise, chat with Veda and take mock interviews." },
  { role: "Teacher", name: "Prof. Meera Iyer", email: "teacher@pylearn.demo", initial: "T", fill: "bg-teal text-on-accent", blurb: "Everything a student gets, plus the class progress view." },
  { role: "Admin", name: "Admin", email: "admin@pylearn.demo", initial: "A", fill: "bg-veda text-veda-foreground", blurb: "Teacher view plus Veda usage and rate-limit settings." },
] as const;

export const DEMO_PASSWORD = "demo123";

/** Browser UI colour (address bar). Mirrors --background in design-system/app-tokens.css. */
export const THEME_COLOR = { light: "#f5efe2", dark: "#1d1a12" } as const;
