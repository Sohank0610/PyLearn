import type { Metadata } from "next";
import { ComingSoon } from "@/components/layout/ComingSoon";

export const metadata: Metadata = { title: "Veda", robots: { index: false } };

export default function VedaPage() {
  return <ComingSoon phase={6} title="Veda, your AI tutor" body="Chat with Veda about any topic: explain, debug, hints, quizzes and Explain like I'm 10." />;
}
