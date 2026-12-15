"use client";

import { Sparkles } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Sheet, SheetContent, SheetDescription, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet";

/** Placeholder for the Veda tutor; phase 6 replaces this with the real chat panel. */
export function VedaFab({ topicTitle }: { topicTitle: string }) {
  return (
    <Sheet>
      <SheetTrigger asChild>
        <Button
          type="button"
          variant="veda"
          size="lg"
          className="fixed right-4 bottom-20 z-30 rounded-full md:right-8 md:bottom-8"
          aria-label={`Ask Veda about ${topicTitle}`}
        >
          <Sparkles aria-hidden="true" /> Ask Veda
        </Button>
      </SheetTrigger>
      <SheetContent side="right" className="border-l-3 border-outline">
        <SheetHeader>
          <SheetTitle className="flex items-center gap-2 text-2xl">
            <Sparkles className="size-5 text-veda" aria-hidden="true" /> Veda
          </SheetTitle>
          <SheetDescription>Veda arrives in phase 6.</SheetDescription>
        </SheetHeader>
        <div className="ink m-4 rounded-xl bg-veda p-4 text-veda-foreground shadow-hard">
          <p className="font-bold">Your AI tutor is on the way.</p>
          <p className="mt-1 text-sm">
            Soon you&apos;ll be able to ask Veda to explain {topicTitle}, debug your code or quiz you, with hints before
            answers.
          </p>
        </div>
      </SheetContent>
    </Sheet>
  );
}
