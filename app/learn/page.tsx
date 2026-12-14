import type { Metadata } from "next";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { Eyebrow } from "@/components/landing/SectionHeading";
import { SyllabusSearch } from "@/components/learn/SyllabusSearch";
import { TOTAL_HOURS } from "@/lib/syllabus";

export const metadata: Metadata = {
  title: "Syllabus",
  description: "All 5 units and 27 topics of the Python syllabus: basics, OOP, modules, Tkinter GUI and Python libraries.",
  alternates: { canonical: "/learn" },
};

export default function LearnPage() {
  return (
    <>
      <Navbar />
      <main id="main" className="mx-auto flex w-full max-w-7xl flex-col gap-10 px-4 py-14 sm:px-6 lg:px-10">
        <header className="flex flex-col gap-5">
          <Eyebrow tone="teal">The syllabus · {TOTAL_HOURS} hours</Eyebrow>
          <h1 className="text-5xl sm:text-6xl">Syllabus</h1>
          <p className="max-w-2xl text-lg text-muted-foreground">
            Five units, 27 topics. Each topic has theory, runnable code, practice, interview questions and coding
            challenges.
          </p>
        </header>
        <SyllabusSearch />
      </main>
      <Footer />
    </>
  );
}
