/**
 * Sanitise a post-login redirect target. Only same-site paths are allowed:
 * must start with "/" and not "//" or "/\" (protocol-relative URLs would leave the site).
 * Used by the proxy, the server helpers and the login form, so it has no server-only imports.
 */
export function safeNext(next: string | null | undefined, fallback = "/dashboard"): string {
  if (!next) return fallback;
  let value = next;
  try {
    value = decodeURIComponent(next);
  } catch {
    return fallback;
  }
  if (!value.startsWith("/") || value.startsWith("//") || value.startsWith("/\\")) return fallback;
  if (/[\r\n\t]/.test(value)) return fallback;
  if (value === "/login" || value.startsWith("/login?") || value.startsWith("/api/")) return fallback;
  return value;
}
