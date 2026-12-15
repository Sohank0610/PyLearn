import "server-only";

/**
 * In-memory sliding window for Veda: N messages per hour per user email (VEDA_RATE_LIMIT_PER_HOUR, default 30)
 * plus 60 per hour per IP. Demo only: memory resets on restart and isn't shared between server instances.
 *
 * Production swap (Upstash Redis):
 *   import { Ratelimit } from "@upstash/ratelimit";
 *   import { Redis } from "@upstash/redis";
 *   const perUser = new Ratelimit({ redis: Redis.fromEnv(), limiter: Ratelimit.slidingWindow(30, "1 h"), prefix: "veda:user" });
 *   const perIp   = new Ratelimit({ redis: Redis.fromEnv(), limiter: Ratelimit.slidingWindow(60, "1 h"), prefix: "veda:ip" });
 *   const { success, reset } = await perUser.limit(email);   // reset = ms timestamp when a slot frees up
 */
const HOUR_MS = 60 * 60 * 1000;
const IP_LIMIT = 60;
const hits = new Map<string, number[]>();

export function userLimit(): number {
  const n = Number(process.env.VEDA_RATE_LIMIT_PER_HOUR);
  return Number.isFinite(n) && n > 0 ? Math.floor(n) : 30;
}

function check(key: string, limit: number, now: number): number {
  const recent = (hits.get(key) ?? []).filter((t) => now - t < HOUR_MS);
  hits.set(key, recent);
  return recent.length >= limit ? Math.ceil((HOUR_MS - (now - recent[0])) / 1000) : 0;
}

/** Records one message if both windows have room; otherwise returns how long until a slot frees up. */
export function takeVedaMessage(email: string, ip: string, now = Date.now()): { allowed: boolean; retryAfterSec: number; limit: number } {
  const limit = userLimit();
  const userKey = `u:${email.toLowerCase()}`;
  const ipKey = `ip:${ip}`;
  const wait = Math.max(check(userKey, limit, now), check(ipKey, IP_LIMIT, now));
  if (wait > 0) return { allowed: false, retryAfterSec: wait, limit };
  hits.get(userKey)!.push(now);
  hits.get(ipKey)!.push(now);
  if (hits.size > 10_000) {
    for (const [k, times] of hits) if (times.every((t) => now - t >= HOUR_MS)) hits.delete(k);
  }
  return { allowed: true, retryAfterSec: 0, limit };
}

const DAY_MS = 24 * HOUR_MS;
const INTERVIEWS_PER_DAY = 10;

/**
 * Starting a mock interview counts as 1 Veda message toward the hourly limit, plus a separate cap of
 * 10 interviews per user per day. (Upstash: a second Ratelimit.slidingWindow(10, "1 d") with prefix "veda:iv".)
 */
export function takeInterviewStart(email: string, ip: string, now = Date.now()): { allowed: boolean; retryAfterSec: number; reason?: "daily" | "hourly"; limit: number } {
  const dayKey = `iv:${email.toLowerCase()}`;
  const recent = (hits.get(dayKey) ?? []).filter((t) => now - t < DAY_MS);
  hits.set(dayKey, recent);
  if (recent.length >= INTERVIEWS_PER_DAY) {
    return { allowed: false, retryAfterSec: Math.ceil((DAY_MS - (now - recent[0])) / 1000), reason: "daily", limit: INTERVIEWS_PER_DAY };
  }
  const hourly = takeVedaMessage(email, ip, now);
  if (!hourly.allowed) return { ...hourly, reason: "hourly" };
  recent.push(now);
  return { allowed: true, retryAfterSec: 0, limit: INTERVIEWS_PER_DAY };
}
