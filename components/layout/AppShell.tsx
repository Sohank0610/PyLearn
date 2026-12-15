"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Suspense, useState, type ReactNode } from "react";
import { useTheme } from "next-themes";
import {
  BookOpen,
  Code2,
  Home,
  LayoutDashboard,
  LogOut,
  MessagesSquare,
  Mic,
  PanelLeftClose,
  PanelLeftOpen,
  Presentation,
  Sparkles,
  UserRound,
  type LucideIcon,
} from "lucide-react";
import { APP_NAV } from "@/lib/design";
import { cn } from "@/lib/utils";
import { LogoFull, LogoMark, LogoWordmark } from "@/components/brand/Logo";
import { Button } from "@/components/ui/button";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuRadioGroup,
  DropdownMenuRadioItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { useUser, type ClientUser } from "@/components/auth/UserProvider";
import { useLogout } from "@/components/auth/useLogout";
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

const TITLES: [string, string][] = [
  ["/dashboard", "Dashboard"],
  ["/learn", "Learn"],
  ["/veda/interview", "Mock interview"],
  ["/veda", "Veda"],
  ["/interview", "Interview bank"],
  ["/playground", "Playground"],
  ["/profile", "Profile"],
  ["/teacher", "Teacher view"],
];

const ROLE_BADGE: Record<ClientUser["role"], string> = {
  student: "bg-primary text-on-accent",
  teacher: "bg-teal text-on-accent",
  admin: "bg-veda text-veda-foreground",
};

const isActive = (pathname: string, href: string) =>
  href === "/veda" ? pathname === "/veda" : pathname === href || pathname.startsWith(`${href}/`);

function navLinkClass(active: boolean) {
  return cn(
    "flex h-11 items-center gap-3 rounded-md border-3 border-transparent px-2.5 font-medium text-foreground",
    "hover:border-outline hover:bg-surface",
    active && "border-outline bg-highlight font-bold text-on-accent shadow-hard-sm"
  );
}

/** Teacher link, shown only to teacher and admin. Reads the session, so it sits in Suspense. */
function TeacherLink({ collapsed }: { collapsed: boolean }) {
  const user = useUser();
  const pathname = usePathname();
  if (!user || user.role === "student") return null;
  const active = isActive(pathname, "/teacher");
  return (
    <Link href="/teacher" aria-current={active ? "page" : undefined} title={collapsed ? "Teacher view" : undefined} className={navLinkClass(active)}>
      <Presentation className="size-5 shrink-0" aria-hidden="true" />
      <span className={cn(collapsed && "sr-only")}>Teacher view</span>
    </Link>
  );
}

function UserCard({ collapsed }: { collapsed: boolean }) {
  const user = useUser();
  if (!user) return null;
  return (
    <div className="flex items-center gap-2.5 px-1">
      <span className="ink flex size-10 shrink-0 items-center justify-center rounded-full bg-primary text-sm font-bold text-on-accent">
        {user.avatar}
      </span>
      {collapsed ? null : (
        <span className="min-w-0 leading-tight">
          <b className="block truncate text-sm">{user.name}</b>
          <span className={cn("ink-2 mt-1 inline-block rounded-full px-2 text-xs font-bold capitalize", ROLE_BADGE[user.role])}>
            {user.role}
          </span>
        </span>
      )}
    </div>
  );
}

function UserMenu() {
  const user = useUser();
  const logout = useLogout();
  const { theme, setTheme } = useTheme();
  if (!user) return null;
  return (
    <DropdownMenu>
      <DropdownMenuTrigger asChild>
        <button
          type="button"
          aria-label={`${user.avatar}: account menu for ${user.name}`}
          className="ink press flex size-11 cursor-pointer items-center justify-center rounded-full bg-primary font-bold text-on-accent shadow-hard-sm"
        >
          {user.avatar}
        </button>
      </DropdownMenuTrigger>
      <DropdownMenuContent align="end" className="ink w-60 rounded-xl bg-popover p-2 shadow-hard">
        <DropdownMenuLabel>
          <span className="block font-bold">{user.name}</span>
          <span className="block text-xs font-normal text-muted-foreground">{user.email}</span>
        </DropdownMenuLabel>
        <DropdownMenuSeparator />
        <DropdownMenuItem asChild>
          <Link href="/profile">
            <UserRound aria-hidden="true" /> Profile
          </Link>
        </DropdownMenuItem>
        <DropdownMenuSeparator />
        <DropdownMenuLabel className="text-xs tracking-wider uppercase">Theme</DropdownMenuLabel>
        <DropdownMenuRadioGroup value={theme ?? "system"} onValueChange={setTheme}>
          <DropdownMenuRadioItem value="light">Light</DropdownMenuRadioItem>
          <DropdownMenuRadioItem value="dark">Dark</DropdownMenuRadioItem>
          <DropdownMenuRadioItem value="system">System</DropdownMenuRadioItem>
        </DropdownMenuRadioGroup>
        <DropdownMenuSeparator />
        <DropdownMenuItem onSelect={() => void logout()}>
          <LogOut aria-hidden="true" /> Log out
        </DropdownMenuItem>
      </DropdownMenuContent>
    </DropdownMenu>
  );
}

