import "server-only";
import { readFile } from "node:fs/promises";
import path from "node:path";
import { z } from "zod";
import { TopicContentSchema, type TopicContent } from "./schema";

const CONTENT_DIR = path.join(process.cwd(), "content");

export const contentPath = (unit: number | string, slug: string) => path.join(CONTENT_DIR, `unit-${unit}`, `${slug}.json`);

/**
 * Reads and validates one topic's JSON at build time.
 * - Missing file: returns null, so the page shows "Content coming soon".
 * - Unreadable JSON or a schema mismatch: throws, which fails `next build` with the file and the field.
 */
export async function getTopicContent(unit: number | string, slug: string): Promise<TopicContent | null> {
  const file = contentPath(unit, slug);
  const rel = path.relative(process.cwd(), file).replaceAll("\\", "/");

  let raw: string;
  try {
    raw = await readFile(file, "utf8");
  } catch (e) {
    if ((e as NodeJS.ErrnoException).code === "ENOENT") return null;
    throw e;
  }

  let json: unknown;
  try {
    json = JSON.parse(raw);
  } catch (e) {
    throw new Error(`[content] ${rel} is not valid JSON: ${(e as Error).message}`);
  }

  const parsed = TopicContentSchema.safeParse(json);
  if (!parsed.success) {
    throw new Error(`[content] ${rel} does not match the topic schema:\n${z.prettifyError(parsed.error)}`);
  }
  const content = parsed.data;
  if (String(content.unit) !== String(unit) || content.id !== slug) {
    throw new Error(`[content] ${rel}: "unit"/"id" (${content.unit}/${content.id}) must match the file location (${unit}/${slug})`);
  }
  return content;
}
