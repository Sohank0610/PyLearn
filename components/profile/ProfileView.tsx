"use client";

import { useState } from "react";
import { useTheme } from "next-themes";
import { toast } from "sonner";
import { LogOut, RotateCcw, Trash2 } from "lucide-react";
import type { ClientUser } from "@/components/auth/UserProvider";
import { useLogout } from "@/components/auth/useLogout";
import { useProgress } from "@/lib/progress";
import { useInterviews, useSettings, type Settings } from "@/lib/settings";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import {
  Dialog,
  DialogClose,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";

function Segmented<T extends string | number>({
  legend,
  value,
  options,
  onChange,
}: {
  legend: string;
  value: T;
  options: { value: T; label: string }[];
  onChange: (v: T) => void;
}) {
  return (
    <fieldset className="flex flex-col gap-2.5">
      <legend className="mb-2.5 text-xs font-bold tracking-widest uppercase">{legend}</legend>
      <div className="flex flex-wrap gap-2.5">
        {options.map((o) => (
          <button
            key={String(o.value)}
            type="button"
            aria-pressed={o.value === value}
            onClick={() => onChange(o.value)}
            className={cn(
              "ink h-11 cursor-pointer rounded-md bg-surface px-4 font-bold",
              o.value === value && "bg-highlight text-on-accent shadow-hard-sm"
            )}
          >
            {o.label}
          </button>
        ))}
      </div>
    </fieldset>
  );
}

function ConfirmDialog({
  open,
  onOpenChange,
  title,
  description,
  confirmLabel,
  onConfirm,
}: {
  open: boolean;
  onOpenChange: (o: boolean) => void;
  title: string;
  description: string;
  confirmLabel: string;
  onConfirm: () => void;
}) {
  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="ink rounded-2xl bg-card shadow-hard-lg">
        <DialogHeader>
          <DialogTitle className="font-display text-2xl">{title}</DialogTitle>
          <DialogDescription>{description}</DialogDescription>
        </DialogHeader>
        <DialogFooter className="gap-3">
          <DialogClose asChild>
            <Button variant="secondary">Cancel</Button>
          </DialogClose>
          <Button
            variant="destructive"
            onClick={() => {
              onConfirm();
              onOpenChange(false);
            }}
          >
            {confirmLabel}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

export function ProfileView({ user }: { user: ClientUser }) {
  const { theme, setTheme } = useTheme();
  const { settings, save } = useSettings(user.email);
  const { reset } = useProgress(user.email);
  const { interviews, clear } = useInterviews(user.email);
  const logout = useLogout();
  const [confirm, setConfirm] = useState<"progress" | "interviews" | null>(null);

  return (
    <div className="mx-auto flex max-w-3xl flex-col gap-7">
      <h1 className="text-5xl">Profile</h1>

      <section aria-label="Account" className="ink flex flex-wrap items-center gap-6 rounded-2xl bg-card p-7 shadow-hard-lg">
        <span className="ink flex size-24 items-center justify-center rounded-full bg-primary font-display text-4xl font-extrabold text-on-accent shadow-hard">
          {user.avatar}
        </span>
        <dl className="grid gap-1">
          <dt className="sr-only">Name</dt>
          <dd className="font-display text-3xl font-extrabold">{user.name}</dd>
          <dt className="sr-only">Email</dt>
          <dd className="font-mono">{user.email}</dd>
          <dt className="sr-only">Role and level</dt>
          <dd className="mt-1 flex flex-wrap gap-2 text-xs font-bold">
            <span className="ink-2 rounded-full bg-highlight px-3 py-0.5 text-on-accent capitalize">{user.role}</span>
            <span className="ink-2 rounded-full bg-surface px-3 py-0.5 capitalize">{user.level}</span>
            <span className="ink-2 rounded-full bg-surface px-3 py-0.5">Demo account · read only</span>
          </dd>
        </dl>
      </section>

      <section aria-labelledby="settings-title" className="ink flex flex-col gap-6 rounded-2xl bg-card p-7 shadow-hard-lg">
        <h2 id="settings-title" className="text-2xl">
          Settings
        </h2>
        {settings ? (
          <>
            <Segmented
              legend="Theme"
              value={(theme ?? "system") as "light" | "dark" | "system"}
              options={[
                { value: "light", label: "Light" },
                { value: "dark", label: "Dark" },
                { value: "system", label: "System" },
              ]}
              onChange={setTheme}
            />
            <Segmented<Settings["codeFontSize"]>
              legend="Code font size"
              value={settings.codeFontSize}
              options={[
                { value: 13, label: "13 px" },
                { value: 14, label: "14 px" },
                { value: 16, label: "16 px" },
              ]}
              onChange={(v) => save({ codeFontSize: v })}
            />
            <Segmented<Settings["vedaStyle"]>
              legend="Veda answer style"
              value={settings.vedaStyle}
              options={[
                { value: "short", label: "Short" },
                { value: "detailed", label: "Detailed" },
              ]}
              onChange={(v) => save({ vedaStyle: v })}
            />
            <p className="text-sm text-muted-foreground">Saved in this browser for this demo account only.</p>
          </>
        ) : (
          <Skeleton className="h-56 rounded-xl" />
        )}
      </section>

      <section aria-labelledby="danger-title" className="ink flex flex-col gap-4 rounded-2xl bg-danger-soft p-7 shadow-hard-lg">
        <h2 id="danger-title" className="text-2xl">
          Danger zone
        </h2>
        <p>Resetting clears your progress, XP and streak on this browser. Interview history is cleared separately.</p>
        <div className="flex flex-wrap gap-4">
          <Button variant="destructive" onClick={() => setConfirm("progress")}>
            <RotateCcw aria-hidden="true" /> Reset my progress
          </Button>
          <Button variant="secondary" onClick={() => setConfirm("interviews")} disabled={!interviews?.length}>
            <Trash2 aria-hidden="true" /> Clear interview history
          </Button>
          <Button variant="ink" onClick={() => void logout()}>
            <LogOut aria-hidden="true" /> Log out
          </Button>
        </div>
      </section>

      <ConfirmDialog
        open={confirm === "progress"}
        onOpenChange={(o) => setConfirm(o ? "progress" : null)}
        title={`Reset all progress for ${user.name}?`}
        description="Your progress, XP and streak on this browser are deleted. This can't be undone."
        confirmLabel="Yes, reset"
        onConfirm={() => {
          reset();
          toast.success("Progress reset");
        }}
      />
      <ConfirmDialog
        open={confirm === "interviews"}
        onOpenChange={(o) => setConfirm(o ? "interviews" : null)}
        title="Clear interview history?"
        description="All saved mock interview reports on this browser are deleted. This can't be undone."
        confirmLabel="Yes, clear"
        onConfirm={() => {
          clear();
          toast.success("Interview history cleared");
        }}
      />
    </div>
  );
}
