import Link from "next/link";
import { LogoMark } from "@/components/brand/Logo";

export function Footer() {
  return (
    <footer className="border-t-3 border-outline bg-foreground text-background">
      <div className="mx-auto flex max-w-7xl flex-col gap-6 px-4 py-10 sm:px-6 md:flex-row md:items-center md:justify-between lg:px-10">
        <div className="flex items-center gap-3">
          <LogoMark className="size-9" />
          <span className="font-display text-xl font-extrabold">PyLearn</span>
        </div>
        <p className="max-w-md text-sm">
          Demo project: no real accounts or payments. Not affiliated with the Python Software Foundation.
        </p>
        <nav aria-label="Footer" className="flex flex-wrap gap-5 text-sm font-medium">
          <Link href="/learn" className="inline-flex min-h-11 items-center underline-offset-4 hover:underline">Syllabus</Link>
          <Link href="/login" className="inline-flex min-h-11 items-center underline-offset-4 hover:underline">Login</Link>
          <a href="https://github.com/" className="inline-flex min-h-11 items-center underline-offset-4 hover:underline" rel="noopener noreferrer">
            GitHub
          </a>
          <span>© 2026 PyLearn</span>
        </nav>
      </div>
    </footer>
  );
}
