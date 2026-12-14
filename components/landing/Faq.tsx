import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";

/** Exported so the page can build FAQPage JSON-LD from the same text. */
export const FAQS = [
  { q: "Is PyLearn free?", a: "Yes. It's a demo project with no payments and no real accounts. Pick a demo login and start." },
  {
    q: "Do I need to install Python?",
    a: "No. Code runs in your browser through Pyodide, a version of Python built for the web. Every topic also has a .py file you can run on your PC.",
  },
  { q: "Does it work on mobile?", a: "Yes. Every page works on a phone. Writing longer code is easier on a laptop." },
  {
    q: "Can GUI (Tkinter) code run in the browser?",
    a: "No. Browsers can't open desktop windows. For Tkinter topics you get the code, a preview of the window and steps to run it on your PC.",
  },
  {
    q: "What is Veda, and is it always right?",
    a: "Veda is an AI tutor that knows your syllabus. It can make mistakes, so check important answers. It's a study partner, not a substitute for your teacher.",
  },
  { q: "Is my data saved?", a: "Only in your browser's local storage, separately for each demo account. You can reset it any time." },
] as const;

export function Faq() {
  return (
    <section aria-labelledby="faq-title" className="mx-auto flex max-w-3xl flex-col gap-8 px-4 py-24 sm:px-6">
      <h2 id="faq-title" className="text-center text-4xl sm:text-[46px]">
        Questions, answered.
      </h2>
      <Accordion type="single" collapsible className="flex flex-col gap-4">
        {FAQS.map((f, i) => (
          <AccordionItem
            key={f.q}
            value={`faq-${i}`}
            className="ink rounded-2xl border-b-3 bg-card px-6 shadow-hard last:border-b-3"
          >
            <AccordionTrigger className="py-5 font-display text-lg font-bold hover:no-underline">{f.q}</AccordionTrigger>
            <AccordionContent className="text-base text-muted-foreground">{f.a}</AccordionContent>
          </AccordionItem>
        ))}
      </Accordion>
    </section>
  );
}
