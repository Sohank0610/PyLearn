"use client";

import { readStore, removeStore, storeKey, useStore, writeStore } from "./localStore";
import type { InterviewReport } from "./veda/interviewTypes";

export type Settings = { v: 1; codeFontSize: 13 | 14 | 16; vedaStyle: "short" | "detailed" };
export const defaultSettings = (): Settings => ({ v: 1, codeFontSize: 14, vedaStyle: "short" });
export const isSettings = (v: unknown): v is Settings =>
  !!v && typeof v === "object" && (v as Settings).v === 1 && [13, 14, 16].includes((v as Settings).codeFontSize);

export function useSettings(email: string) {
  const settings = useStore(storeKey(email, "settings"), defaultSettings, isSettings);
  const save = (patch: Partial<Settings>) =>
    writeStore<Settings>(storeKey(email, "settings"), { ...(settings ?? defaultSettings()), ...patch, v: 1 });
  return { settings, save };
}

/**
 * Mock interview history (phase 7): `pylearn:{email}:interviews`, newest first, last 30 kept.
 * A record is the report from the server plus "in_progress" for an interview that was paused.
 */
export type InterviewRecord = Omit<InterviewReport, "status"> & { status: InterviewReport["status"] | "in_progress" };
const MAX_INTERVIEWS = 30;
const emptyInterviews = (): InterviewRecord[] => [];
const isInterviews = (v: unknown): v is InterviewRecord[] =>
  Array.isArray(v) && v.every((r) => r && typeof r === "object" && typeof r.id === "string" && typeof r.date === "string" && Array.isArray(r.questions));

export function readInterviews(email: string): InterviewRecord[] {
  return readStore(storeKey(email, "interviews"), emptyInterviews, isInterviews);
}

/** Insert or replace one record (by id), newest first. A completed record is never downgraded. */
export function saveInterview(email: string, rec: InterviewRecord) {
  const list = readInterviews(email);
  const old = list.find((r) => r.id === rec.id);
  if (old?.status === "completed" && rec.status !== "completed") return;
  const next = [rec, ...list.filter((r) => r.id !== rec.id)].sort((a, b) => b.date.localeCompare(a.date)).slice(0, MAX_INTERVIEWS);
  writeStore(storeKey(email, "interviews"), next);
}

export function deleteInterview(email: string, id: string) {
  writeStore(storeKey(email, "interviews"), readInterviews(email).filter((r) => r.id !== id));
}

export function useInterviews(email: string) {
  const interviews = useStore(storeKey(email, "interviews"), emptyInterviews, isInterviews);
  return { interviews, clear: () => removeStore(storeKey(email, "interviews")) };
}
