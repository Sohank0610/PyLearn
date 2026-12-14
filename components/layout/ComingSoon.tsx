import Link from "next/link";
import { Button } from "@/components/ui/button";

/** Placeholder for routes later phases build, so app links never 404. */
export function ComingSoon({ title, phase, body }: { title: string; phase: number; body: string }) {
  return (
    <div className="mx-auto flex max-w-3xl flex-col items-start gap-6">
      <span className="ink rounded-full bg-veda px-4 py-1.5 text-xs font-bold tracking-wider text-veda-foreground uppercase shadow-hard-sm">
        Coming in phase {phase}
      </span>
      <h1 className="text-5xl">{title}</h1>
      <p className="text-lg text-muted-foreground">{body}</p>
      <Button asChild variant="secondary">
        <Link href="/dashboard">Back to dashboard</Link>
      </Button>
    </div>
  );
}
