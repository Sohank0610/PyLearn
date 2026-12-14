import { cn } from "@/lib/utils";

type Tone = "veda" | "teal" | "highlight" | "primary";
const PILL: Record<Tone, string> = {
  veda: "bg-veda text-veda-foreground",
  teal: "bg-teal text-on-accent",
  highlight: "bg-highlight text-on-accent",
  primary: "bg-primary text-on-accent",
};

export function Eyebrow({ children, tone = "veda", className }: { children: React.ReactNode; tone?: Tone; className?: string }) {
  return (
    <span
      className={cn(
        "ink inline-flex w-fit items-center rounded-full px-4 py-1.5 text-xs font-bold tracking-wider uppercase shadow-hard-sm",
        PILL[tone],
        className
      )}
    >
      {children}
    </span>
  );
}

export function SectionHeading({
  eyebrow,
  title,
  tone,
  align = "center",
  id,
}: {
  eyebrow: string;
  title: React.ReactNode;
  tone?: Tone;
  align?: "center" | "left";
  id?: string;
}) {
  return (
    <div className={cn("flex flex-col gap-5", align === "center" ? "items-center text-center" : "items-start")}>
      <Eyebrow tone={tone}>{eyebrow}</Eyebrow>
      <h2 id={id} className="max-w-3xl text-4xl sm:text-[46px]">
        {title}
      </h2>
    </div>
  );
}
