import { chromium, type FullConfig } from "@playwright/test";
import { mkdirSync } from "node:fs";

/** Logs in once per demo role and saves the session (the login limiter allows 10 attempts per minute). */
export default async function globalSetup(config: FullConfig) {
  const { baseURL, channel } = config.projects[0].use;
  mkdirSync("tests/e2e/.auth", { recursive: true });
  const browser = await chromium.launch({ channel: channel || undefined });
  for (const role of ["Student", "Teacher", "Admin"] as const) {
    const page = await browser.newPage();
    await page.goto(`${baseURL}/login`);
    await page.getByRole("button", { name: new RegExp(`Continue as ${role}`) }).click();
    await page.waitForURL(/\/dashboard/);
    await page.context().storageState({ path: `tests/e2e/.auth/${role.toLowerCase()}.json` });
    await page.close();
  }
  await browser.close();
}
