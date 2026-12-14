"use client";

import { useEffect, useMemo } from "react";
import { ALL_TOPICS, UNITS, type Topic } from "./syllabus";
import { readStore, removeStore, storeKey, useStore, writeStore } from "./localStore";

export type TopicProgress = {
  theoryRead: boolean;
  /** example titles run at least once */
  examplesRun: string[];
  practice: { [qIndex: number]: { correct: boolean; at: string } };
  codingSolved: string[];
  interviewViewed: number;
  /** ISO time */
  lastVisited: string;
};

export type Progress = {
  v: 1;
  /** key: "1/looping" */
  topics: Record<string, TopicProgress>;
  streak: { count: number; lastDay: string };
  xp: number;
};

export const PRACTICE_PER_TOPIC = 10;
export const CODING_PER_TOPIC = 3;
export const XP = { example: 5, practice: 10, coding: 30, interview: 50 } as const;

export const emptyProgress = (): Progress => ({ v: 1, topics: {}, streak: { count: 0, lastDay: "" }, xp: 0 });
const emptyTopic = (): TopicProgress => ({
  theoryRead: false,
  examplesRun: [],
  practice: {},
  codingSolved: [],
  interviewViewed: 0,
  lastVisited: "",
});

export function isProgress(v: unknown): v is Progress {
  if (!v || typeof v !== "object") return false;
  const p = v as Partial<Progress>;
  return p.v === 1 && typeof p.xp === "number" && !!p.topics && typeof p.topics === "object" && !!p.streak;
}

export const topicKey = (unit: number, slug: string) => `${unit}/${slug}`;

/** Local calendar day, e.g. "2026-12-14". */
export function localDay(d = new Date()): string {
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, "0");
  const day = String(d.getDate()).padStart(2, "0");
  return `${y}-${m}-${day}`;
}

function bumpStreak(streak: Progress["streak"], now = new Date()): Progress["streak"] {
  const today = localDay(now);
  if (streak.lastDay === today) return streak;
  const yesterday = new Date(now);
  yesterday.setDate(now.getDate() - 1);
  const count = streak.lastDay === localDay(yesterday) ? streak.count + 1 : 1;
  return { count, lastDay: today };
}

// ---------- pure calculations ----------

export function practiceCorrect(tp: TopicProgress | undefined): number {
  return tp ? Object.values(tp.practice).filter((a) => a.correct).length : 0;
}

/** theory 20% + at least 2 examples run 20% + practice score x 30% + coding solved/3 x 30% */
export function topicPercentOf(tp: TopicProgress | undefined): number {
  if (!tp) return 0;
  const theory = tp.theoryRead ? 20 : 0;
  const examples = tp.examplesRun.length >= 2 ? 20 : 0;
  const practice = (Math.min(practiceCorrect(tp), PRACTICE_PER_TOPIC) / PRACTICE_PER_TOPIC) * 30;
  const coding = (Math.min(tp.codingSolved.length, CODING_PER_TOPIC) / CODING_PER_TOPIC) * 30;
  return Math.round(theory + examples + practice + coding);
}

export function unitPercentOf(p: Progress, unit: number): number {
  const u = UNITS.find((x) => x.number === unit);
  if (!u) return 0;
  const sum = u.topics.reduce((s, t) => s + topicPercentOf(p.topics[topicKey(t.unit, t.slug)]), 0);
  return Math.round(sum / u.topics.length);
}

export function overallPercentOf(p: Progress): number {
  const sum = ALL_TOPICS.reduce((s, t) => s + topicPercentOf(p.topics[topicKey(t.unit, t.slug)]), 0);
  return Math.round(sum / ALL_TOPICS.length);
}

export function topicsCompletedOf(p: Progress): number {
  return ALL_TOPICS.filter((t) => topicPercentOf(p.topics[topicKey(t.unit, t.slug)]) === 100).length;
}

export function lastVisitedTopic(p: Progress): Topic | undefined {
  let best: { t: Topic; at: string } | undefined;
  for (const t of ALL_TOPICS) {
    const at = p.topics[topicKey(t.unit, t.slug)]?.lastVisited;
    if (at && (!best || at > best.at)) best = { t, at };
  }
  return best?.t;
}

