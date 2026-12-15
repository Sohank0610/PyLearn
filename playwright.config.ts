import { defineConfig, devices } from "@playwright/test";

/**
 * End-to-end tests against a production build (`npm run build` first).
 * Demo mode (no ANTHROPIC_API_KEY) and a low Veda limit so the 429 path is reachable.
 * Locally on Windows without Playwright's Chromium: PW_CHANNEL=msedge npm run test:e2e
 * Smoke-test a deployment instead: E2E_BASE_URL=https://pylearn-demo.vercel.app npx playwright test --grep-invert @local
 */
const PORT = Number(process.env.E2E_PORT ?? 3100);
const LIVE = process.env.E2E_BASE_URL?.replace(/\/$/, "");

export default defineConfig({
  testDir: "tests/e2e",
  timeout: 120_000,
  expect: { timeout: 20_000 },
  fullyParallel: false,
  workers: 1,
  retries: process.env.CI ? 1 : 0,
  reporter: process.env.CI ? [["github"], ["list"]] : "list",
  globalSetup: "./tests/e2e/global-setup.ts",
  use: {
    ...devices["Desktop Chrome"],
    baseURL: LIVE ?? `http://localhost:${PORT}`,
    channel: process.env.PW_CHANNEL || undefined,
    trace: "retain-on-failure",
  },
  webServer: LIVE ? undefined : {
    command: `npx next start -p ${PORT}`,
    url: `http://localhost:${PORT}/login`,
    reuseExistingServer: false,
    timeout: 120_000,
    env: { ANTHROPIC_API_KEY: "", VEDA_RATE_LIMIT_PER_HOUR: "12" },
  },
});
