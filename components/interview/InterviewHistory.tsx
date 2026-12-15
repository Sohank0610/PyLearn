"use client";

import Link from "next/link";
import { History, Mic, Trash2 } from "lucide-react";
import { cn } from "@/lib/utils";
import { deleteInterview, useInterviews } from "@/lib/settings";
import { LEVEL_LABEL, TYPE_LABEL, scoreTone } from "@/lib/veda/interviewTypes";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import type { ClientUser } from "@/components/auth/UserProvider";

const STATUS = {
  completed: { label: "Completed", cls: "bg-success-soft" },
  abandoned: { label: "Left early", cls: "bg-warning-soft" },
  in_progress: { label: "Paused", cls: "bg-veda/15" },
} as const;

export function InterviewHistory({ user }: { user: ClientUser }) {
  const { interviews } = useInterviews(user.email);

  return (
    <div className="mx-auto w-full max-w-5xl space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="flex items-center gap-2 text-3xl sm:text-4xl">
          <History className="size-7 text-veda" aria-hidden="true" /> Interview history
        </h1>
        <Button asChild variant="veda">
          <Link href="/veda/interview">
            <Mic aria-hidden="true" /> New interview
          </Link>
        </Button>
      </div>

      {interviews === null ? (
        <Skeleton className="h-64 rounded-2xl" />
      ) : interviews.length === 0 ? (
        <div className="ink space-y-3 rounded-2xl bg-card p-8 text-center shadow-hard">
          <p className="text-xl font-bold">No mock interviews yet.</p>
          <p className="text-muted-foreground">Veda asks, scores each answer 0 to 10 and gives you a report card.</p>
          <Button asChild variant="highlight">
            <Link href="/veda/interview">Take your first interview</Link>
          </Button>
        </div>
      ) : (
        <div className="ink overflow-x-auto rounded-2xl bg-card shadow-hard">
          <table className="w-full min-w-[640px] text-sm">
            <caption className="sr-only">Your past mock interviews, newest first</caption>
            <thead className="border-b-3 border-outline bg-surface text-left">
              <tr>
                <th scope="col" className="px-4 py-3">Date</th>
                <th scope="col" className="px-4 py-3">Scope</th>
                <th scope="col" className="px-4 py-3">Level</th>
                <th scope="col" className="px-4 py-3">Score</th>
                <th scope="col" className="px-4 py-3">Status</th>
                <th scope="col" className="px-4 py-3 text-right">Actions</th>
              </tr>
            </thead>
            <tbody>
              {interviews.map((r) => (
                <tr key={r.id} className="border-b-2 border-border last:border-0">
                  <td className="px-4 py-3 whitespace-nowrap">
                    {new Date(r.date).toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" })}
                  </td>
                  <td className="px-4 py-3">
                    {r.n} {TYPE_LABEL[r.settings.type]} on {r.scopeLabel}
                    {r.demo ? <span className="ml-1 text-xs text-muted-foreground">(demo)</span> : null}
                  </td>
                  <td className="px-4 py-3">{LEVEL_LABEL[r.settings.level]}</td>
                  <td className="px-4 py-3">
                    {r.status === "in_progress" ? (
                      "–"
                    ) : (
                      <span className={cn("ink-2 rounded-full px-2.5 py-0.5 font-bold", scoreTone(r.overall))}>{r.overall === null ? "–" : r.overall.toFixed(1)}</span>
                    )}
                  </td>
                  <td className="px-4 py-3">
                    <span className={cn("ink-2 rounded-full px-2.5 py-0.5 text-xs font-bold", STATUS[r.status].cls)}>{STATUS[r.status].label}</span>
                  </td>
                  <td className="px-4 py-3">
                    <div className="flex justify-end gap-2">
                      <Button asChild size="xs" variant={r.status === "in_progress" ? "veda" : "secondary"}>
                        <Link href={r.status === "in_progress" ? `/veda/interview/${r.id}` : `/veda/interview/${r.id}/report`}>
                          {r.status === "in_progress" ? "Resume" : "View"}
                        </Link>
                      </Button>
                      <Button
                        type="button"
                        size="xs"
                        variant="secondary"
                        aria-label={`Delete the interview from ${new Date(r.date).toLocaleDateString("en-IN")}`}
                        onClick={() => {
                          if (window.confirm("Delete this interview from your history?")) deleteInterview(user.email, r.id);
                        }}
                      >
                        <Trash2 aria-hidden="true" /> Delete
                      </Button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
