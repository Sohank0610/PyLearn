import { z } from "zod";

/** Shared between the /api/veda route and the chat UI. No secrets here: this file ships to the browser. */

export const VEDA_ACTIONS = ["chat", "explain", "debug", "hint", "quiz", "eli10"] as const;
export type VedaAction = (typeof VEDA_ACTIONS)[number];

export const MAX_INPUT_CHARS = 2_000;
export const MAX_CODE_CHARS = 6_000;
export const MAX_ERROR_CHARS = 2_000;
export const MAX_BODY_BYTES = 32 * 1024;
export const MAX_MESSAGES = 20;

export const vedaMessageSchema = z.object({
  role: z.enum(["user", "assistant"]),
  content: z.string().max(8_000),
});

export const vedaRequestSchema = z.object({
  mode: z.literal("tutor"),
  action: z.enum(VEDA_ACTIONS),
  messages: z.array(vedaMessageSchema).max(60),
  topic: z.object({ unit: z.number().int().min(1).max(5), slug: z.string().regex(/^[a-z0-9-]{1,60}$/) }).optional(),
  code: z.string().max(MAX_CODE_CHARS).optional(),
  error: z.string().max(MAX_ERROR_CHARS).optional(),
  /** coding problem id: the server looks up its statement (never the solution) */
  problemId: z.string().regex(/^[a-z0-9-]{1,60}$/).optional(),
  style: z.enum(["short", "detailed"]).optional(),
});
export type VedaRequest = z.infer<typeof vedaRequestSchema>;

export const quizSchema = z.object({
  questions: z
    .array(
      z.object({
        q: z.string().min(1),
        options: z.array(z.string().min(1)).length(4),
        answerIndex: z.number().int().min(0).max(3),
        explain: z.string().min(1),
      })
    )
    .length(3),
});
export type VedaQuiz = z.infer<typeof quizSchema>;

/** Pull the quiz JSON out of a reply (tolerates ```json fences or text around it). */
export function parseQuiz(text: string): VedaQuiz | null {
  const start = text.indexOf("{");
  const end = text.lastIndexOf("}");
  if (start < 0 || end <= start) return null;
  try {
    const parsed = quizSchema.safeParse(JSON.parse(text.slice(start, end + 1)));
    return parsed.success ? parsed.data : null;
  } catch {
    return null;
  }
}

/** One chat bubble as stored in localStorage. */
export type ChatMessage = {
  id: string;
  role: "user" | "assistant";
  content: string;
  action?: VedaAction;
  quiz?: VedaQuiz;
  /** quiz answers picked by the student, index per question */
  picked?: (number | null)[];
  /** for the user bubble only: what we show (the request may carry code/error separately) */
  display?: string;
  stopped?: boolean;
  failed?: boolean;
};

export const ACTION_LABEL: Record<Exclude<VedaAction, "chat">, { emoji: string; label: string }> = {
  explain: { emoji: "📘", label: "Explain topic" },
  debug: { emoji: "🐞", label: "Debug my code" },
  hint: { emoji: "💡", label: "Give me a hint" },
  quiz: { emoji: "📝", label: "Quiz me" },
  eli10: { emoji: "🧸", label: "Explain like I'm 10" },
};
