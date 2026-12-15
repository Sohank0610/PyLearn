/**
 * Validates every content/unit-N/<slug>.json file:
 *   1. parses it with the Zod topic schema used by the site,
 *   2. checks the counts (4 examples, 10 practice at 4/3/3, 10 interview at 4/4/2,
 *      3 coding at easy/medium/hard, 5 tests each with 2 visible),
 *   3. checks the slug and unit against lib/syllabus.ts and that coding ids are unique across topics.
 *   4. every topic in lib/syllabus.ts must have a file (27 in total).
 * Prints a table (topic -> ✅/❌ with reasons) and exits with code 1 if anything fails.
 *
 * Run: npm run validate:content
 * (Running the code samples is done by `python scripts/check_content.py` / `python content-src/build_all.py`.)
 */
import { readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { z } from "zod";
import { TopicContentSchema, type TopicContent } from "../lib/content/schema";
import { ALL_TOPICS } from "../lib/syllabus";

const ROOT = path.resolve(__dirname, "..");
const CONTENT = path.join(ROOT, "content");

type Row = { topic: string; ok: boolean; reasons: string[] };

function countBy<T extends string>(items: { [k: string]: unknown }[], key: string, values: readonly T[]) {
  return values.map((v) => items.filter((i) => i[key] === v).length);
}

function checkCounts(t: TopicContent): string[] {
  const r: string[] = [];
  if (t.examples.length !== 4) r.push(`${t.examples.length} examples (want 4)`);
  const [mcq, output, fill] = countBy(t.practice, "type", ["mcq", "output", "fill"] as const);
  if (t.practice.length !== 10 || mcq !== 4 || output !== 3 || fill !== 3)
    r.push(`practice ${t.practice.length} = ${mcq} mcq/${output} output/${fill} fill (want 4/3/3)`);
  const [basic, inter, adv] = countBy(t.interview, "level", ["basic", "intermediate", "advanced"] as const);
  if (t.interview.length !== 10 || basic !== 4 || inter !== 4 || adv !== 2)
    r.push(`interview ${t.interview.length} = ${basic}/${inter}/${adv} (want 4/4/2)`);
  const diffs = t.coding.map((c) => c.difficulty).join(",");
  if (diffs !== "easy,medium,hard") r.push(`coding difficulties [${diffs}] (want easy,medium,hard)`);
  for (const c of t.coding) {
    const visible = c.tests.filter((x) => !x.hidden).length;
    if (c.tests.length !== 5 || visible !== 2) r.push(`coding ${c.id}: ${c.tests.length} tests, ${visible} visible (want 5, 2 visible)`);
  }
  return r;
}

function main() {
  const rows: Row[] = [];
  const seenIds = new Map<string, string>();
  const files = readdirSync(CONTENT, { withFileTypes: true })
    .filter((d) => d.isDirectory() && /^unit-\d$/.test(d.name))
    .flatMap((d) =>
      readdirSync(path.join(CONTENT, d.name))
        .filter((f) => f.endsWith(".json"))
        .map((f) => path.join(d.name, f))
    )
    .sort();

  for (const rel of files) {
    const unit = Number(rel.match(/unit-(\d)/)![1]);
    const slug = path.basename(rel, ".json");
    const label = `${unit}/${slug}`;
    const reasons: string[] = [];

    let json: unknown;
    try {
      json = JSON.parse(readFileSync(path.join(CONTENT, rel), "utf8"));
    } catch (e) {
      rows.push({ topic: label, ok: false, reasons: [`invalid JSON: ${(e as Error).message}`] });
      continue;
    }
    const parsed = TopicContentSchema.safeParse(json);
    if (!parsed.success) {
      rows.push({ topic: label, ok: false, reasons: [z.prettifyError(parsed.error).replace(/\n/g, " ")] });
      continue;
    }
    const t = parsed.data;

    const syl = ALL_TOPICS.find((x) => x.unit === unit && x.slug === slug);
    if (!syl) reasons.push(`not in lib/syllabus.ts as unit ${unit}`);
    if (t.id !== slug) reasons.push(`id "${t.id}" doesn't match file name`);
    if (t.unit !== unit) reasons.push(`unit ${t.unit} doesn't match folder unit-${unit}`);
    if (syl && t.title !== syl.title) reasons.push(`title differs from syllabus ("${syl.title}")`);

    reasons.push(...checkCounts(t));
    for (const c of t.coding) {
      const other = seenIds.get(c.id);
      if (other) reasons.push(`coding id ${c.id} already used in ${other}`);
      seenIds.set(c.id, label);
    }
    rows.push({ topic: label, ok: reasons.length === 0, reasons });
  }

  // every syllabus topic must have a content file
  for (const t of ALL_TOPICS) {
    const label = `${t.unit}/${t.slug}`;
    if (!rows.some((r) => r.topic === label)) rows.push({ topic: label, ok: false, reasons: ["missing content file"] });
  }
  rows.sort((a, b) => a.topic.localeCompare(b.topic, "en", { numeric: true }));

  const width = Math.max(...rows.map((r) => r.topic.length), 10);
  console.log(`${"Topic".padEnd(width)}  Result`);
  console.log("-".repeat(width + 40));
  for (const r of rows) console.log(`${r.topic.padEnd(width)}  ${r.ok ? "✅" : "❌ " + r.reasons.join("; ")}`);
  const bad = rows.filter((r) => !r.ok).length;
  console.log("-".repeat(width + 40));
  console.log(`${rows.length - bad}/${rows.length} topics valid`);
  process.exit(bad ? 1 : 0);
}

main();
