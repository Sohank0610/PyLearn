"use client";

import { createContext, use } from "react";
import type { Progress, ProgressActions } from "@/lib/progress";

export type TopicCtx = {
  unit: number;
  slug: string;
  title: string;
  email: string;
  progress: Progress | null;
  actions: ProgressActions;
  fontSize: 13 | 14 | 16;
};

export const TopicContext = createContext<TopicCtx | null>(null);

export function useTopic(): TopicCtx {
  const ctx = use(TopicContext);
  if (!ctx) throw new Error("useTopic must be used inside <TopicView>");
  return ctx;
}

/** Per-user keys for topic-page extras that are not part of the progress score. */
export const extraKey = (email: string, name: string) => `pylearn:${email}:${name}`;
