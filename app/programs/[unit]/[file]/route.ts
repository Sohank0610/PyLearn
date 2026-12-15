import { readFile } from "node:fs/promises";
import path from "node:path";
import { ALL_TOPICS, programPath } from "@/lib/syllabus";

/** Serves the 27 topic programs from python-programs/ as plain text (used by the Unit IV "Run this on your PC" box). */
export function generateStaticParams() {
  return ALL_TOPICS.map((t) => {
    const [unit, file] = programPath(t).split("/");
    return { unit, file };
  });
}

export async function GET(_req: Request, ctx: RouteContext<"/programs/[unit]/[file]">) {
  const { unit, file } = await ctx.params;
  const known = ALL_TOPICS.some((t) => programPath(t) === `${unit}/${file}`);
  if (!known) return new Response("Not found", { status: 404 });
  const body = await readFile(path.join(process.cwd(), "python-programs", unit, file), "utf8");
  return new Response(body, {
    headers: {
      "Content-Type": "text/x-python; charset=utf-8",
      "Content-Disposition": `inline; filename="${file}"`,
      "Cache-Control": "public, max-age=3600",
    },
  });
}
