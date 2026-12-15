// Copies python-programs/unit-N/*.py (and Unit V notebooks) to public/programs/unit-N/ so the
// topic pages' "Download .py" buttons are plain static files. Runs before `next dev` and `next build`.
import { cpSync, mkdirSync, readdirSync, rmSync } from "node:fs";
import path from "node:path";

const root = path.resolve(import.meta.dirname, "..");
const src = path.join(root, "python-programs");
const dest = path.join(root, "public", "programs");

rmSync(dest, { recursive: true, force: true });
let count = 0;
for (const unit of readdirSync(src).filter((d) => /^unit-\d$/.test(d))) {
  mkdirSync(path.join(dest, unit), { recursive: true });
  for (const file of readdirSync(path.join(src, unit))) {
    if (/^\d{2}_.+\.(py|ipynb)$/.test(file)) {
      cpSync(path.join(src, unit, file), path.join(dest, unit, file));
      count++;
    }
  }
}
for (const file of ["README.md", "requirements-unit5.txt", "run_all.py"]) {
  try {
    cpSync(path.join(src, file), path.join(dest, file));
    count++;
  } catch {
    /* optional */
  }
}
console.log(`copy-programs: ${count} files -> public/programs`);
