import { z } from "zod";

/** Shared by /api/veda/interview and the interview pages. Nothing secret: this ships to the browser. */

export const SCOPES = ["topic", "unit", "all"] as const;
export const LEVELS = ["fresher", "intermediate", "advanced"] as const;
export const QTYPES = ["theory", "coding", "mixed"] as const;
export const COUNTS = [5, 10, 15] as const;

export type InterviewLevel = (typeof LEVELS)[number];
export type QuestionLevel = "basic" | "intermediate" | "advanced";

export const LEVEL_LABEL: Record<InterviewLevel, string> = { fresher: "Fresher", intermediate: "Intermediate", advanced: "Advanced" };
export const TYPE_LABEL: Record<(typeof QTYPES)[number], string> = { theory: "Theory", coding: "Coding", mixed: "Mixed" };

export const settingsSchema = z
  .object({
    scope: z.enum(SCOPES),
    unit: z.number().int().min(1).max(5).optional(),
    topic: z.string().regex(/^[a-z0-9-]{1,60}$/).optional(),
    level: z.enum(LEVELS),
    count: z.union([z.literal(5), z.literal(10), z.literal(15)]),
    type: z.enum(QTYPES),
    timer: z.boolean(),
  })
  .refine((s) => s.scope === "all" || s.unit !== undefined, { message: "unit required" })
  .refine((s) => s.scope !== "topic" || !!s.topic, { message: "topic required" });
export type InterviewSettings = z.infer<typeof settingsSchema>;

export const THEORY_SECONDS = 120;
export const CODING_SECONDS = 300;
export const MAX_ANSWER_CHARS = 3_000;

/** What the browser sees of a question: no ideal answer, no solution, no hidden tests. */
export type PublicQuestion = {
  index: number;
  kind: "theory" | "coding";
  unit: number;
  slug: string;
  topicTitle: string;
  level: QuestionLevel;
  text: string;
  coding?: {
    title: string;
    statement: string;
    functionName: string;
    starter: string;
    visibleTests: { input: string; output: string }[];
    hiddenCount: number;
  };
};

export type TestSummary = { passed: number; total: number; failedVisible: string[] };

export type Criteria = { correctness: number; clarity: number; codeQuality: number | null; edgeCases: number };

/** One scored question, as stored in the report and history (ideal answers only after scoring). */
export type QuestionResult = {
  index: number;
  kind: "theory" | "coding";
  unit: number;
  slug: string;
  topicTitle: string;
  level: QuestionLevel;
  question: string;
  /** the student's answers: main answer then follow-up answers, with Veda's follow-up questions */
  turns: { role: "veda" | "student"; text: string }[];
  code?: string;
  tests?: TestSummary;
  score: number | null;
  criteria: Criteria | null;
  strengths: string[];
  gaps: string[];
  idealAnswer: string;
  practiceNext: string[];
  timedOut?: boolean;
};

export type InterviewReport = {
  id: string;
  date: string;
  settings: InterviewSettings;
  scopeLabel: string;
  n: number;
  demo: boolean;
  status: "completed" | "abandoned";
  durationSec: number;
  overall: number | null;
  criteriaAvg: { correctness: number | null; clarity: number | null; codeQuality: number | null; edgeCases: number | null };
  perTopic: { unit: number; slug: string; title: string; avg: number; count: number }[];
  questions: QuestionResult[];
};

/** The chat as rebuilt for a reload (no hidden data). */
export type ChatLine = { role: "veda" | "student"; text: string; score?: number | null; index: number };

export type InterviewState = {
  id: string;
  settings: InterviewSettings;
  scopeLabel: string;
  n: number;
  demo: boolean;
  status: "active" | "completed" | "abandoned";
  current: number;
  question: PublicQuestion | null;
  chat: ChatLine[];
  /** seconds left on the current question's clock, null when the timer is off */
  secondsLeft: number | null;
  awaitingTests: boolean;
};

export type AnswerResponse =
  | { kind: "followup"; text: string; chat: ChatLine[] }
  | { kind: "score"; index: number; score: number | null; chat: ChatLine[]; next: PublicQuestion | null; done: boolean; secondsLeft: number | null };

export const answerSchema = z.object({
  action: z.literal("answer"),
  id: z.string().uuid(),
  index: z.number().int().min(0).max(14),
  text: z.string().max(MAX_ANSWER_CHARS).default(""),
  code: z.string().max(6_000).optional(),
  tests: z.object({ passed: z.number().int().min(0), total: z.number().int().min(0), failedVisible: z.array(z.string().max(300)).max(10) }).optional(),
  timedOut: z.boolean().optional(),
});

export const requestSchema = z.discriminatedUnion("action", [
  z.object({ action: z.literal("start"), settings: settingsSchema }),
  z.object({ action: z.literal("state"), id: z.string().uuid() }),
  answerSchema,
  z.object({ action: z.literal("tests"), id: z.string().uuid(), index: z.number().int().min(0).max(14), code: z.string().max(6_000) }),
  z.object({ action: z.literal("finish"), id: z.string().uuid() }),
  z.object({ action: z.literal("abandon"), id: z.string().uuid() }),
]);
export type InterviewRequest = z.infer<typeof requestSchema>;

export const verdict = (score: number | null) =>
  score === null ? "Not scored" : score >= 7.5 ? "Interview ready" : score >= 5 ? "Getting there" : "Needs practice";

export const scoreTone = (score: number | null) =>
  score === null ? "bg-surface text-foreground" : score >= 7.5 ? "bg-success text-on-accent" : score >= 5 ? "bg-highlight text-on-accent" : "bg-destructive text-on-accent";

export function scopeLabelOf(s: Pick<InterviewSettings, "scope" | "unit">, topicTitle?: string): string {
  const roman = ["", "I", "II", "III", "IV", "V"];
  if (s.scope === "all") return "the whole syllabus";
  if (s.scope === "unit") return `Unit ${roman[s.unit ?? 1]}`;
  return topicTitle ?? "one topic";
}
