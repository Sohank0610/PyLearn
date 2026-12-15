/**
 * POST /api/veda/interview: Veda's mock interviewer.
 * Actions: start, state (resume), tests (lock the code, then get all tests), answer, finish, abandon.
 * Same auth and 32 KB limit as /api/veda. Starting counts as 1 message toward the hourly Veda limit,
 * plus a cap of 10 interviews per user per day. Runs on the default Node.js runtime.
 */
import { getCurrentUser } from "@/lib/auth";
import { clientIp } from "@/lib/loginRateLimit";
import {
  InterviewError,
  abandonInterview,
  answerQuestion,
  finishInterview,
  getSession,
  lockAndGetTests,
  startInterview,
  stateOf,
} from "@/lib/veda/interviewEngine";
import { requestSchema } from "@/lib/veda/interviewTypes";
import { takeInterviewStart } from "@/lib/veda/rateLimit";
import { MAX_BODY_BYTES } from "@/lib/veda/types";
import { recordRateLimited } from "@/lib/veda/usage";

const json = (status: number, body: object, headers: Record<string, string> = {}) =>
  Response.json(body, { status, headers: { "cache-control": "no-store", ...headers } });

const DEMO_NOTICE = "Demo mode: Veda runs a scripted 5-question interview. Add ANTHROPIC_API_KEY to enable live AI.";

export async function POST(req: Request) {
  const user = await getCurrentUser();
  if (!user) return json(401, { error: "login_required" });

  const raw = await req.text();
  if (new TextEncoder().encode(raw).length > MAX_BODY_BYTES) return json(413, { error: "too_large" });
  let body: unknown;
  try {
    body = JSON.parse(raw);
  } catch {
    return json(400, { error: "invalid_json" });
  }
  const parsed = requestSchema.safeParse(body);
  if (!parsed.success) return json(400, { error: "invalid_request" });
  const input = parsed.data;
  const demoHeaders: Record<string, string> = process.env.ANTHROPIC_API_KEY ? { "x-veda-mode": "live" } : { "x-veda-mode": "demo", "x-veda-notice": DEMO_NOTICE };

  try {
    switch (input.action) {
      case "start": {
        const limit = takeInterviewStart(user.email, clientIp(req.headers));
        if (!limit.allowed) {
          recordRateLimited();
          return json(429, { error: "rate_limited", reason: limit.reason, retryAfterSec: limit.retryAfterSec, limit: limit.limit }, { "retry-after": String(limit.retryAfterSec) });
        }
        return json(200, await startInterview(user, input.settings), demoHeaders);
      }
      case "state":
        return json(200, stateOf(getSession(input.id, user.email)), demoHeaders);
      case "tests":
        return json(200, lockAndGetTests(getSession(input.id, user.email), input.index, input.code));
      case "answer": {
        const s = getSession(input.id, user.email);
        return json(200, await answerQuestion(s, input), demoHeaders);
      }
      case "finish":
        return json(200, finishInterview(getSession(input.id, user.email)));
      case "abandon":
        return json(200, abandonInterview(getSession(input.id, user.email)));
    }
  } catch (err) {
    if (err instanceof InterviewError) return json(err.status, { error: err.code });
    console.error(`[veda/interview] ${(err as Error).name}`);
    return json(500, { error: "server_error" });
  }
}
