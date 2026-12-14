import Link from "next/link";
import { cn } from "@/lib/utils";

/** The PyLearn mark: a mustard rounded tile with a `>_` prompt, drawn as paths (no font needed). */
export function LogoMark({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 64 64" aria-hidden="true" className={cn("size-10 shrink-0", className)}>
      <rect x="8" y="8" width="52" height="52" rx="14" className="fill-shadow-color" />
      <rect x="3" y="3" width="52" height="52" rx="14" className="fill-highlight stroke-outline" strokeWidth="5" />
      <polyline
        points="17,20 29,29 17,38"
        fill="none"
        className="stroke-on-accent"
        strokeWidth="6"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
      <line x1="32" y1="40" x2="43" y2="40" className="stroke-on-accent" strokeWidth="6" strokeLinecap="round" />
    </svg>
  );
}

export function Logo({ className, href = "/" }: { className?: string; href?: string }) {
  return (
    <Link
      href={href}
      className={cn("inline-flex items-center gap-2.5 rounded-lg text-foreground no-underline", className)}
      aria-label="PyLearn home"
    >
      <LogoMark />
      <span className="font-display text-2xl font-extrabold tracking-tight">PyLearn</span>
    </Link>
  );
}
