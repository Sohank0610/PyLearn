import type { Metadata } from "next";
import { ComingSoon } from "@/components/layout/ComingSoon";

export const metadata: Metadata = { title: "Mock interview", robots: { index: false } };

export default function MockInterviewPage() {
  return <ComingSoon phase={7} title="AI mock interview" body="Veda interviews you, scores every answer 0 to 10 and gives you a report card." />;
}
