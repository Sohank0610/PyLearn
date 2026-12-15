import { expect, test } from "@playwright/test";
import { ADMIN, STUDENT } from "./helpers";

test.describe("Veda tutor (demo mode)", () => {
  test.use({ storageState: STUDENT });

  test("Ctrl+K opens the sheet; chips stream replies; the demo banner shows", async ({ page }) => {
    await page.goto("/learn/1/looping");
    await page.getByRole("button", { name: /Ask Veda about Looping/ }).waitFor(); // hydrated: the Ctrl+K listener is attached
    await page.getByRole("heading", { name: "Looping", level: 1 }).click(); // give the page keyboard focus
    await page.keyboard.press("Control+k");
    const sheet = page.getByRole("dialog");
    await expect(sheet.getByText("Talking about:")).toBeVisible();
    await sheet.getByRole("button", { name: /Explain topic/ }).click();
    await expect(sheet.getByText(/Check yourself/)).toBeVisible();
    await expect(sheet.getByText(/Demo mode: Veda is replying with sample answers/)).toBeVisible();
    await sheet.getByRole("button", { name: /Quiz me/ }).click();
    await expect(sheet.locator("fieldset")).toHaveCount(3);
    await sheet.getByRole("button", { name: /Explain like I'm 10/ }).click();
    await expect(sheet.getByText(/tiffin box|cricket coach/)).toBeVisible();
  });

  test("/veda page shows the starters and answers one", async ({ page }) => {
    await page.goto("/veda");
    await page.getByRole("button", { name: "Why do I get IndentationError?" }).click();
    await expect(page.getByText(/never mix tabs and spaces/)).toBeVisible();
  });
});

test.describe("Veda rate limit", () => {
  test.use({ storageState: ADMIN });

  test("the message after the hourly limit gets 429 and the chat shows the card @local", async ({ page }) => {
    await page.goto("/veda");
    // the e2e server runs with VEDA_RATE_LIMIT_PER_HOUR=12
    for (let i = 0; i < 12; i++) {
      const r = await page.request.post("/api/veda", { data: { mode: "tutor", action: "hint", messages: [{ role: "user", content: `q${i}` }] } });
      expect(r.status()).toBe(200);
      await r.text();
    }
    const r = await page.request.post("/api/veda", { data: { mode: "tutor", action: "hint", messages: [{ role: "user", content: "one more" }] } });
    expect(r.status()).toBe(429);
    expect((await r.json()).error).toBe("rate_limited");
    const box = page.getByRole("textbox", { name: "Message Veda" });
    await box.fill("still there?");
    await box.press("Enter");
    await expect(page.getByText(/You've reached 12 messages this hour\. Try again in \d+ min\./)).toBeVisible();
  });
});

test("POST /api/veda without a session is 401", async ({ request }) => {
  const r = await request.post("/api/veda", { data: { mode: "tutor", action: "chat", messages: [{ role: "user", content: "hi" }] } });
  expect(r.status()).toBe(401);
});
