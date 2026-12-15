import "server-only";
import { getTopicContent } from "@/lib/content/load";
import type { TopicContent } from "@/lib/content/schema";
import { ALL_TOPICS, getTopic, type Topic } from "@/lib/syllabus";
import { scopeLabelOf, type InterviewSettings, type PublicQuestion, type QuestionLevel } from "./interviewTypes";

/**
 * Picks interview questions from the topic JSON (interview[] and coding[]) so the interview stays
 * inside the syllabus. Seeded by the interview id: the same id always gives the same questions.
 * Full questions (ideal answers, solutions, hidden tests) never leave the server; see toPublic().
 */
export type PoolQuestion = {
  qid: string;
  kind: "theory" | "coding";
  unit: number;
  slug: string;
  topicTitle: string;
  level: QuestionLevel;
  text: string;
  idealAnswer: string;
  coding?: {
    id: string;
    title: string;
    statement: string;
    functionName: string;
    starter: string;
    visibleTests: { input: string; output: string }[];
    hiddenTests: { input: string; output: string }[];
  };
};

/** mulberry32 seeded from a string hash. */
export function seededRng(seed: string) {
  let h = 1779033703 ^ seed.length;
  for (let i = 0; i < seed.length; i++) {
    h = Math.imul(h ^ seed.charCodeAt(i), 3432918353);
    h = (h << 13) | (h >>> 19);
  }
  let a = h >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function shuffle<T>(xs: T[], rnd: () => number): T[] {
  const a = [...xs];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

/** Weighted order without replacement (Efraimidis–Spirakis): higher weight tends to come first. */
function weightedOrder<T>(xs: T[], weight: (x: T) => number, rnd: () => number): T[] {
  return xs
    .map((x) => ({ x, key: Math.pow(Math.max(rnd(), 1e-12), 1 / Math.max(weight(x), 1e-6)) }))
    .sort((a, b) => b.key - a.key)
    .map((e) => e.x);
}

// Fresher -> basic, Intermediate -> intermediate, Advanced -> all three at 1:2:3. Other levels are a fallback (tiny weight).
const THEORY_W: Record<InterviewSettings["level"], Record<QuestionLevel, number>> = {
  fresher: { basic: 1, intermediate: 0.02, advanced: 0.01 },
  intermediate: { basic: 0.02, intermediate: 1, advanced: 0.02 },
  advanced: { basic: 1, intermediate: 2, advanced: 3 },
};
const CODING_W: Record<InterviewSettings["level"], Record<"easy" | "medium" | "hard", number>> = {
  fresher: { easy: 1, medium: 0.02, hard: 0.01 },
  intermediate: { easy: 0.02, medium: 1, hard: 0.02 },
  advanced: { easy: 1, medium: 2, hard: 3 },
};
const CODING_LEVEL: Record<"easy" | "medium" | "hard", QuestionLevel> = { easy: "basic", medium: "intermediate", hard: "advanced" };

export function topicsInScope(s: InterviewSettings): Topic[] {
  if (s.scope === "topic") {
    const t = getTopic(s.unit ?? 0, s.topic ?? "");
    return t ? [t] : [];
  }
  if (s.scope === "unit") return ALL_TOPICS.filter((t) => t.unit === s.unit);
  return ALL_TOPICS;
}

/** Round-robin over shuffled topics, taking the next question from each topic's weighted list. */
function spread<T>(perTopic: T[][], want: number): T[] {
  const lists = perTopic.map((l) => [...l]).filter((l) => l.length);
  const out: T[] = [];
  while (out.length < want && lists.some((l) => l.length)) {
    for (const l of lists) {
      if (out.length >= want) break;
      const next = l.shift();
      if (next) out.push(next);
    }
  }
  return out;
}

export async function buildInterview(settings: InterviewSettings, id: string): Promise<{ questions: PoolQuestion[]; scopeLabel: string }> {
  const rnd = seededRng(id);
  const topics = shuffle(topicsInScope(settings), rnd);
  const loaded = (await Promise.all(topics.map(async (t) => [t, await getTopicContent(t.unit, t.slug)] as const))).filter(
    (e): e is readonly [Topic, TopicContent] => e[1] !== null
  );

  const theoryPer: PoolQuestion[][] = loaded.map(([t, c]) =>
    weightedOrder(
      c.interview.map((q, i) => ({ q, i })),
      ({ q }) => THEORY_W[settings.level][q.level],
      rnd
    ).map(({ q, i }) => ({
      qid: `${t.unit}/${t.slug}#i${i}`,
      kind: "theory" as const,
      unit: t.unit,
      slug: t.slug,
      topicTitle: t.title,
      level: q.level,
      text: q.q,
      idealAnswer: q.a,
    }))
  );
  const codingPer: PoolQuestion[][] = loaded.map(([t, c]) =>
    weightedOrder(c.coding, (p) => CODING_W[settings.level][p.difficulty], rnd).map((p) => ({
      qid: `${t.unit}/${t.slug}#c${p.id}`,
      kind: "coding" as const,
      unit: t.unit,
      slug: t.slug,
      topicTitle: t.title,
      level: CODING_LEVEL[p.difficulty],
      text: `**${p.title}**\n\n${p.statement}`,
      idealAnswer: `\`\`\`python\n${p.solution.trim()}\n\`\`\``,
      coding: {
        id: p.id,
        title: p.title,
        statement: p.statement,
        functionName: p.functionName,
        starter: p.starter,
        visibleTests: p.tests.filter((x) => !x.hidden).map(({ input, output }) => ({ input, output })),
        hiddenTests: p.tests.filter((x) => x.hidden).map(({ input, output }) => ({ input, output })),
      },
    }))
  );

  const totalTheory = theoryPer.reduce((n, l) => n + l.length, 0);
  const totalCoding = codingPer.reduce((n, l) => n + l.length, 0);
  let wantCoding = settings.type === "theory" ? 0 : settings.type === "coding" ? settings.count : Math.max(1, Math.round(settings.count * 0.3));
  wantCoding = Math.min(wantCoding, totalCoding);
  let wantTheory = settings.type === "coding" ? 0 : Math.min(settings.count - wantCoding, totalTheory);
  // a small scope (one topic has 10 theory + 3 coding) can't always fill the count: top up from the other kind
  if (settings.type === "mixed" && wantTheory + wantCoding < settings.count) {
    wantCoding = Math.min(totalCoding, settings.count - wantTheory);
  }
  if (settings.type === "coding") wantTheory = 0;

  const theory = spread(theoryPer, wantTheory);
  const coding = spread(codingPer, wantCoding);

  // place coding questions evenly through the interview (never first, so it opens with a warm-up)
  const n = theory.length + coding.length;
  const questions: PoolQuestion[] = [];
  const codingSlots = new Set(coding.map((_, k) => (theory.length === 0 ? k : Math.min(n - 1, Math.floor(((k + 1) * n) / (coding.length + 1))))));
  let ti = 0;
  let ci = 0;
  for (let i = 0; i < n; i++) {
    if (codingSlots.has(i) && ci < coding.length) questions.push(coding[ci++]);
    else if (ti < theory.length) questions.push(theory[ti++]);
    else questions.push(coding[ci++]);
  }

  const topicTitle = settings.scope === "topic" ? loaded[0]?.[0].title : undefined;
  return { questions, scopeLabel: scopeLabelOf(settings, topicTitle) };
}

/** The browser's copy: no ideal answer, solution or hidden tests. */
export function toPublic(q: PoolQuestion, index: number): PublicQuestion {
  return {
    index,
    kind: q.kind,
    unit: q.unit,
    slug: q.slug,
    topicTitle: q.topicTitle,
    level: q.level,
    text: q.text,
    coding: q.coding
      ? {
          title: q.coding.title,
          statement: q.coding.statement,
          functionName: q.coding.functionName,
          starter: q.coding.starter,
          visibleTests: q.coding.visibleTests,
          hiddenCount: q.coding.hiddenTests.length,
        }
      : undefined,
  };
}
