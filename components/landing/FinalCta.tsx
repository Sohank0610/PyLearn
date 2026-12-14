import Link from "next/link";
import { ArrowRight } from "lucide-react";
import { Button } from "@/components/ui/button";

export function FinalCta() {
  return (
    <section aria-labelledby="cta-title" className="mx-auto max-w-7xl px-4 pt-8 pb-24 sm:px-6 lg:px-10">
      <div className="ink flex flex-wrap items-center justify-between gap-8 rounded-2xl bg-highlight p-10 text-on-accent shadow-hard-lg sm:p-14">
        <h2 id="cta-title" className="max-w-2xl text-4xl sm:text-[46px]">
          Your first loop is one click away.
        </h2>
        <Button asChild size="lg">
          <Link href="/login">
            Try the demo <ArrowRight aria-hidden="true" />
          </Link>
        </Button>
      </div>
    </section>
  );
}
