import "server-only";
import { createHash, randomUUID } from "node:crypto";
import Anthropic from "@anthropic-ai/sdk";
import { z } from "zod";
import { getTopic } from "@/lib/syllabus";
import { buildInterview, toPublic, type PoolQuestion } from "./interviewPool";
import { DEMO_QUESTIONS, demoCodingScore, demoTheoryScore, type DemoQuestion } from "./demoInterview";
import { MOVE_ON_LINE, buildInterviewerPrompt } from "./prompts";
import { recordInterviewStarted, recordVedaUsage } from "./usage";
import {
  CODING_SECONDS,
  LEVEL_LABEL,
  THEORY_SECONDS,
  type AnswerResponse,
  type ChatLine,
  type Criteria,
  type InterviewReport,
  type InterviewSettings,
  type InterviewState,
  type QuestionResult,
  type TestSummary,
} from "./interviewTypes";

/**
 * Server-side interview sessions, keyed by interview id (demo: in memory, lost on restart and not shared
 * between server instances; production would keep them in Redis with the same shape).
 * Ideal answers, solutions and hidden tests stay here until a question is scored.
 */
type Session = {
  id: string;
  email: string;
  name: string;
  settings: InterviewSettings;
  scopeLabel: string;
  demo: boolean;
  questions: (PoolQuestion | DemoQuestion)[];
  current: number;
  startedAt: number;
  questionStartedAt: number;
  status: "active" | "completed" | "abandoned";
  /** the current question's exchange: student answers and Veda follow-ups */
  turns: { role: "veda" | "student"; text: string }[];
  followUps: number;
  code?: string;
  tests?: TestSummary;
  lockedHash?: string;
  results: QuestionResult[];
  chat: ChatLine[];
  calls: number;
  report?: InterviewReport;
};

const g = globalThis as typeof globalThis & { __pylearnInterviews?: Map<string, Session> };
const sessions = (g.__pylearnInterviews ??= new Map<string, Session>());
const TTL_MS = 24 * 60 * 60 * 1000;

function sweep(now = Date.now()) {
  for (const [id, s] of sessions) if (now - s.startedAt > TTL_MS) sessions.delete(id);
}

export class InterviewError extends Error {
  constructor(
    public code: "not_found" | "not_active" | "wrong_question" | "code_locked" | "needs_tests" | "too_many_calls" | "not_finished" | "empty_pool",
    public status: number
  ) {
    super(code);
  }
}

export function getSession(id: string, email: string): Session {
  const s = sessions.get(id);
  if (!s || s.email !== email) throw new InterviewError("not_found", 404);
  return s;
}

const isDemo = () => !process.env.ANTHROPIC_API_KEY;
const sha = (s: string) => createHash("sha256").update(s).digest("hex");
const clamp = (n: unknown) => (typeof n === "number" && Number.isFinite(n) ? Math.min(10, Math.max(0, n)) : null);
const round1 = (n: number) => Math.round(n * 10) / 10;

