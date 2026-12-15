import { expect, test } from "@playwright/test";
import { STUDENT, setEditor, topic } from "./helpers";

test.use({ storageState: STUDENT });
const looping = topic(1, "looping");

test("an example run matches the expected output", async ({ page }) => {
  await page.goto("/learn/1/looping?tab=code");
  const ex = page.locator("article[aria-labelledby=example-0]");
  await ex.getByRole("button", { name: /^Run$/ }).click();
  await expect(ex.getByText("Matches expected output")).toBeVisible({ timeout: 90_000 });
});

test("an infinite loop is stopped after 8s and the next run still works", async ({ page }) => {
  await page.goto("/learn/1/looping?tab=code");
  const ex = page.locator("article[aria-labelledby=example-0]");
  await expect(ex.locator(".monaco-editor")).toBeVisible({ timeout: 60_000 });
  await setEditor(page, ex, "while True:\n    pass");
  await ex.getByRole("button", { name: /^Run$/ }).click();
  await expect(ex.getByText(/Stopped after 8s: is there an infinite loop\?/)).toBeVisible({ timeout: 90_000 });
  await expect(ex.getByRole("button", { name: "Ask Veda why" })).toBeVisible();
  await setEditor(page, ex, 'print("ok")');
  await ex.getByRole("button", { name: /^Run$/ }).click();
  await expect(ex.locator("pre", { hasText: /^ok$/ })).toBeVisible({ timeout: 60_000 });
});

test("practice: answering all 10 correctly shows 10/10", async ({ page }) => {
  await page.goto("/learn/1/looping?tab=practice");
  for (const [i, q] of looping.practice.entries()) {
    const card = page.locator("form").filter({ has: page.getByRole("button", { name: /Submit/ }) }).first();
    if (q.type === "mcq") await card.locator(`input[type=radio][value="${q.answer.replace(/"/g, '\\"')}"]`).check();
    else await card.getByLabel(q.type === "output" ? "Your predicted output" : "The missing piece (____)").fill(q.answer);
    await card.getByRole("button", { name: "Submit" }).click();
    await expect(page.getByText("Correct!")).toBeVisible();
    await page.getByRole("button", { name: i === looping.practice.length - 1 ? /See my score/ : /Next question/ }).click();
  }
  await expect(page.getByRole("heading", { name: "10/10" })).toBeVisible();
});

test("coding: the starter fails a test, the solution passes all 5 hidden and visible tests", async ({ page }) => {
  await page.goto("/learn/1/looping?tab=coding");
  await page.getByRole("button", { name: /Open problem|Solve again/ }).first().click();
  const editor = page.getByRole("region", { name: "Your solution" });
  await expect(editor.locator(".monaco-editor")).toBeVisible({ timeout: 60_000 });
  await setEditor(page, editor, looping.coding[0].starter);
  await editor.getByRole("button", { name: /Run tests/ }).click();
  await expect(editor.getByText(/[0-4]\/5 tests passed/)).toBeVisible({ timeout: 90_000 });
  await setEditor(page, editor, looping.coding[0].solution);
  await editor.getByRole("button", { name: /Run tests/ }).click();
  await expect(editor.getByText(/Solved! All 5 tests passed/)).toBeVisible({ timeout: 90_000 });

  // the solve shows up on the dashboard (+30 XP)
  await page.goto("/dashboard");
  const xpTile = page.locator("div").filter({ has: page.getByText("XP", { exact: true }) }).last();
  await expect(xpTile.getByText(/^\d+$/)).toHaveText(/^(3\d|[4-9]\d|\d{3,})$/);
});
