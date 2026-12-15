import type { NextConfig } from "next";

const isDev = process.env.NODE_ENV !== "production";

/**
 * Content-Security-Policy. Monaco and Pyodide load from cdn.jsdelivr.net; Pyodide compiles WebAssembly
 * ('wasm-unsafe-eval'); Monaco and the Python worker use blob: workers. Next.js injects inline bootstrap
 * scripts on prerendered pages, which need 'unsafe-inline' (nonces would make every page dynamic).
 * All Anthropic calls go through our own API routes, so connect-src needs no third-party API host.
 */
const csp = [
  "default-src 'self'",
  `script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval' https://cdn.jsdelivr.net${isDev ? " 'unsafe-eval'" : ""}`,
  "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net",
  "font-src 'self' data: https://fonts.gstatic.com https://cdn.jsdelivr.net",
  "img-src 'self' data: blob:",
  `connect-src 'self' https://cdn.jsdelivr.net${isDev ? " ws:" : ""}`,
  "worker-src 'self' blob: https://cdn.jsdelivr.net",
  "frame-ancestors 'none'",
  "base-uri 'self'",
  "form-action 'self'",
  "object-src 'none'",
].join("; ");

const securityHeaders = [
  { key: "Content-Security-Policy", value: csp },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
  { key: "X-Content-Type-Options", value: "nosniff" },
];

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
  poweredByHeader: false,
  // Tailwind CSS is small: inline it so the first paint doesn't wait for a stylesheet request (LCP)
  experimental: { inlineCss: true },
  // inlined at build time so client components (Colab links) can read them
  env: {
    GITHUB_REPO: process.env.GITHUB_REPO ?? "",
    GITHUB_BRANCH: process.env.GITHUB_BRANCH ?? "",
  },
  // Files read with fs at request time, which the tracer can't infer from dynamic paths.
  outputFileTracingIncludes: {
    "/learn/**": ["./content/**/*.json"],
    "/interview": ["./content/**/*.json"],
    "/api/veda/**": ["./content/**/*.json"],
    "/opengraph-image": ["./public/brand/pylearn-mark.png"],
  },
  async headers() {
    return [{ source: "/(.*)", headers: securityHeaders }];
  },
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