const TABS: { href: string; label: string; icon: LucideIcon }[] = [
  { href: "/dashboard", label: "Home", icon: Home },
  { href: "/learn", label: "Learn", icon: BookOpen },
  { href: "/veda", label: "Veda", icon: Sparkles },
  { href: "/interview", label: "Interview", icon: MessagesSquare },
  { href: "/profile", label: "Profile", icon: UserRound },
];

/**
 * Reads the pathname inside Suspense. With Cache Components, a route whose dynamic param isn't known at
 * build time (e.g. /veda/interview/[id]) can't resolve usePathname() while prerendering; the fallback
 * renders the same markup with no active link, so the rest of the shell stays static.
 */
function PathAware({ children }: { children: (pathname: string) => ReactNode }) {
  return <Suspense fallback={children("")}>{<WithPathname>{children}</WithPathname>}</Suspense>;
}
function WithPathname({ children }: { children: (pathname: string) => ReactNode }) {
  return <>{children(usePathname())}</>;
}

function BottomTabs({ pathname }: { pathname: string }) {
  return (
    <nav aria-label="Mobile" className="fixed inset-x-0 bottom-0 z-40 grid grid-cols-5 border-t-3 border-outline bg-background md:hidden">
      {TABS.map(({ href, label, icon: Icon }) => {
        const active = isActive(pathname, href);
        return (
          <Link
            key={href}
            href={href}
            aria-current={active ? "page" : undefined}
            className={cn("flex h-16 flex-col items-center justify-center gap-1 text-xs font-bold", active && "bg-highlight text-on-accent")}
          >
            <Icon className="size-5" aria-hidden="true" />
            {label}
          </Link>
        );
      })}
    </nav>
  );
}

const titleOf = (pathname: string) => (pathname ? (TITLES.find(([p]) => pathname === p || pathname.startsWith(`${p}/`))?.[1] ?? "") : "");

export function AppShell({ children }: { children: ReactNode }) {
  const [collapsed, setCollapsed] = useState(false);

  return (
    <div className="flex min-h-dvh">
      <aside
        className={cn(
          "sticky top-0 hidden h-dvh shrink-0 flex-col gap-2 overflow-y-auto border-r-3 border-outline bg-sidebar p-3 transition-[width] duration-250 md:flex",
          collapsed ? "w-16" : "w-60"
        )}
      >
        <div className={cn("mb-3 flex items-center", collapsed ? "h-12 px-1" : "justify-center pt-1")}>
          {collapsed ? <LogoMark className="size-9" /> : <LogoFull className="w-44" />}
        </div>
        <nav aria-label="App" className="flex flex-col gap-1.5">
          <PathAware>
            {(pathname) =>
              APP_NAV.map((item) => {
            const Icon = ICONS[item.icon];
            const active = isActive(pathname, item.href);
            return (
              <Link
                key={item.href}
                href={item.href}
                aria-current={active ? "page" : undefined}
                title={collapsed ? item.label : undefined}
                className={navLinkClass(active)}
              >
                <Icon className="size-5 shrink-0" aria-hidden="true" />
                <span className={cn(collapsed && "sr-only")}>{item.label}</span>
                {"ai" in item && item.ai && !collapsed ? (
                  <span className="ink-2 ml-auto rounded-full bg-veda px-2 text-xs font-bold text-veda-foreground">AI</span>
                ) : null}
              </Link>
            );
              })
            }
          </PathAware>
          <Suspense fallback={null}>
            <TeacherLink collapsed={collapsed} />
          </Suspense>
        </nav>
        <div className="mt-auto flex flex-col gap-3">
          <Suspense fallback={<div className="h-12 animate-pulse rounded-lg bg-muted" />}>
            <UserCard collapsed={collapsed} />
          </Suspense>
          <Button
            variant="ghost"
            size="icon-sm"
            onClick={() => setCollapsed((c) => !c)}
            aria-label={collapsed ? "Expand sidebar" : "Collapse sidebar"}
            aria-expanded={!collapsed}
          >
            {collapsed ? <PanelLeftOpen className="size-5" /> : <PanelLeftClose className="size-5" />}
          </Button>
        </div>
      </aside>

      <div className="flex min-w-0 flex-1 flex-col">
        <header className="sticky top-0 z-30 flex h-16 items-center justify-between gap-4 border-b-3 border-outline bg-background/85 px-4 backdrop-blur-md sm:px-8">
          <span className="flex items-center gap-3">
            <LogoWordmark className="md:hidden" />
            <span className="hidden font-display text-xl font-extrabold sm:inline md:inline">
              <PathAware>{(pathname) => titleOf(pathname)}</PathAware>
            </span>
          </span>
          <div className="flex items-center gap-3">
            <ThemeToggle />
            <Suspense fallback={<div className="size-11 animate-pulse rounded-full bg-muted" />}>
              <UserMenu />
            </Suspense>
          </div>
        </header>
        <main id="main" className="flex-1 px-4 pt-8 pb-28 sm:px-8 md:pb-12">
          {children}
        </main>
      </div>
      <PathAware>{(pathname) => <BottomTabs pathname={pathname} />}</PathAware>
    </div>
  );
}
