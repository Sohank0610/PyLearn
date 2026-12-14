import type { Metadata } from "next";
import { ComingSoon } from "@/components/layout/ComingSoon";

export const metadata: Metadata = { title: "Interview bank", robots: { index: false } };

export default function InterviewBankPage() {
  return <ComingSoon phase={8} title="Interview bank" body="All 270 interview questions from the 27 topics, with filters, search and flash cards." />;
}
