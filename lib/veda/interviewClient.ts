"use client";

import type { InterviewSettings } from "./interviewTypes";

export type ApiResult<T> =
  | { ok: true; data: T; notice: string | null }
  | { ok: false; status: number; error: string; retryAfterSec?: number; reason?: string; network?: boolean };

/** POST to /api/veda/interview. Network failures come back as { ok: false, network: true }, never thrown. */
export async function interviewApi<T>(body: Record<string, unknown>): Promise<ApiResult<T>> {
  let res: Response;
  try {
    res = await fetch("/api/veda/interview", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) });
  } catch {
    return { ok: false, status: 0, error: "network", network: true };
  }
  const data = (await res.json().catch(() => ({}))) as Record<string, unknown>;
  if (!res.ok) {
    return {
      ok: false,
      status: res.status,
      error: String(data.error ?? "server_error"),
      retryAfterSec: typeof data.retryAfterSec === "number" ? data.retryAfterSec : undefined,
      reason: typeof data.reason === "string" ? data.reason : undefined,
      network: res.status >= 500,
    };
  }
  return { ok: true, data: data as T, notice: res.headers.get("x-veda-mode") === "demo" ? res.headers.get("x-veda-notice") : null };
}

/** Query string for the setup page ("Retake with same settings", the topic page button). */
export function setupHref(s: Partial<InterviewSettings>): string {
  const q = new URLSearchParams();
  if (s.scope) q.set("scope", s.scope);
  if (s.unit) q.set("unit", String(s.unit));
  if (s.topic) q.set("topic", s.topic);
  if (s.level) q.set("level", s.level);
  if (s.count) q.set("count", String(s.count));
  if (s.type) q.set("type", s.type);
  if (s.timer !== undefined) q.set("timer", s.timer ? "1" : "0");
  return `/veda/interview?${q.toString()}`;
}

export const draftKey = (email: string, id: string) => `pylearn:${email}:interview-draft:${id}`;
