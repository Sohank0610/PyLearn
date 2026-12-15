import "server-only";

/**
 * In-memory Veda usage counters since the server booted (admin usage tab). Demo only: they reset on
 * restart and are per server instance. Prices are per million tokens (USD).
 */
const PRICES: Record<string, { input: number; output: number }> = {
  "claude-sonnet-5-5": { input: 2, output: 10 },
  "claude-haiku-5-5": { input: 0.1, output: 0.5 },
};

type Counters = {
  since: string;
  requests: Record<string, number>;
  demo: number;
  live: number;
  inputTokens: number;
  outputTokens: number;
  costUsd: number;
  interviewsStarted: number;
  rateLimited: number;
};

const g = globalThis as typeof globalThis & { __pylearnUsage?: Counters };
const c = (g.__pylearnUsage ??= {
  since: new Date().toISOString(),
  requests: {},
  demo: 0,
  live: 0,
  inputTokens: 0,
  outputTokens: 0,
  costUsd: 0,
  interviewsStarted: 0,
  rateLimited: 0,
});

export function recordVedaUsage(e: { action: string; demo: boolean; model?: string; inputTokens?: number; outputTokens?: number }) {
  c.requests[e.action] = (c.requests[e.action] ?? 0) + 1;
  if (e.demo) c.demo += 1;
  else c.live += 1;
  const inp = e.inputTokens ?? 0;
  const out = e.outputTokens ?? 0;
  c.inputTokens += inp;
  c.outputTokens += out;
  const p = PRICES[e.model ?? ""] ?? PRICES["claude-sonnet-5-5"];
  c.costUsd += (inp * p.input + out * p.output) / 1_000_000;
}

export const recordInterviewStarted = () => void (c.interviewsStarted += 1);
export const recordRateLimited = () => void (c.rateLimited += 1);

export function usageSnapshot() {
  const total = Object.values(c.requests).reduce((a, b) => a + b, 0);
  return { ...c, requests: { ...c.requests }, total };
}
