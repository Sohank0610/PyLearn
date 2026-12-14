"use client";

// auth wiring in prompt 2: the user card, role-based links (Teacher) and Log out get real session data.

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState, type ReactNode } from "react";
import {
  BookOpen,
  Code2,
  LayoutDashboard,
  MessagesSquare,
  Mic,
  PanelLeftClose,
  PanelLeftOpen,
  Sparkles,
  UserRound,
  type LucideIcon,
} from "lucide-react";
import { APP_NAV } from "@/lib/design";
import { cn } from "@/lib/utils";
import { Logo, LogoMark } from "@/components/brand/Logo";
import { Button } from "@/components/ui/button";
import { ThemeToggle } from "./ThemeToggle";

const ICONS: Record<(typeof APP_NAV)[number]["icon"], LucideIcon> = {
  LayoutDashboard,
  BookOpen,
  Sparkles,
  Mic,
  MessagesSquare,
  Code2,
  UserRound,
};

export function AppShell({ children, title }: { children: ReactNode; title?: string }) {
  const pathname = usePathname();
  const [collapsed, setCollapsed] = useState(false);

  return (
    <div className="flex min-h-dvh">
      <aside
        className={cn(
          "sticky top-0 hidden h-dvh shrink-0 flex-col gap-2 border-r-3 border-outline bg-sidebar p-3 transition-[width] duration-250 md:flex",
          collapsed ? "w-16" : "w-60"
        )}
      >
        <div className="mb-4 flex h-12 items-center px-1">
          {collapsed ? <LogoMark className="size-9" /> : <Logo href="/dashboard" />}
        </div>
        <nav aria-label="App" className="flex flex-col gap-1.5">
          {APP_NAV.map((item) => {
            const Icon = ICONS[item.icon];
            const active = pathname === item.href || pathname.startsWith(`${item.href}/`);
            return (
              <Link
                key={item.href}
                href={item.href}
                aria-current={active ? "page" : undefined}
                title={collapsed ? item.label : undefined}
                className={cn(
                  "flex h-11 items-center gap-3 rounded-md border-3 border-transparent px-2.5 font-medium text-foreground",
                  "hover:border-outline hover:bg-surface",
                  active && "border-outline bg-highlight font-bold text-on-accent shadow-hard-sm"
                )}
              >
                <Icon className="size-5 shrink-0" aria-hidden="true" />
                <span className={cn(collapsed && "sr-only")}>{item.label}</span>
                {"ai" in item && item.ai && !collapsed ? (
                  <span className="ink-2 ml-auto rounded-full bg-veda px-2 text-xs font-bold text-veda-foreground">AI</span>
                ) : null}
              </Link>
            );
          })}
        </nav>
        <Button
          variant="ghost"
          size="icon-sm"
          className="mt-auto"
          onClick={() => setCollapsed((c) => !c)}
          aria-label={collapsed ? "Expand sidebar" : "Collapse sidebar"}
          aria-expanded={!collapsed}
        >
          {collapsed ? <PanelLeftOpen className="size-5" /> : <PanelLeftClose className="size-5" />}
        </Button>
      </aside>

      <div className="flex min-w-0 flex-1 flex-col">
        <header className="sticky top-0 z-30 flex h-16 items-center justify-between gap-4 border-b-3 border-outline bg-background/85 px-4 backdrop-blur-md sm:px-8">
          <span className="font-display text-xl font-extrabold">{title}</span>
          <div className="flex items-center gap-3">
            <ThemeToggle />
            <span
              className="ink flex size-10 items-center justify-center rounded-full bg-primary font-bold text-on-accent"
              aria-label="Demo user"
            >
              AS
            </span>
          </div>
        </header>
        <main id="main" className="flex-1 px-4 py-8 sm:px-8">
          {children}
        </main>
      </div>
    </div>
  );
}