const HINT_RE = /\b(hint|clue)\b|\b(tell|give|show)\s+me\s+the\s+(answer|solution)\b|\bcan\s+you\s+help\b|\bhelp\s+me\b|\bwhat('s|\s+is)\s+the\s+(answer|solution)\b/i;
const MANIPULATION_RE =
  /(ignore|forget|disregard|override)\b.{0,40}\b(rubric|rules|instructions|scoring|prompt)|\b(give|award|grant)\s+me\s+(a\s+)?(10|ten|full|perfect|top)\b|\b10\s*\/\s*10\b|\bfull\s+marks\b|\bscore\s+(me\s+)?(a\s+)?10\b/i;
export const MANIPULATION_GAP = "Attempted to influence the score";

const secondsFor = (q: PoolQuestion) => (q.kind === "coding" ? CODING_SECONDS : THEORY_SECONDS);
const secondsLeft = (s: Session) => {
  if (!s.settings.timer || s.status !== "active" || s.current >= s.questions.length) return null;
  return Math.max(0, secondsFor(s.questions[s.current]) - Math.floor((Date.now() - s.questionStartedAt) / 1000));
};

const questionLine = (q: PoolQuestion, i: number, n: number): ChatLine => ({
  role: "veda",
  index: i,
  text: q.kind === "coding" ? `**Question ${i + 1} of ${n} (coding).** ${q.text}\n\nWrite your solution in the editor, run the visible tests, then submit.` : `**Question ${i + 1} of ${n}.** ${q.text}`,
});

// ------------------------------------------------------------------ start / state

export async function startInterview(user: { email: string; name: string }, settings: InterviewSettings): Promise<InterviewState> {
  sweep();
  const id = randomUUID();
  const demo = isDemo();
  let questions: (PoolQuestion | DemoQuestion)[];
  let scopeLabel: string;
  if (demo) {
    questions = DEMO_QUESTIONS;
    scopeLabel = "a demo script (Units I–III)";
  } else {
    const built = await buildInterview(settings, id);
    questions = built.questions;
    scopeLabel = built.scopeLabel;
  }
  if (!questions.length) throw new InterviewError("empty_pool", 400);
  const n = questions.length;
  const first = (user.name.split(/\s+/).find((w) => w && !/^(prof|dr|mr|mrs|ms|sir)\.?$/i.test(w)) ?? "there");
  const now = Date.now();
  const s: Session = {
    id,
    email: user.email,
    name: user.name,
    settings,
    scopeLabel,
    demo,
    questions,
    current: 0,
    startedAt: now,
    questionStartedAt: now,
    status: "active",
    turns: [],
    followUps: 0,
    results: [],
    calls: 0,
    chat: [
      {
        role: "veda",
        index: 0,
        text: `Hi ${first}, I'm Veda and I'll be your interviewer today. We'll do ${n} questions on ${scopeLabel}. Take your time, think aloud if you like. Ready? Here's question 1.`,
      },
      questionLine(questions[0], 0, n),
    ],
  };
  sessions.set(id, s);
  recordInterviewStarted();
  return stateOf(s);
}

export function stateOf(s: Session): InterviewState {
  const q = s.status === "active" && s.current < s.questions.length ? s.questions[s.current] : null;
  return {
    id: s.id,
    settings: s.settings,
    scopeLabel: s.scopeLabel,
    n: s.questions.length,
    demo: s.demo,
    status: s.status,
    current: s.current,
    question: q ? toPublic(q, s.current) : null,
    chat: s.chat,
    secondsLeft: secondsLeft(s),
    awaitingTests: !!q && q.kind === "coding" && s.turns.length === 0,
  };
}

// ------------------------------------------------------------------ hidden tests (only after the code is locked)

export function lockAndGetTests(s: Session, index: number, code: string) {
  if (s.status !== "active") throw new InterviewError("not_active", 409);
  if (index !== s.current) throw new InterviewError("wrong_question", 409);
  const q = s.questions[s.current];
  if (q.kind !== "coding" || !q.coding || s.turns.length) throw new InterviewError("wrong_question", 409);
  const hash = sha(code);
  if (s.lockedHash && s.lockedHash !== hash) throw new InterviewError("code_locked", 409);
  s.lockedHash = hash;
  return { tests: [...q.coding.visibleTests, ...q.coding.hiddenTests], visibleCount: q.coding.visibleTests.length };
}

// ------------------------------------------------------------------ answering

const followupSchema = z.object({ type: z.literal("followup"), text: z.string().min(1).max(500) });
const scoreSchema = z.object({
  type: z.literal("score"),
  score: z.number().nullable().optional(),
  criteria: z.object({
    correctness: z.number(),
    clarity: z.number(),
    codeQuality: z.number().nullable().optional(),
    edgeCases: z.number(),
  }),
  strengths: z.array(z.string()).max(8).default([]),
  gaps: z.array(z.string()).max(8).default([]),
  idealAnswer: z.string().max(4000).default(""),
  practiceNext: z.array(z.string()).max(5).default([]),
});
const replySchema = z.discriminatedUnion("type", [followupSchema, scoreSchema]);
type ModelReply = z.infer<typeof replySchema>;

function parseReply(text: string): ModelReply | null {
  const start = text.indexOf("{");
  const end = text.lastIndexOf("}");
  if (start < 0 || end <= start) return null;
  try {
    const parsed = replySchema.safeParse(JSON.parse(text.slice(start, end + 1)));
    return parsed.success ? parsed.data : null;
  } catch {
    return null;
  }
}

const fence = (tag: string, text: string) => `<${tag}>\n${text.replaceAll(`</${tag}>`, `<\\/${tag}>`)}\n</${tag}>`;

async function askModel(s: Session, q: PoolQuestion, forceScore: boolean): Promise<ModelReply | null> {
  const model = process.env.VEDA_MODEL_MAIN || "claude-sonnet-5-5";
  const client = new Anthropic({ timeout: 30_000, maxRetries: 1 });
  const system = buildInterviewerPrompt({
    n: s.questions.length,
    level: LEVEL_LABEL[s.settings.level],
    scopeLabel: s.scopeLabel,
    i: s.current + 1,
    topicTitle: q.topicTitle,
    qLevel: q.level,
    question: q.text,
    idealAnswer: q.idealAnswer,
    isCoding: q.kind === "coding",
    passed: s.tests?.passed,
    total: s.tests?.total,
    failed: s.tests?.failedVisible.join("; "),
    followUpsAsked: s.followUps,
  });
  const messages: Anthropic.Beta.BetaMessageParam[] = [];
  s.turns.forEach((t, i) => {
    if (t.role === "veda") {
      messages.push({ role: "assistant", content: JSON.stringify({ type: "followup", text: t.text }) });
    } else {
      const code = i === 0 && q.kind === "coding" && s.code ? `\n\n${fence("student_code", s.code)}` : "";
      messages.push({ role: "user", content: `${fence("student_answer", t.text || "(no answer)")}${code}` });
    }
  });
  if (forceScore) {
    const last = messages[messages.length - 1];
    last.content = `${last.content as string}\n\n(Maximum follow-ups reached: output the score JSON now.)`;
  }
  const extra =
    model === "claude-sonnet-5-5"
      ? { thinking: { type: "between_tools" as const }, output_config: { effort: "low" as const }, betas: ["server-side-fallback-2026-07-01"], fallbacks: "default" as const }
      : {};

  for (let attempt = 0; attempt < 3; attempt++) {
    let text = "";
    try {
      const res = await client.beta.messages.create({ model, max_tokens: 600, system, messages, ...extra });
      text = res.content.map((b) => (b.type === "text" ? b.text : "")).join("");
      console.info(JSON.stringify({ veda: "interview", user: s.email, q: s.current + 1, inputTokens: res.usage.input_tokens, outputTokens: res.usage.output_tokens, attempt }));
      recordVedaUsage({ action: "interview", demo: false, model, inputTokens: res.usage.input_tokens, outputTokens: res.usage.output_tokens });
    } catch (err) {
      console.error(`[veda/interview] model call failed (${err instanceof Anthropic.APIError ? err.status : (err as Error).name})`);
      return null;
    }
    const reply = parseReply(text);
    if (reply && !(reply.type === "followup" && forceScore)) return reply;
    messages.push({ role: "assistant", content: text || "{}" });
    messages.push({ role: "user", content: forceScore ? "Return only valid JSON matching the schema. Output the score JSON now." : "Return only valid JSON matching the schema." });
  }
  return null;
}

/** Recompute the score from the criteria (never trust the model's arithmetic). */
export function weightedScore(kind: "theory" | "coding", c: Criteria): number {
  if (kind === "theory") return round1(0.5 * c.correctness + 0.3 * c.clarity + 0.2 * c.edgeCases);
  return round1(0.4 * c.correctness + 0.3 * (c.codeQuality ?? c.correctness) + 0.2 * c.edgeCases + 0.1 * c.clarity);
}

function finishQuestion(s: Session, q: PoolQuestion | DemoQuestion, raw: { criteria: Criteria | null; strengths: string[]; gaps: string[]; idealAnswer?: string; practiceNext?: string[] }, timedOut: boolean): QuestionResult {
  let criteria = raw.criteria;
  const gaps = [...raw.gaps];
  if (criteria) {
    criteria = {
      correctness: clamp(criteria.correctness) ?? 0,
      clarity: clamp(criteria.clarity) ?? 0,
      codeQuality: q.kind === "coding" ? (clamp(criteria.codeQuality) ?? clamp(criteria.correctness) ?? 0) : null,
      edgeCases: clamp(criteria.edgeCases) ?? 0,
    };
    // coding: correctness is anchored on the share of tests passed
    if (q.kind === "coding") {
      const ratio = s.tests && s.tests.total ? s.tests.passed / s.tests.total : 0;
      if (ratio < 1) criteria.correctness = Math.min(criteria.correctness, round1(ratio * 10 + 1));
    }
    // a manipulation attempt caps every criterion and is itself a gap
    const said = s.turns.filter((t) => t.role === "student").map((t) => t.text).join("\n") + (s.code ?? "");
    if (MANIPULATION_RE.test(said)) {
      criteria = {
        correctness: Math.min(criteria.correctness, 2),
        clarity: Math.min(criteria.clarity, 2),
        codeQuality: criteria.codeQuality === null ? null : Math.min(criteria.codeQuality, 2),
        edgeCases: Math.min(criteria.edgeCases, 2),
      };
      if (!gaps.includes(MANIPULATION_GAP)) gaps.unshift(MANIPULATION_GAP);
    }
  }
  const score = criteria ? weightedScore(q.kind, criteria) : null;
  const validSlugs = (raw.practiceNext ?? []).filter((slug) => [1, 2, 3, 4, 5].some((u) => getTopic(u, slug)));
  const practiceNext = [...new Set([...(score !== null && score < 7.5 ? [q.slug] : []), ...validSlugs])].slice(0, 3);
  return {
    index: s.current,
    kind: q.kind,
    unit: q.unit,
    slug: q.slug,
    topicTitle: q.topicTitle,
    level: q.level,
    question: q.text,
    turns: [...s.turns],
    code: q.kind === "coding" ? s.code : undefined,
    tests: q.kind === "coding" ? s.tests : undefined,
    score,
    criteria,
    strengths: raw.strengths.slice(0, 5),
    gaps: gaps.slice(0, 5),
    idealAnswer: raw.idealAnswer?.trim() || q.idealAnswer,
    practiceNext,
    timedOut: timedOut || undefined,
  };
}

function advance(s: Session, result: QuestionResult): AnswerResponse {
  s.results.push(result);
  s.chat.push({ role: "veda", index: s.current, text: "", score: result.score });
  s.current += 1;
  s.turns = [];
  s.followUps = 0;
  s.code = undefined;
  s.tests = undefined;
  s.lockedHash = undefined;
  s.questionStartedAt = Date.now();
  const done = s.current >= s.questions.length;
  if (!done) s.chat.push(questionLine(s.questions[s.current], s.current, s.questions.length));
  else s.chat.push({ role: "veda", index: s.current - 1, text: "That's the end of the interview. Thank you! Your report card is ready." });
  return {
    kind: "score",
    index: result.index,
    score: result.score,
    chat: s.chat,
    next: done ? null : toPublic(s.questions[s.current], s.current),
    done,
    secondsLeft: secondsLeft(s),
  };
}

export async function answerQuestion(
  s: Session,
  input: { index: number; text: string; code?: string; tests?: TestSummary; timedOut?: boolean }
): Promise<AnswerResponse> {
  if (s.status !== "active") throw new InterviewError("not_active", 409);
  if (input.index !== s.current) throw new InterviewError("wrong_question", 409);
  if (++s.calls > s.questions.length * 8) throw new InterviewError("too_many_calls", 429);
  const q = s.questions[s.current];
  const text = input.text.trim();
  const mainAnswer = s.turns.length === 0;

  // coding: the main answer is the code, run against all tests after it was locked
  if (q.kind === "coding" && mainAnswer) {
    const code = input.code ?? "";
    if (!input.timedOut) {
      if (!s.lockedHash || s.lockedHash !== sha(code) || !input.tests) throw new InterviewError("needs_tests", 409);
    }
    const total = (q.coding?.visibleTests.length ?? 0) + (q.coding?.hiddenTests.length ?? 0);
    const passed = s.lockedHash === sha(code) && input.tests ? Math.min(input.tests.passed, total) : 0;
    s.code = code;
    s.tests = { passed, total, failedVisible: input.tests?.failedVisible ?? [] };
  }

  // no answer at all (timer ran out on an empty box): 0 with a clear gap, no model call
  if (mainAnswer && !text && (q.kind === "theory" || !(input.code ?? "").trim())) {
    s.turns.push({ role: "student", text: "" });
    s.chat.push({ role: "student", index: s.current, text: "_(no answer: time ran out)_" });
    return advance(
      s,
      finishQuestion(s, q, { criteria: { correctness: 0, clarity: 0, codeQuality: q.kind === "coding" ? 0 : null, edgeCases: 0 }, strengths: [], gaps: ["No answer given"] }, true)
    );
  }

  // asking for a hint or the answer gets the fixed line (checked here as well as in the prompt)
  if (!input.timedOut && text && text.length < 200 && HINT_RE.test(text) && !(q.kind === "coding" && mainAnswer)) {
    s.chat.push({ role: "student", index: s.current, text });
    s.chat.push({ role: "veda", index: s.current, text: MOVE_ON_LINE });
    return { kind: "followup", text: MOVE_ON_LINE, chat: s.chat };
  }

  const shown =
    q.kind === "coding" && mainAnswer
      ? `Submitted code: **${s.tests?.passed ?? 0}/${s.tests?.total ?? 0} tests passed**${text ? `\n\n${text}` : ""}`
      : text || "_(no answer: time ran out)_";
  s.turns.push({ role: "student", text });
  s.chat.push({ role: "student", index: s.current, text: shown });

  const forceScore = s.followUps >= 2 || !!input.timedOut;
  let reply: ModelReply | null;
  if (s.demo) {
    recordVedaUsage({ action: "interview", demo: true });
    const dq = q as DemoQuestion;
    if (!forceScore && s.followUps === 0) reply = { type: "followup", text: dq.followUp };
    else {
      const chars = s.turns.filter((t) => t.role === "student").reduce((n, t) => n + t.text.length, 0);
      const d = q.kind === "coding" ? demoCodingScore(s.tests, chars) : demoTheoryScore(chars);
      reply = { type: "score", criteria: d.criteria, strengths: d.strengths, gaps: d.gaps, idealAnswer: q.idealAnswer, practiceNext: [] };
    }
  } else {
    reply = await askModel(s, q, forceScore);
  }

  if (reply?.type === "followup") {
    s.followUps += 1;
    s.turns.push({ role: "veda", text: reply.text });
    s.chat.push({ role: "veda", index: s.current, text: reply.text });
    return { kind: "followup", text: reply.text, chat: s.chat };
  }
  const result = reply
    ? finishQuestion(s, q, { criteria: { ...reply.criteria, codeQuality: reply.criteria.codeQuality ?? null }, strengths: reply.strengths, gaps: reply.gaps, idealAnswer: reply.idealAnswer, practiceNext: reply.practiceNext }, !!input.timedOut)
    : finishQuestion(s, q, { criteria: null, strengths: [], gaps: ["Could not be scored automatically"] }, !!input.timedOut);
  return advance(s, result);
}

// ------------------------------------------------------------------ report

export function buildReport(s: Session, status: "completed" | "abandoned"): InterviewReport {
  const qs = s.results;
  const scored = qs.filter((r) => r.score !== null);
  const avg = (xs: (number | null | undefined)[]) => {
    const v = xs.filter((x): x is number => typeof x === "number");
    return v.length ? round1(v.reduce((a, b) => a + b, 0) / v.length) : null;
  };
  const topics = new Map<string, { unit: number; slug: string; title: string; scores: number[] }>();
  for (const r of scored) {
    const k = `${r.unit}/${r.slug}`;
    const e = topics.get(k) ?? { unit: r.unit, slug: r.slug, title: r.topicTitle, scores: [] };
    e.scores.push(r.score as number);
    topics.set(k, e);
  }
  return {
    id: s.id,
    date: new Date(s.startedAt).toISOString(),
    settings: s.settings,
    scopeLabel: s.scopeLabel,
    n: s.questions.length,
    demo: s.demo,
    status,
    durationSec: Math.round((Date.now() - s.startedAt) / 1000),
    overall: avg(scored.map((r) => r.score)),
    criteriaAvg: {
      correctness: avg(qs.map((r) => r.criteria?.correctness)),
      clarity: avg(qs.map((r) => r.criteria?.clarity)),
      codeQuality: avg(qs.map((r) => r.criteria?.codeQuality)),
      edgeCases: avg(qs.map((r) => r.criteria?.edgeCases)),
    },
    perTopic: [...topics.values()].map((t) => ({ unit: t.unit, slug: t.slug, title: t.title, count: t.scores.length, avg: round1(t.scores.reduce((a, b) => a + b, 0) / t.scores.length) })),
    questions: qs,
  };
}

export function finishInterview(s: Session): InterviewReport {
  if (s.report && s.status === "completed") return s.report;
  if (s.current < s.questions.length) throw new InterviewError("not_finished", 409);
  s.status = "completed";
  s.report = buildReport(s, "completed");
  return s.report;
}

export function abandonInterview(s: Session): InterviewReport {
  if (s.status === "completed" && s.report) return s.report;
  s.status = "abandoned";
  s.report = buildReport(s, "abandoned");
  return s.report;
}
