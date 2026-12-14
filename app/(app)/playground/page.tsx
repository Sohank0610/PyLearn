import type { Metadata } from "next";
import { ComingSoon } from "@/components/layout/ComingSoon";

export const metadata: Metadata = { title: "Playground", robots: { index: false } };

export default function PlaygroundPage() {
  return <ComingSoon phase={8} title="Playground" body="A free Python editor that runs in your browser, with starter snippets and sharing." />;
}
