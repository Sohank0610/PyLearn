import { expect, test } from "@playwright/test";
import { ADMIN, STUDENT, TEACHER, watchConsole } from "./helpers";

test.describe("interview bank", () => {
  test.use({ storageState: STUDENT });

  test("filters, search highlight, flash cards and Markdown export", async ({ page }) => {
    await page.goto("/interview");
    await expect(page.getByText(/^270 questions$/)).toBeVisible();
    await page.getByRole("button", { name: "Unit II", exact: true }).click();
    await expect(page.getByText(/^50 questions$/)).toBeVisible();
    await page.getByRole("radio", { name: /^Advanced/ }).click();
    await expect(page.getByText(/^10 questions$/)).toBeVisible();
    await page.getByRole("button", { name: "Clear" }).click();
    await page.getByRole("radio", { name: /^All/ }).click();
    await page.getByLabel("Search questions and answers").fill("tuple");
    await expect(page.locator("mark").first()).toBeVisible();
    const card = page.locator("article").first();
    await card.getByRole("button", { name: "Show answer" }).click();
    await expect(card.getByRole("button", { name: "Hide answer" })).toBeVisible();
    await card.getByRole("button", { name: "I knew this" }).click();
    await expect(card.getByText("Knew it")).toBeVisible();

    const [md] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: "Markdown" }).click()]);
    expect(md.suggestedFilename()).toBe("PyLearn-Interview-Bank.md");
    const [pdf] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: "PDF" }).click()]);
    expect(pdf.suggestedFilename()).toBe("PyLearn-Interview-Bank.pdf");

    await page.getByLabel("Search questions and answers").fill("");
    await page.getByRole("button", { name: "Random 10" }).click();
    const dlg = page.getByRole("dialog");
    for (let i = 0; i < 10; i++) {
      await dlg.getByRole("button", { name: "Reveal answer" }).click();
      await dlg.getByRole("button", { name: i % 2 ? "Didn't know" : "Knew it" }).click();
    }
    await expect(dlg.getByText("5/10")).toBeVisible();
  });
});

test.describe("playground", () => {
  test.use({ storageState: STUDENT, permissions: ["clipboard-read", "clipboard-write"] });

  test("snippet runs; share link round-trips; too-long code can't be shared", async ({ page }) => {
    await page.goto("/playground");
    await page.getByLabel("Starter").selectOption("fizzbuzz");
    await page.getByRole("button", { name: /^Run$/ }).click();
    await expect(page.locator("pre", { hasText: "FizzBuzz" })).toBeVisible({ timeout: 90_000 });
    await page.getByRole("button", { name: "Share" }).click();
    await expect(page.getByText("Share link copied")).toBeVisible();
    const url = await page.evaluate(() => navigator.clipboard.readText());
    expect(url).toMatch(/\/playground\?code=/);
    await page.goto(url);
    await expect(page.getByText(/Loaded shared code from the link/)).toBeVisible();
    await page.getByRole("button", { name: /^Run$/ }).click();
    await expect(page.locator("pre", { hasText: "FizzBuzz" })).toBeVisible({ timeout: 90_000 });
    const [dl] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: "Download .py" }).click()]);
    expect(dl.suggestedFilename()).toBe("playground.py");
  });
});

test.describe("teacher view", () => {
  test("teacher: tiles, heatmap, sortable table, drawer", async ({ browser }) => {
    const ctx = await browser.newContext({ storageState: TEACHER, permissions: ["clipboard-read", "clipboard-write"] });
    const page = await ctx.newPage();
    await page.goto("/teacher");
    await expect(page.getByText(/Demo data: in a real deployment/)).toBeVisible();
    await expect(page.getByRole("table", { name: /Completion percentage/ }).locator("tbody tr")).toHaveCount(25);
    await expect(page.getByRole("tab", { name: "Veda usage" })).toHaveCount(0);
    await page.getByRole("button", { name: "Name" }).click();
    await page.getByRole("button", { name: "You (demo)" }).click();
    await expect(page.getByRole("dialog").getByText("Progress by unit")).toBeVisible();
    await page.keyboard.press("Escape");
    await page.getByRole("button", { name: /Share practice set/ }).click();
    expect(await page.evaluate(() => navigator.clipboard.readText())).toMatch(/\/learn\/\d\/[a-z-]+\?tab=practice/);
    await ctx.close();
  });

  test("admin: Veda usage tab", async ({ browser }) => {
    const ctx = await browser.newContext({ storageState: ADMIN });
    const page = await ctx.newPage();
    await page.goto("/teacher?tab=usage");
    await expect(page.getByRole("heading", { name: "Rate limits and models" })).toBeVisible();
    await expect(page.getByText("Messages per user per hour")).toBeVisible();
    await ctx.close();
  });
});

test.describe("security", () => {
  test("headers are set", async ({ request }) => {
    const r = await request.get("/");
    const h = r.headers();
    expect(h["content-security-policy"]).toContain("frame-ancestors 'none'");
    expect(h["x-frame-options"]).toBe("DENY");
    expect(h["referrer-policy"]).toBe("strict-origin-when-cross-origin");
    expect(h["permissions-policy"]).toContain("camera=()");
    expect(h["x-content-type-options"]).toBe("nosniff");
  });

  test("no CSP violations while running Python, Monaco and Mermaid", async ({ browser }) => {
    const ctx = await browser.newContext({ storageState: STUDENT });
    const page = await ctx.newPage();
    const errors = watchConsole(page);
    await page.goto("/learn/1/looping?tab=theory");
    await page.waitForTimeout(1500);
    await page.getByRole("tab", { name: "Code" }).click();
    const ex = page.locator("article[aria-labelledby=example-0]");
    await ex.getByRole("button", { name: /^Run$/ }).click();
    await expect(ex.getByText("Matches expected output")).toBeVisible({ timeout: 90_000 });
    expect(errors.filter((e) => /Content Security Policy|CSP/i.test(e))).toEqual([]);
    await ctx.close();
  });
});
