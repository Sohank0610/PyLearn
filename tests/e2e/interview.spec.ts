import { expect, test } from "@playwright/test";
import { TEACHER, setEditor } from "./helpers";

test.use({ storageState: TEACHER });

test("a full 5-question demo interview -> report -> PDF -> dashboard trend", async ({ page }) => {
  await page.goto("/learn/1/looping?tab=interview");
  await page.getByRole("link", { name: /Mock interview on this topic/ }).click();
  await expect(page.getByText(/Selected:\s*Looping/)).toBeVisible();
  await page.getByRole("button", { name: /Start interview/ }).click();
  await expect(page).toHaveURL(/\/veda\/interview\/[0-9a-f-]{36}$/);
  const log = page.getByRole("log");
  await expect(log.getByText(/I'll be your interviewer today/)).toBeVisible();

  const box = page.locator("#iv-answer");
  const say = async (text: string) => {
    await box.fill(text);
    await page.getByRole("button", { name: /Submit answer/ }).click();
    await expect(box).toBeEnabled();
  };
  const answers = [
    "== compares values while is compares identity, for example two equal lists",
    "A list is mutable and a tuple is immutable",
    "It calls the parent constructor so the parent's attributes are set",
    "try runs code, except handles errors, else runs if none, finally always runs",
  ];
  for (const [i, a] of answers.entries()) {
    await expect(page.getByText(`${i + 1} / 5`, { exact: true })).toBeVisible();
    await say(a);
    await say("Here is my follow-up answer with a bit more detail.");
    await expect(log.getByText(new RegExp(`^Question ${i + 1}: \\d+\\.\\d / 10$`))).toBeVisible();
  }

  // coding: a correct solution passes all tests including hidden ones
  await expect(page.getByText("5 / 5", { exact: true })).toBeVisible();
  const panel = page.getByRole("region", { name: "Current question" });
  await expect(panel.locator(".monaco-editor")).toBeVisible({ timeout: 60_000 });
  await setEditor(page, panel, "def reverse_string(s):\n    return s[::-1]\n");
  await page.getByRole("button", { name: /Submit solution/ }).click();
  await expect(log.getByText(/Submitted code: 5\/5 tests passed/)).toBeVisible({ timeout: 90_000 });
  // the last answer ends the interview: the page moves to the report, so don't wait for the box again
  await box.fill("O(n) time, and an empty string returns an empty string.");
  await page.getByRole("button", { name: /Submit answer/ }).click();

  await expect(page).toHaveURL(/\/report$/, { timeout: 30_000 });
  await expect(page.getByText("Mock interview report")).toBeVisible();
  await expect(page.locator(".recharts-radar")).toHaveCount(1);
  const [download] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: /Download PDF/ }).click()]);
  expect(download.suggestedFilename()).toMatch(/^PyLearn-Interview-\d{4}-\d{2}-\d{2}\.pdf$/);

  await page.goto("/dashboard");
  await expect(page.getByText(/Best: \d+\.\d \/ 10/)).toBeVisible();
  await expect(page.locator(".recharts-line-dots circle, .recharts-dot")).toHaveCount(1);
});
