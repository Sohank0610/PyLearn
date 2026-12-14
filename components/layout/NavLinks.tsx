"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Menu } from "lucide-react";
import { PUBLIC_NAV } from "@/lib/design";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";
import { Sheet, SheetClose, SheetContent, SheetTitle, SheetTrigger } from "@/components/ui/sheet";
import { Logo } from "@/components/brand/Logo";

function AiBadge() {
  return (
    <span className="ink-2 rounded-full bg-veda px-2 py-0.5 text-xs font-bold text-veda-foreground">AI</span>
  );
}

function isActive(pathname: string, href: string) {
  return pathname === href || pathname.startsWith(`${href}/`);
}

/** Desktop links (md and up). */
export function DesktopNav() {
  const pathname = usePathname();
  return (
    <nav aria-label="Main" className="hidden items-center gap-1 md:flex">
      {PUBLIC_NAV.map((item) => {
        const active = isActive(pathname, item.href);
        return (
          <Link
            key={item.href}
            href={item.href}
            aria-current={active ? "page" : undefined}
            className={cn(
              "inline-flex h-11 items-center gap-2 rounded-md border-3 border-transparent px-3 font-medium text-foreground transition-colors",
              "hover:border-outline hover:bg-surface",
              active && "border-outline bg-highlight font-bold text-on-accent shadow-hard-sm"
            )}
          >
            {item.label}
            {"ai" in item && item.ai ? <AiBadge /> : null}
          </Link>
        );
      })}
    </nav>
  );
}

/** Mobile drawer (below md). */
export function MobileNav() {
  const pathname = usePathname();
  return (
    <Sheet>
      <SheetTrigger asChild>
        <Button variant="secondary" size="icon" className="md:hidden" aria-label="Open menu">
          <Menu className="size-5" aria-hidden="true" />
        </Button>
      </SheetTrigger>
      <SheetContent side="right" className="w-80 border-l-3 border-outline bg-background p-6">
        <SheetTitle className="sr-only">Menu</SheetTitle>
        <Logo />
        <nav aria-label="Mobile" className="mt-6 flex flex-col gap-2">
          {PUBLIC_NAV.map((item) => (
            <SheetClose asChild key={item.href}>
              <Link
                href={item.href}
                aria-current={isActive(pathname, item.href) ? "page" : undefined}
                className="ink flex h-12 items-center justify-between rounded-lg bg-surface px-4 font-bold shadow-hard-sm aria-[current=page]:bg-highlight aria-[current=page]:text-on-accent"
              >
                {item.label}
                {"ai" in item && item.ai ? <AiBadge /> : null}
              </Link>
            </SheetClose>
          ))}
          <SheetClose asChild>
            <Button asChild className="mt-4">
              <Link href="/login">Log in</Link>
            </Button>
          </SheetClose>
        </nav>
      </SheetContent>
    </Sheet>
  );
}
