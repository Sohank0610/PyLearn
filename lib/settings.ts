"use client";

import { removeStore, storeKey, useStore, writeStore } from "./localStore";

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

/** Mock interview history (filled by phase 7). Only the count is read before then. */
export type InterviewRecord = { id: string; date: string; overall: number | null; status: "completed" | "abandoned" };
const emptyInterviews = (): InterviewRecord[] => [];
const isInterviews = (v: unknown): v is InterviewRecord[] => Array.isArray(v);

export function useInterviews(email: string) {
  const interviews = useStore(storeKey(email, "interviews"), emptyInterviews, isInterviews);
  return { interviews, clear: () => removeStore(storeKey(email, "interviews")) };
}
