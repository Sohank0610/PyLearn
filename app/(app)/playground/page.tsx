import type { Metadata } from "next";
import { Suspense } from "react";
import { ComingSoon } from "@/components/layout/ComingSoon";
import { PlaygroundFromLink } from "@/components/playground/PlaygroundFromLink";

export const metadata: Metadata = { title: "Playground", robots: { index: false } };

export default function PlaygroundPage() {
  const soon = <ComingSoon phase={8} title="Playground" body="A free Python editor that runs in your browser, with starter snippets and sharing." />;
  return (
    <Suspense fallback={soon}>
      <PlaygroundFromLink>{soon}</PlaygroundFromLink>
    </Suspense>
  );
}
