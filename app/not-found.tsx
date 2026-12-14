import Link from "next/link";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { Button } from "@/components/ui/button";

export default function NotFound() {
  return (
    <>
      <Navbar />
      <main id="main" className="mx-auto flex w-full max-w-3xl flex-1 flex-col items-start gap-6 px-4 py-24 sm:px-6">
        <span className="ink rounded-full bg-primary px-4 py-1.5 font-mono text-sm font-bold text-on-accent shadow-hard-sm">
          NameError: page is not defined
        </span>
        <h1 className="text-5xl sm:text-6xl">This page doesn&apos;t exist.</h1>
        <p className="text-lg text-muted-foreground">The link may be old, or the topic may have moved.</p>
        <div className="flex flex-wrap gap-4">
          <Button asChild>
            <Link href="/">Go home</Link>
          </Button>
          <Button asChild variant="secondary">
            <Link href="/learn">See the syllabus</Link>
          </Button>
        </div>
      </main>
      <Footer />
    </>
  );
}
