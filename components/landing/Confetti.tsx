/**
 * Memphis confetti: flat, ink-outlined shapes that drift, spin and bob with CSS only.
 * Decorative: aria-hidden, pointer-events none, behind content. Stops with prefers-reduced-motion.
 */
import { cn } from "@/lib/utils";

const stroke = { strokeWidth: 4, strokeLinejoin: "round" as const };

export function Confetti({ className }: { className?: string }) {
  return (
    <div aria-hidden="true" className={cn("pointer-events-none absolute inset-0 -z-10 overflow-hidden", className)}>
      <svg className="absolute top-24 left-[52%] hidden w-16 animate-drift lg:block" viewBox="0 0 70 62">
        <path d="M35 5 65 57H5Z" className="fill-primary stroke-outline" {...stroke} />
      </svg>
      <svg className="absolute top-40 left-[1%] hidden w-24 animate-bob xl:block" viewBox="0 0 120 40">
        <path d="M4 34A70 70 0 0 1 116 34Z" className="fill-teal stroke-outline" {...stroke} />
      </svg>
      <svg className="absolute top-24 right-[4%] hidden w-24 animate-spin-slow md:block" viewBox="0 0 110 110">
        <circle cx="55" cy="55" r="48" fill="none" className="stroke-outline" strokeWidth="5" strokeDasharray="4 10" strokeLinecap="round" />
        <circle cx="55" cy="55" r="22" className="fill-highlight stroke-outline" {...stroke} />
      </svg>
      <svg className="absolute top-[26rem] left-[3%] hidden w-14 animate-spin-slow sm:block" viewBox="0 0 64 64">
        <path d="M24 4h16v20h20v16H40v20H24V40H4V24h20Z" className="fill-veda stroke-outline" {...stroke} />
      </svg>
      <svg className="absolute top-[28rem] right-[3%] hidden w-32 animate-sway lg:block" viewBox="0 0 140 40">
        <path d="M4 22Q20 2 36 22T68 22T100 22T132 22" fill="none" className="stroke-outline" strokeWidth="5" strokeLinecap="round" />
      </svg>
      <svg className="absolute top-[40rem] left-[4%] hidden w-24 animate-drift md:block" viewBox="0 0 110 58">
        <path d="M4 54A51 51 0 0 1 106 54Z" className="fill-highlight stroke-outline" {...stroke} />
      </svg>
      <svg className="absolute top-[44rem] right-[6%] w-9 animate-bob" viewBox="0 0 42 42">
        <circle cx="21" cy="21" r="17" className="fill-teal stroke-outline" {...stroke} />
      </svg>
      <svg className="absolute top-[47rem] left-[50%] hidden w-28 animate-bob lg:block" viewBox="0 0 130 36">
        <polyline points="4,30 24,6 44,30 64,6 84,30 104,6 124,30" fill="none" className="stroke-sky" strokeWidth="6" strokeLinejoin="round" strokeLinecap="round" />
      </svg>
      <svg className="absolute top-[36rem] left-[44%] hidden w-16 animate-spin-slow lg:block" viewBox="0 0 76 76">
        <defs>
          <pattern id="pl-stripes" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
            <rect width="10" height="10" className="fill-surface" />
            <rect width="5" height="10" className="fill-primary" />
          </pattern>
        </defs>
        <circle cx="38" cy="38" r="33" fill="url(#pl-stripes)" className="stroke-outline" {...stroke} />
      </svg>
    </div>
  );
}
