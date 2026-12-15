import Image from "next/image";
import Link from "next/link";
import { cn } from "@/lib/utils";

/**
 * The PyLearn mark (public/brand/pylearn-mark.png, cropped from the full logo in public/brand/pylearn-logo.jpg),
 * framed as a Memphis tile: 3px ink outline and a hard offset shadow.
 */
export function LogoMark({ className }: { className?: string }) {
  return (
    <span className={cn("ink-2 relative block size-10 shrink-0 overflow-hidden rounded-xl shadow-hard-sm", className)}>
      <Image src="/brand/pylearn-mark.png" alt="" fill sizes="(min-width: 768px) 64px, 48px" className="object-cover" />
    </span>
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

/** The full PyLearn artwork (mark, wordmark and tagline), used at the top of the logged-in sidebar. */
export function LogoFull({ className, href = "/dashboard" }: { className?: string; href?: string }) {
  return (
    <Link
      href={href}
      aria-label="PyLearn: Master Python, step by step. Go to dashboard"
      className={cn("ink block overflow-hidden rounded-2xl bg-surface shadow-hard-sm", className)}
    >
      <Image
        src="/brand/pylearn-logo-full.png"
        alt="PyLearn: Master Python, step by step"
        width={480}
        height={518}
        sizes="176px"
        priority
        className="h-auto w-full"
      />
    </Link>
  );
}

/** The "PyLearn" wordmark from the artwork, for narrow headers on mobile. */
export function LogoWordmark({ className, href = "/dashboard" }: { className?: string; href?: string }) {
  return (
    <Link href={href} aria-label="PyLearn dashboard" className={cn("block shrink-0", className)}>
      <Image src="/brand/pylearn-wordmark.png" alt="PyLearn" width={440} height={116} sizes="128px" className="h-8 w-auto" />
    </Link>
  );
}
