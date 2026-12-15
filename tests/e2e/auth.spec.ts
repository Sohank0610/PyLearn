import { expect, test } from "@playwright/test";
import { STUDENT, TEACHER } from "./helpers";

test.describe("logged out", () => {
  for (const path of ["/dashboard", "/learn/1/looping", "/veda", "/profile", "/interview", "/playground"]) {
    test(`${path} redirects to login`, async ({ page }) => {
      await page.goto(path);
      await expect(page).toHaveURL(new RegExp(`/login\\?next=${encodeURIComponent(path).replace(/%2F/g, "(%2F|/)")}`));
    });
  }

  test("login returns to the original page", async ({ page }) => {
    await page.goto("/learn/1/looping");
    await page.getByRole("button", { name: /Continue as Student/ }).click();
    await expect(page).toHaveURL(/\/learn\/1\/looping/);
  });

  test("teacher and admin demo buttons log in", async ({ browser }) => {
    for (const role of ["Teacher", "Admin"]) {
      const ctx = await browser.newContext();
      const page = await ctx.newPage();
      await page.goto("/login");
      await page.getByRole("button", { name: new RegExp(`Continue as ${role}`) }).click();
      await expect(page).toHaveURL(/\/dashboard/);
      await ctx.close();
    }
  });

  test("wrong password shows the inline error", async ({ page }) => {
    await page.goto("/login");
    await page.getByLabel("Email").fill("student@pylearn.demo");
    await page.getByLabel("Password", { exact: true }).fill("wrong-password");
    await page.getByRole("button", { name: "Sign in", exact: true }).click();
    await expect(page.getByText(/don't match a demo account/)).toBeVisible();
  });

  test("open redirect guard: //evil.com goes to the dashboard", async ({ page }) => {
    await page.goto("/login?next=//evil.com");
    await page.getByRole("button", { name: /Continue as Student/ }).click();
    await expect(page).toHaveURL(/\/dashboard$/);
    expect(new URL(page.url()).host).not.toContain("evil.com");
  });
});

test.describe("roles", () => {
  test("a student is kept out of /teacher", async ({ browser }) => {
    const ctx = await browser.newContext({ storageState: STUDENT });
    const page = await ctx.newPage();
    await page.goto("/teacher");
    await expect(page).toHaveURL(/\/dashboard/);
    await expect(page.getByText("Teachers only")).toBeVisible();
    await ctx.close();
  });

  test("a teacher can open /teacher", async ({ browser }) => {
    const ctx = await browser.newContext({ storageState: TEACHER });
    const page = await ctx.newPage();
    await page.goto("/teacher");
    await expect(page.getByRole("heading", { name: "Class progress" })).toBeVisible();
    await ctx.close();
  });
});
