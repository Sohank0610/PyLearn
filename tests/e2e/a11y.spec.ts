import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";
import { ADMIN, STUDENT, TEACHER } from "./helpers";

/** axe (WCAG 2.1 A/AA): no serious or critical violations. */
async function audit(page: Page, label: string) {
  const res = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]).analyze();
  const bad = res.violations.filter((v) => v.impact === "serious" || v.impact === "critical");
  expect(bad.map((v) => `${label}: ${v.id} (${v.impact}) ${v.nodes.slice(0, 3).map((n) => n.target.join(" ")).join(" | ")}`)).toEqual([]);
}

const settle = async (page: Page) => {
  await page.waitForLoadState("networkidle").catch(() => {});
  await page.waitForTimeout(500);
};

test.describe("public pages", () => {
  for (const path of ["/", "/login", "/learn"]) {
    test(`axe ${path}`, async ({ page }) => {
      await page.goto(path);
      await settle(page);
      await audit(page, path);
    });
  }
});

test.describe("student pages", () => {
  test.use({ storageState: STUDENT });
  for (const path of ["/dashboard", "/veda", "/veda/interview", "/interview", "/playground"]) {
    test(`axe ${path}`, async ({ page }) => {
      await page.goto(path);
      await settle(page);
      await audit(page, path);
    });
  }
  for (const tab of ["theory", "code", "practice", "interview", "coding"]) {
    test(`axe /learn/1/looping?tab=${tab}`, async ({ page }) => {
      await page.goto(`/learn/1/looping?tab=${tab}`);
      await settle(page);
      await audit(page, `looping ${tab}`);
    });
  }
});

test.describe("teacher and admin", () => {
  test("axe /teacher (teacher)", async ({ browser }) => {
    const ctx = await browser.newContext({ storageState: TEACHER });
    const page = await ctx.newPage();
    await page.goto("/teacher");
    await settle(page);
    await audit(page, "/teacher");
    await ctx.close();
  });
  test("axe /teacher?tab=usage (admin)", async ({ browser }) => {
    const ctx = await browser.newContext({ storageState: ADMIN });
    const page = await ctx.newPage();
    await page.goto("/teacher?tab=usage");
    await settle(page);
    await audit(page, "/teacher usage");
    await ctx.close();
  });
});
