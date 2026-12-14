import type { Metadata } from "next";
import { Logo } from "@/components/brand/Logo";
import { ThemeToggle } from "@/components/layout/ThemeToggle";
import { LoginForm } from "@/components/auth/LoginForm";
import { RotatingTips } from "@/components/auth/RotatingTips";

export const metadata: Metadata = {
  title: "Log in",
  description: "Log in to PyLearn with a one-click demo account: Student, Teacher or Admin.",
  robots: { index: false },
};

function BrandPanel() {
  return (
    <aside className="relative isolate flex flex-col justify-between gap-10 overflow-hidden border-outline bg-veda p-8 text-veda-foreground max-lg:border-b-3 lg:w-[45%] lg:border-r-3 lg:p-12">
      <svg aria-hidden="true" className="absolute top-[18%] right-[12%] -z-10 hidden w-16 animate-drift lg:block" viewBox="0 0 70 62">
        <path d="M35 5 65 57H5Z" className="fill-primary stroke-outline" strokeWidth="4" strokeLinejoin="round" />
      </svg>
      <svg aria-hidden="true" className="absolute right-[8%] bottom-[24%] -z-10 hidden w-24 animate-spin-slow lg:block" viewBox="0 0 110 110">
        <circle cx="55" cy="55" r="48" fill="none" className="stroke-outline" strokeWidth="5" strokeDasharray="4 10" strokeLinecap="round" />
        <circle cx="55" cy="55" r="22" className="fill-highlight stroke-outline" strokeWidth="4" />
      </svg>
      <svg aria-hidden="true" className="absolute bottom-[7%] left-[42%] -z-10 hidden w-28 animate-bob lg:block" viewBox="0 0 130 36">
        <polyline points="4,30 24,6 44,30 64,6 84,30 104,6 124,30" fill="none" className="stroke-highlight" strokeWidth="6" strokeLinejoin="round" strokeLinecap="round" />
      </svg>

      <div className="flex items-center justify-between gap-4 [&_a]:text-veda-foreground">
        <Logo />
        <span className="lg:hidden">
          <ThemeToggle />
        </span>
      </div>
      <div className="flex flex-col gap-4">
        <p className="font-display text-5xl leading-[0.98] font-extrabold tracking-tight lg:text-6xl">
          Learn. Run.
          <br />
          Practise. Ace it.
        </p>
        <p className="max-w-md text-lg">27 topics, live Python in your browser and an AI tutor who gives hints before answers.</p>
      </div>
      <div className="hidden lg:block">
        <RotatingTips />
      </div>
    </aside>
  );
}

export default function LoginPage() {
  return (
    <div className="flex min-h-dvh flex-col lg:flex-row">
      <BrandPanel />
      <main id="main" className="relative flex flex-1 items-center justify-center px-4 py-12 sm:px-6">
        <div className="absolute top-5 right-5 hidden lg:block">
          <ThemeToggle />
        </div>
        <div className="flex w-full max-w-[420px] flex-col gap-6">
          <div className="flex flex-col gap-2">
            <span className="ink w-fit rounded-full bg-highlight px-4 py-1.5 text-xs font-bold tracking-wider text-on-accent uppercase shadow-hard-sm">
              Demo login
            </span>
            <h1 className="text-5xl">Welcome back</h1>
            <p className="text-muted-foreground">This is a demo: pick an account below or use the credentials shown.</p>
          </div>
          <LoginForm />
        </div>
      </main>
    </div>
  );
}
