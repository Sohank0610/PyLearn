/**
 * POST /api/veda: the Veda tutor. Streams plain text.
 * Runs on the default Node.js runtime (Cache Components doesn't allow a `runtime` export).
 *
 * - Auth required (401 login_required). Body validated with Zod, max 32 KB.
 * - Topic context is loaded from the server's own content JSON; topic text from the client is never trusted.
 * - Rate limit: VEDA_RATE_LIMIT_PER_HOUR per user email + 60/hour per IP (429 rate_limited).
 * - No ANTHROPIC_API_KEY: demo mode, a canned reply streamed word by word, header x-veda-mode: demo.
 */
import Anthropic from "@anthropic-ai/sdk";
import { getCurrentUser } from "@/lib/auth";
import { getTopicContent } from "@/lib/content/load";
import type { TopicContent } from "@/lib/content/schema";
import { clientIp } from "@/lib/loginRateLimit";
import { getTopic } from "@/lib/syllabus";
import { buildActionTurn, buildTutorPrompt } from "@/lib/veda/prompts";
import { demoReply } from "@/lib/veda/demoReplies";
import { takeVedaMessage } from "@/lib/veda/rateLimit";
import { recordRateLimited, recordVedaUsage } from "@/lib/veda/usage";
import { MAX_BODY_BYTES, MAX_INPUT_CHARS, MAX_MESSAGES, vedaRequestSchema, type VedaAction } from "@/lib/veda/types";

const BUSY = "Veda is busy. Try again in a moment.";
const FAST_ACTIONS: VedaAction[] = ["hint", "quiz"];

const json = (status: number, body: object, headers: Record<string, string> = {}) =>
  Response.json(body, { status, headers: { "cache-control": "no-store", ...headers } });

const textHeaders = (mode: "demo" | "live") => ({
  "content-type": "text/plain; charset=utf-8",
  // no-transform: stops gzip from buffering the stream, so tokens reach the browser as they arrive
  "cache-control": "no-store, no-transform",
  "x-accel-buffering": "no",
  "x-content-type-options": "nosniff",
  "x-veda-mode": mode,
  // The banner text comes from the server so the env var name never ships in client JS.
  ...(mode === "demo" ? { "x-veda-notice": "Demo mode: Veda is replying with sample answers. Add ANTHROPIC_API_KEY to enable live AI." } : {}),
});

/** Model-specific request fields. Sonnet 5.5 / Haiku 5.5 reject `temperature`, so none is sent. */
function modelFields(model: string) {
  if (model === "claude-sonnet-5-5") {
    // thinking off so the whole max_tokens budget goes to the answer; refusals fall back server-side
    return {
      thinking: { type: "between_tools" as const },
      output_config: { effort: "low" as const },
      betas: ["server-side-fallback-2026-07-01"],
      fallbacks: "default" as const,
    };
  }
  if (model === "claude-haiku-5-5") {
    return { thinking: { type: "disabled" as const }, output_config: { effort: "low" as const } };
  }
  return {}; // unknown model from env: send only the portable fields
}

