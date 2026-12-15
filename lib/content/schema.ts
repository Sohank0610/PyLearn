import { z } from "zod";

/**
 * Topic content schema. Every /content/unit-{N}/{slug}.json file is validated against this at build time.
 * Types are inferred from the schemas, so the JSON and the UI can never drift apart.
 */

const nonEmpty = z.string().trim().min(1);

export const TheorySectionSchema = z.strictObject({
  heading: nonEmpty,
  /** markdown */
  body: nonEmpty,
  /** syntax box (optional) */
  code: z.string().optional(),
  /** optional mermaid diagram source */
  diagram: z.string().optional(),
});

export const TheorySchema = z.strictObject({
  intro: nonEmpty,
  sections: z.array(TheorySectionSchema).min(1),
  keyPoints: z.array(nonEmpty).min(1),
  commonMistakes: z.array(nonEmpty),
});

/** Unit IV (Tkinter) window mock, drawn in HTML because browsers can't open a Tk window. */
export const PreviewWidgetSchema = z.strictObject({
  type: z.enum(["label", "button", "entry", "frame"]),
  text: z.string().default(""),
  row: z.number().int().min(0),
  col: z.number().int().min(0),
  /** optional column span for wide widgets */
  colspan: z.number().int().min(1).optional(),
});

export const PreviewSchema = z.strictObject({
  title: nonEmpty,
  width: z.number().int().min(120).max(900),
  height: z.number().int().min(80).max(700),
  widgets: z.array(PreviewWidgetSchema),
});

export const ExampleSchema = z.strictObject({
  title: nonEmpty,
  code: nonEmpty,
  expectedOutput: z.string(),
  explain: nonEmpty,
  runnable: z.boolean(),
  /** Colab notebook: a repo path ("python-programs/unit-5/x.ipynb", resolved with GITHUB_REPO) or a full URL */
  colab: z.string().regex(/^(https:\/\/|python-programs\/)/, "colab must be https://... or python-programs/...").optional(),
  /** static picture of the real output (plots that can't render in the browser), served from public/plots */
  image: z.string().regex(/^\/plots\/unit-\d\/[a-z0-9-]+\.png$/).optional(),
  /** values pre-filled in the Input drawer for examples that call input() */
  stdin: z.array(z.string()).optional(),
  /** Unit IV only: HTML mock of the Tkinter window */
  preview: PreviewSchema.optional(),
});

export const PracticeSchema = z
  .strictObject({
    type: z.enum(["mcq", "output", "fill"]),
    q: nonEmpty,
    code: z.string().optional(),
    options: z.array(nonEmpty).optional(),
    answer: z.string(),
    explain: nonEmpty,
  })
  .superRefine((p, ctx) => {
    if (p.type === "mcq") {
      if (!p.options || p.options.length < 2 || p.options.length > 4)
        ctx.addIssue({ code: "custom", path: ["options"], message: "mcq needs 2-4 options" });
      else if (!p.options.includes(p.answer))
        ctx.addIssue({ code: "custom", path: ["answer"], message: "mcq answer must equal one of the options" });
    }
    if (p.type !== "mcq" && !p.code) ctx.addIssue({ code: "custom", path: ["code"], message: `${p.type} questions need code` });
    if (p.type === "fill" && !p.code?.includes("____"))
      ctx.addIssue({ code: "custom", path: ["code"], message: "fill code must contain ____" });
  });

export const InterviewSchema = z.strictObject({
  level: z.enum(["basic", "intermediate", "advanced"]),
  q: nonEmpty,
  /** markdown */
  a: nonEmpty,
});

export const CodingTestSchema = z.strictObject({
  /** python literal args, e.g. "[1, 2, 3], 2" */
  input: z.string(),
  /** python literal, e.g. "[2, 4, 6]" */
  output: z.string(),
  hidden: z.boolean(),
});

export const CodingSchema = z.strictObject({
  id: z.string().regex(/^[a-z0-9-]+$/, "use lowercase-kebab-case ids"),
  title: nonEmpty,
  difficulty: z.enum(["easy", "medium", "hard"]),
  /** markdown */
  statement: nonEmpty,
  functionName: z.string().regex(/^[A-Za-z_]\w*$/, "must be a Python identifier"),
  starter: nonEmpty,
  tests: z.array(CodingTestSchema).min(1),
  hints: z.array(nonEmpty),
  solution: nonEmpty,
});

export const TopicContentSchema = z.strictObject({
  id: nonEmpty,
  unit: z.number().int().min(1).max(5),
  title: nonEmpty,
  hours: z.number().positive(),
  subPoints: z.array(nonEmpty),
  theory: TheorySchema,
  examples: z.array(ExampleSchema).min(1),
  practice: z.array(PracticeSchema),
  interview: z.array(InterviewSchema),
  coding: z.array(CodingSchema),
  vedaHints: z.array(nonEmpty),
});

export type TheorySection = z.infer<typeof TheorySectionSchema>;
export type Preview = z.infer<typeof PreviewSchema>;
export type PreviewWidget = z.infer<typeof PreviewWidgetSchema>;
export type Example = z.infer<typeof ExampleSchema>;
export type PracticeQuestion = z.infer<typeof PracticeSchema>;
export type InterviewQA = z.infer<typeof InterviewSchema>;
export type CodingTest = z.infer<typeof CodingTestSchema>;
export type CodingProblem = z.infer<typeof CodingSchema>;
export type TopicContent = z.infer<typeof TopicContentSchema>;
