"use client";

import { useEffect, useState, useTransition } from "react";
import { useRouter } from "next/navigation";
import { signIn } from "next-auth/react";
import { toast } from "sonner";
import { Eye, EyeOff, GraduationCap, Loader2, Presentation, ShieldCheck, type LucideIcon } from "lucide-react";
import { DEMO_ACCOUNTS, DEMO_PASSWORD } from "@/lib/design";
import { safeNext } from "@/lib/safeNext";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

const MAX_FAILS = 5;
const LOCK_SECONDS = 30;
const ICON: Record<(typeof DEMO_ACCOUNTS)[number]["role"], LucideIcon> = {
  Student: GraduationCap,
  Teacher: Presentation,
  Admin: ShieldCheck,
};
const FILL: Record<(typeof DEMO_ACCOUNTS)[number]["role"], string> = {
  Student: "bg-primary",
  Teacher: "bg-teal",
  Admin: "bg-highlight",
};

export function LoginForm() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [shakeKey, setShakeKey] = useState(0);
  const [fails, setFails] = useState(0);
  const [secondsLeft, setSecondsLeft] = useState(0);
  const [pendingEmail, setPendingEmail] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  // Countdown while the form is locked after 5 failures.
  const locked = secondsLeft > 0;
  useEffect(() => {
    if (!locked) return;
    const id = window.setInterval(() => {
      setSecondsLeft((s) => {
        if (s <= 1) {
          setFails(0);
          return 0;
        }
        return s - 1;
      });
    }, 1000);
    return () => window.clearInterval(id);
  }, [locked]);

  const busy = isPending || locked;

  function fail(message: string) {
    setError(message);
    setShakeKey((k) => k + 1);
    const count = fails + 1;
    setFails(count);
    if (count >= MAX_FAILS) setSecondsLeft(LOCK_SECONDS);
  }

  function login(loginEmail: string, loginPassword: string) {
    if (busy) return;
    setError(null);
    setPendingEmail(loginEmail);
    startTransition(async () => {
      const res = await signIn("credentials", { email: loginEmail, password: loginPassword, redirect: false });
      setPendingEmail(null);
      if (!res || res.error) {
        if (res?.code === "rate_limited") {
          setError("Too many sign-in attempts from your network. Wait a minute and try again.");
          setShakeKey((k) => k + 1);
          return;
        }
        fail(`Those credentials don't match a demo account. Password for all demo accounts is ${DEMO_PASSWORD}.`);
        return;
      }
      const name = DEMO_ACCOUNTS.find((a) => a.email === loginEmail.trim().toLowerCase())?.name ?? "demo user";
      toast.success(`Signed in as ${name}`);
      // Read ?next= at click time (not useSearchParams) so the form can render in the static HTML.
      router.push(safeNext(new URLSearchParams(window.location.search).get("next")));
      router.refresh();
    });
  }

  return (
    <div className="flex flex-col gap-6">
      <div className="flex flex-col gap-3" role="group" aria-label="One-click demo accounts">
        {DEMO_ACCOUNTS.map((a) => {
          const Icon = ICON[a.role];
          const loading = isPending && pendingEmail === a.email;
          return (
            <Button
              key={a.email}
              type="button"
              disabled={busy}
              onClick={() => login(a.email, DEMO_PASSWORD)}
              className={cn("h-auto min-h-17 justify-start gap-4 px-4 py-3 text-left text-on-accent", FILL[a.role])}
            >
              <span className="ink flex size-11 shrink-0 items-center justify-center rounded-full bg-surface text-foreground">
                {loading ? <Loader2 className="size-5 animate-spin" aria-hidden="true" /> : <Icon className="size-5" aria-hidden="true" />}
              </span>
              <span className="flex min-w-0 flex-col">
                <span className="text-base">Continue as {a.role}</span>
                <span className="truncate font-mono text-xs font-medium">{a.email}</span>
              </span>
            </Button>
          );
        })}
      </div>

      <div className="flex items-center gap-3 text-sm font-medium text-muted-foreground">
        <span className="h-0.75 flex-1 bg-outline" />
        or sign in with email
        <span className="h-0.75 flex-1 bg-outline" />
      </div>

      <form
        key={shakeKey}
        noValidate
        onSubmit={(e) => {
          e.preventDefault();
          login(email, password);
        }}
        className={cn("ink flex flex-col gap-4 rounded-2xl bg-card p-6 shadow-hard", shakeKey > 0 && "animate-shake")}
        aria-describedby={error ? "login-error" : undefined}
      >
        <div className="flex flex-col gap-1.5">
          <Label htmlFor="email" className="font-bold">
            Email
          </Label>
          <Input
            id="email"
            type="email"
            autoComplete="username"
            inputMode="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            disabled={busy}
            aria-invalid={!!error || undefined}
            placeholder="student@pylearn.demo"
            className="ink h-12 rounded-md bg-surface text-base dark:bg-surface"
          />
        </div>
        <div className="flex flex-col gap-1.5">
          <Label htmlFor="password" className="font-bold">
            Password
          </Label>
          <div className="relative">
            <Input
              id="password"
              type={showPassword ? "text" : "password"}
              autoComplete="current-password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              disabled={busy}
              aria-invalid={!!error || undefined}
              className="ink h-12 rounded-md bg-surface pr-24 text-base dark:bg-surface"
            />
            <Button
              type="button"
              variant="secondary"
              size="xs"
              onClick={() => setShowPassword((s) => !s)}
              aria-pressed={showPassword}
              aria-label={showPassword ? "Hide password" : "Show password"}
              className="absolute top-1.5 right-1.5 h-9 shadow-none"
            >
              {showPassword ? <EyeOff aria-hidden="true" /> : <Eye aria-hidden="true" />}
              {showPassword ? "Hide" : "Show"}
            </Button>
          </div>
        </div>

        {error ? (
          <p id="login-error" role="alert" className="ink-2 rounded-lg bg-danger-soft px-3.5 py-3 text-sm leading-relaxed">
            {error}
          </p>
        ) : null}
        {locked ? (
          <p role="status" className="ink-2 rounded-lg bg-warning-soft px-3.5 py-3 text-sm font-bold">
            Too many tries. You can try again in {secondsLeft}s.
          </p>
        ) : null}

        <Button type="submit" variant="ink" disabled={busy}>
          {isPending && pendingEmail === email ? <Loader2 className="animate-spin" aria-hidden="true" /> : null}
          {locked ? `Locked (${secondsLeft}s)` : "Sign in"}
        </Button>
      </form>

      <p className="rounded-xl border-3 border-dashed border-outline px-4 py-3 text-sm text-muted-foreground">
        No sign-up needed. Nothing you do here leaves your browser except messages you send to Veda.
      </p>
    </div>
  );
}
