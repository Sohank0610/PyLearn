import { readdirSync } from "node:fs";
import { expect, test } from "@playwright/test";
import { STUDENT, watchConsole } from "./helpers";

test.use({ storageState: STUDENT });

const topics = [1, 2, 3, 4, 5].flatMap((u) => readdirSync(`content/unit-${u}`).filter((f) => f.endsWith(".json")).map((f) => ({ unit: u, slug: f.replace(".json", "") })));

test("27 topic files exist", () => {
  expect(topics).toHaveLength(27);
});

for (const t of topics) {
  test(`${t.unit}/${t.slug}: all 5 tabs render without console errors`, async ({ page }) => {
    const errors = watchConsole(page);
    await page.goto(`/learn/${t.unit}/${t.slug}`);
    for (const name of ["Theory", "Code", "Practice", "Interview Q&A", "Coding Questions"]) {
      await page.getByRole("tab", { name }).click();
      await expect(page.getByRole("tabpanel", { name })).toBeVisible();
    }
    expect(errors).toEqual([]);
  });
}
