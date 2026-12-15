// Fails if any client bundle in .next/static mentions ANTHROPIC (the Veda key is server-only).
// Run after `npm run build`:  npm run test:bundle
import { readdirSync, readFileSync, statSync, existsSync } from "node:fs";
import path from "node:path";

const root = path.join(process.cwd(), ".next", "static");
if (!existsSync(root)) {
  console.error("✗ .next/static not found. Run `npm run build` first.");
  process.exit(1);
}
const files = [];
const walk = (dir) => {
  for (const name of readdirSync(dir)) {
    const p = path.join(dir, name);
    if (statSync(p).isDirectory()) walk(p);
    else if (/\.(js|mjs|css|json|txt|map)$/.test(name)) files.push(p);
  }
};
walk(root);
const needles = ["ANTHROPIC", "sk-ant-"];
const hits = files.filter((f) => {
  const text = readFileSync(f, "utf8");
  return needles.some((n) => text.includes(n));
});
if (hits.length) {
  console.error(`✗ Found ${needles.join(" / ")} in ${hits.length} client file(s):`);
  for (const h of hits) console.error("  " + path.relative(process.cwd(), h));
  process.exit(1);
}
console.log(`✓ ${files.length} client files checked: no ANTHROPIC or sk-ant- in .next/static`);
