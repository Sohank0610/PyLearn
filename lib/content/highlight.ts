import "server-only";
import { createCssVariablesTheme, createHighlighter, type Highlighter } from "shiki";

/**
 * Shiki runs at build time only (server components), so no highlighter JS ships to the browser.
 * Colours come from CSS variables (--shiki-* mapped to the --code-* design tokens in globals.css).
 */
export const shikiTheme = createCssVariablesTheme({ name: "pylearn-css-vars", variablePrefix: "--shiki-", fontStyle: true });

let highlighter: Promise<Highlighter> | null = null;
export function getHighlighter() {
  highlighter ??= createHighlighter({ themes: [shikiTheme], langs: ["python", "text", "bash", "json"] });
  return highlighter;
}

export async function highlightPython(code: string): Promise<string> {
  const h = await getHighlighter();
  return h.codeToHtml(code.replace(/\n+$/, ""), { lang: "python", theme: "pylearn-css-vars" });
}