export async function POST(req: Request) {
  const started = Date.now();

  const user = await getCurrentUser();
  if (!user) return json(401, { error: "login_required" });

  // size check before parsing
  const declared = Number(req.headers.get("content-length") ?? 0);
  if (declared > MAX_BODY_BYTES) return json(413, { error: "too_large" });
  const raw = await req.text();
  if (new TextEncoder().encode(raw).length > MAX_BODY_BYTES) return json(413, { error: "too_large" });

  let body: unknown;
  try {
    body = JSON.parse(raw);
  } catch {
    return json(400, { error: "invalid_json" });
  }
  const parsed = vedaRequestSchema.safeParse(body);
  if (!parsed.success) return json(400, { error: "invalid_request" });
  const input = parsed.data;

  // the last message is the student's current turn
  const history = input.messages.filter((m) => m.content.trim() !== "").slice(-MAX_MESSAGES);
  const last = history.at(-1);
  if (!last || last.role !== "user") return json(400, { error: "invalid_request" });
  if (last.content.length > MAX_INPUT_CHARS + 200) return json(400, { error: "message_too_long" });

  const limit = takeVedaMessage(user.email, clientIp(req.headers));
  if (!limit.allowed) {
    recordRateLimited();
    return json(429, { error: "rate_limited", retryAfterSec: limit.retryAfterSec, limit: limit.limit }, { "retry-after": String(limit.retryAfterSec) });
  }

  // topic context from the server's own content (never the client's text)
  let content: TopicContent | null = null;
  const topicMeta = input.topic ? getTopic(input.topic.unit, input.topic.slug) : undefined;
  if (topicMeta) {
    try {
      content = await getTopicContent(topicMeta.unit, topicMeta.slug);
    } catch {
      content = null;
    }
  }
  const topicTitle = topicMeta?.title ?? "Python";
  const problem = input.problemId ? content?.coding.find((c) => c.id === input.problemId) : undefined;
  const style = input.style ?? "short";

  const turnText = input.action === "chat" || input.action === "debug" || input.action === "hint" ? last.content : "";
  const finalTurn = buildActionTurn({
    action: input.action,
    topicTitle,
    text: turnText,
    code: input.code,
    error: input.error,
    problem: problem ? { title: problem.title, statement: problem.statement } : undefined,
  });

  const logLine = (extra: { inputTokens: number; outputTokens: number; demo: boolean; model?: string }) => {
    recordVedaUsage({ action: input.action, ...extra });
    logJson(extra);
  };
  const logJson = (extra: { inputTokens: number; outputTokens: number; demo: boolean; model?: string }) =>
    console.info(
      JSON.stringify({ veda: true, user: user.email, action: input.action, topic: topicMeta ? `${topicMeta.unit}/${topicMeta.slug}` : "general", ...extra, ms: Date.now() - started })
    );

  // ---------- demo mode ----------
  if (!process.env.ANTHROPIC_API_KEY) {
    const reply = demoReply({
      action: input.action,
      topicTitle,
      text: last.content,
      code: input.code,
      error: input.error,
      turn: history.filter((m) => m.role === "assistant").length,
      mcqs: (content?.practice ?? [])
        .filter((p) => p.type === "mcq" && p.options?.length)
        .map((p) => ({ q: p.q, options: p.options ?? [], answer: p.answer, explain: p.explain })),
      problemTitle: problem?.title,
    });
    const words = reply.split(/(?<=\s)/); // keep the whitespace (newlines matter for markdown)
    const encoder = new TextEncoder();
    let cancelled = false;
    const stream = new ReadableStream<Uint8Array>({
      async start(controller) {
        try {
          for (const w of words) {
            if (cancelled || req.signal.aborted) break;
            controller.enqueue(encoder.encode(w));
            await new Promise((r) => setTimeout(r, 25));
          }
          controller.close();
        } catch {
          /* the student pressed Stop or closed the tab */
        }
        logLine({ inputTokens: 0, outputTokens: 0, demo: true });
      },
      cancel() {
        cancelled = true;
      },
    });
    return new Response(stream, { headers: textHeaders("demo") });
  }

  // ---------- live mode ----------
  const model = FAST_ACTIONS.includes(input.action)
    ? process.env.VEDA_MODEL_FAST || "claude-haiku-5-5"
    : process.env.VEDA_MODEL_MAIN || "claude-sonnet-5-5";
  const messages: Anthropic.Beta.BetaMessageParam[] = history.slice(0, -1).map((m) => ({ role: m.role, content: m.content }));
  while (messages[0]?.role === "assistant") messages.shift(); // the API needs a user turn first
  messages.push({ role: "user", content: finalTurn });

  const system = buildTutorPrompt({
    name: user.name,
    level: user.level,
    style,
    topic: topicMeta && content
      ? {
          unit: topicMeta.unit,
          title: topicMeta.title,
          subPoints: topicMeta.subPoints,
          intro: content.theory.intro,
          keyPoints: content.theory.keyPoints,
          vedaHints: content.vedaHints,
        }
      : topicMeta
        ? { unit: topicMeta.unit, title: topicMeta.title, subPoints: topicMeta.subPoints, intro: "", keyPoints: [], vedaHints: [] }
        : null,
  });

  // 30 s timeout, one SDK retry on 5xx / timeout / connection errors (before any text has streamed)
  const client = new Anthropic({ timeout: 30_000, maxRetries: 1 });
  const encoder = new TextEncoder();

  const upstream = new AbortController();
  req.signal.addEventListener("abort", () => upstream.abort());
  const stream = new ReadableStream<Uint8Array>({
    cancel() {
      upstream.abort();
    },
    async start(controller) {
      let sent = 0;
      try {
        const s = client.beta.messages.stream(
          {
            model,
            max_tokens: style === "detailed" ? 1400 : 700,
            system,
            messages,
            ...modelFields(model),
          },
          { signal: upstream.signal }
        );
        for await (const event of s) {
          if (event.type === "content_block_delta" && event.delta.type === "text_delta") {
            controller.enqueue(encoder.encode(event.delta.text));
            sent += event.delta.text.length;
          }
        }
        const final = await s.finalMessage();
        if (final.stop_reason === "refusal" && sent === 0) {
          controller.enqueue(encoder.encode("I can't help with that one, but I'm happy to keep going with Python. What would you like to learn?"));
        }
        logLine({ inputTokens: final.usage.input_tokens, outputTokens: final.usage.output_tokens, demo: false, model });
      } catch (err) {
        if (upstream.signal.aborted) {
          // the student pressed Stop: nothing to report
        } else {
          const status = err instanceof Anthropic.APIError ? err.status : undefined;
          console.error(`[veda] model call failed (${status ?? (err as Error).name})`); // no key, no stack, no content
          controller.enqueue(encoder.encode(sent ? `\n\n_${BUSY}_` : BUSY));
        }
        logLine({ inputTokens: 0, outputTokens: 0, demo: false, model });
      } finally {
        try {
          controller.close();
        } catch {
          /* already closed by an abort */
        }
      }
    },
  });
  return new Response(stream, { headers: textHeaders("live") });
}
