import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { Confetti } from "@/components/landing/Confetti";
import { Hero } from "@/components/landing/Hero";
import { StatStrip } from "@/components/landing/StatStrip";
import { FeatureGrid } from "@/components/landing/FeatureGrid";
import { SyllabusPreview } from "@/components/landing/SyllabusPreview";
import { MeetVeda } from "@/components/landing/MeetVeda";
import { HowItWorks } from "@/components/landing/HowItWorks";
import { DemoAccounts } from "@/components/landing/DemoAccounts";
import { Faq, FAQS } from "@/components/landing/Faq";
import { FinalCta } from "@/components/landing/FinalCta";
import { SITE } from "@/lib/design";

const jsonLd = [
  {
    "@context": "https://schema.org",
    "@type": "Course",
    name: "Python Programming: Units I to V",
    description: SITE.description,
    provider: { "@type": "Organization", name: "PyLearn", sameAs: SITE.url },
    inLanguage: "en",
    isAccessibleForFree: true,
    hasCourseInstance: { "@type": "CourseInstance", courseMode: "online", courseWorkload: "PT45H" },
  },
  {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: FAQS.map((f) => ({
      "@type": "Question",
      name: f.q,
      acceptedAnswer: { "@type": "Answer", text: f.a },
    })),
  },
];

export default function HomePage() {
  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, "\\u003c") }}
      />
      <Navbar />
      <main id="main" className="relative isolate">
        <Confetti />
        <Hero />
        <StatStrip />
        <FeatureGrid />
        <SyllabusPreview />
        <MeetVeda />
        <HowItWorks />
        <DemoAccounts />
        <Faq />
        <FinalCta />
      </main>
      <Footer />
    </>
  );
}
