import { readFileSync } from "node:fs";
import type { Page, Locator } from "@playwright/test";

export const STUDENT = "tests/e2e/.auth/student.json";
export const TEACHER = "tests/e2e/.auth/teacher.json";
export const ADMIN = "tests/e2e/.auth/admin.json";

/** Replace the text of the first Monaco editor inside `scope`. */
export async function setEditor(page: Page, scope: Locator, text: string) {
  await scope.locator(".monaco-editor .view-lines").first().click();
  await page.evaluate((t) => {
    const w = window as unknown as { monaco: { editor: { getEditors(): { hasTextFocus(): boolean; executeEdits(s: string, e: unknown[]): void; getModel(): { getFullModelRange(): unknown } }[] } } };
    const ed = w.monaco.editor.getEditors().find((e) => e.hasTextFocus())!;
    ed.executeEdits("e2e", [{ range: ed.getModel().getFullModelRange(), text: t }]);
  }, text);
}

export type Topic = {
  examples: { title: string; expectedOutput: string; runnable: boolean }[];
  practice: { type: "mcq" | "output" | "fill"; answer: string }[];
  coding: { title: string; solution: string; starter: string }[];
};
export const topic = (unit: number, slug: string): Topic => JSON.parse(readFileSync(`content/unit-${unit}/${slug}.json`, "utf8"));

/** Collect console errors and CSP violations for a page. */
export function watchConsole(page: Page) {
  const errors: string[] = [];
  page.on("console", (m) => {
    if (m.type() === "error") errors.push(m.text().slice(0, 300));
  });
  page.on("pageerror", (e) => errors.push(`pageerror: ${e.message.slice(0, 300)}`));
  return errors;
}