/** Topics with practice answers, newest first, with score out of 10. */
export function recentPractice(p: Progress, limit = 5): { topic: Topic; score: number; at: string }[] {
  return ALL_TOPICS.flatMap((t) => {
    const tp = p.topics[topicKey(t.unit, t.slug)];
    const answers = tp ? Object.values(tp.practice) : [];
    if (!answers.length) return [];
    const at = answers.reduce((m, a) => (a.at > m ? a.at : m), "");
    return [{ topic: t, score: practiceCorrect(tp), at }];
  })
    .sort((a, b) => b.at.localeCompare(a.at))
    .slice(0, limit);
}

// ---------- mutations (read-modify-write on localStorage) ----------

function update(email: string, unit: number, slug: string, change: (tp: TopicProgress, p: Progress) => number) {
  const key = storeKey(email, "progress");
  const p = readStore(key, emptyProgress, isProgress);
  const k = topicKey(unit, slug);
  const tp: TopicProgress = { ...emptyTopic(), ...p.topics[k] };
  tp.examplesRun = [...tp.examplesRun];
  tp.practice = { ...tp.practice };
  tp.codingSolved = [...tp.codingSolved];
  const gained = change(tp, p);
  writeStore<Progress>(key, { ...p, topics: { ...p.topics, [k]: tp }, xp: p.xp + gained, streak: bumpStreak(p.streak) });
}

export function createProgressActions(email: string) {
  return {
    markTheoryRead(unit: number, slug: string) {
      update(email, unit, slug, (tp) => {
        tp.theoryRead = true;
        return 0;
      });
    },
    recordExampleRun(unit: number, slug: string, exampleTitle: string) {
      update(email, unit, slug, (tp) => {
        if (tp.examplesRun.includes(exampleTitle)) return 0;
        tp.examplesRun.push(exampleTitle);
        return XP.example;
      });
    },
    recordPractice(unit: number, slug: string, qIndex: number, correct: boolean) {
      update(email, unit, slug, (tp) => {
        const firstCorrect = correct && !tp.practice[qIndex]?.correct;
        tp.practice[qIndex] = { correct: correct || !!tp.practice[qIndex]?.correct, at: new Date().toISOString() };
        return firstCorrect ? XP.practice : 0;
      });
    },
    recordCodingSolved(unit: number, slug: string, problemId: string) {
      update(email, unit, slug, (tp) => {
        if (tp.codingSolved.includes(problemId)) return 0;
        tp.codingSolved.push(problemId);
        return XP.coding;
      });
    },
    recordInterviewViewed(unit: number, slug: string) {
      update(email, unit, slug, (tp) => {
        tp.interviewViewed += 1;
        return 0;
      });
    },
    recordVisit(unit: number, slug: string) {
      update(email, unit, slug, (tp) => {
        tp.lastVisited = new Date().toISOString();
        return 0;
      });
    },
    /** +50 XP for a finished mock interview (called by phase 7). */
    recordInterviewFinished() {
      const key = storeKey(email, "progress");
      const p = readStore(key, emptyProgress, isProgress);
      writeStore<Progress>(key, { ...p, xp: p.xp + XP.interview, streak: bumpStreak(p.streak) });
    },
    reset() {
      removeStore(storeKey(email, "progress"));
    },
  };
}

export type ProgressActions = ReturnType<typeof createProgressActions>;

declare global {
  interface Window {
    /** Debug handle for the demo: e.g. pylearn.recordExampleRun(1, "looping", "Sum of marks") */
    pylearn?: ProgressActions & { email: string };
  }
}

/** Progress for the signed-in user. `progress` is null until hydrated (render a skeleton). */
export function useProgress(email: string) {
  const progress = useStore(storeKey(email, "progress"), emptyProgress, isProgress);
  const actions = useMemo(() => createProgressActions(email), [email]);

  useEffect(() => {
    window.pylearn = { ...actions, email };
    return () => {
      if (window.pylearn?.email === email) delete window.pylearn;
    };
  }, [actions, email]);

  return useMemo(
    () => ({
      progress,
      ...actions,
      topicPercent: (unit: number, slug: string) => (progress ? topicPercentOf(progress.topics[topicKey(unit, slug)]) : 0),
      unitPercent: (unit: number) => (progress ? unitPercentOf(progress, unit) : 0),
      overallPercent: () => (progress ? overallPercentOf(progress) : 0),
    }),
    [progress, actions]
  );
}
