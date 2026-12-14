import "server-only";

/**
 * In-memory sliding-window limiter for login attempts: max 10 per minute per IP.
 * Demo only: memory resets on restart and isn't shared between server instances.
 * Production swap: Upstash Redis (@upstash/ratelimit) with Ratelimit.slidingWindow(10, "1 m").
 */
const WINDOW_MS = 60_000;
const MAX_ATTEMPTS = 10;
const attempts = new Map<string, number[]>();

export function takeLoginAttempt(ip: string, now = Date.now()): { allowed: boolean; retryAfterSec: number } {
  const recent = (attempts.get(ip) ?? []).filter((t) => now - t < WINDOW_MS);
  if (recent.length >= MAX_ATTEMPTS) {
    attempts.set(ip, recent);
    return { allowed: false, retryAfterSec: Math.ceil((WINDOW_MS - (now - recent[0])) / 1000) };
  }
  recent.push(now);
  attempts.set(ip, recent);
  // Keep the map small.
  if (attempts.size > 5_000) {
    for (const [key, times] of attempts) if (times.every((t) => now - t >= WINDOW_MS)) attempts.delete(key);
  }
  return { allowed: true, retryAfterSec: 0 };
}

export function clientIp(headers: Headers): string {
  return headers.get("x-forwarded-for")?.split(",")[0]?.trim() || headers.get("x-real-ip") || "local";
}
