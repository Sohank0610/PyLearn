import "server-only";
import type { PoolQuestion } from "./interviewPool";
import type { Criteria, TestSummary } from "./interviewTypes";

/**
 * Demo mode (no ANTHROPIC_API_KEY): a fixed 5-question script, whatever the settings.
 * 2 Unit I theory, 1 Unit II theory, 1 Unit III theory, 1 easy coding problem (reverse_string).
 * Each question has one scripted follow-up; the score is chosen by answer length
 * (< 30 chars -> 4/10, < 120 chars -> 6.5/10, otherwise 8/10) and coding by the real test pass ratio.
 */
export type DemoQuestion = PoolQuestion & { followUp: string };

export const DEMO_QUESTIONS: DemoQuestion[] = [
  {
    qid: "demo#1",
    kind: "theory",
    unit: 1,
    slug: "variables-datatypes-operators",
    topicTitle: "Variables, Data Types & Operators",
    level: "basic",
    text: "What is the difference between `is` and `==` in Python?",
    followUp: "Can you give an example where `==` is True but `is` is False?",
    idealAnswer: `\`==\` compares **values**; \`is\` compares **identity** (whether both names point to the same object in memory).

\`\`\`python
a = [1, 2]
b = [1, 2]
print(a == b)  # True: same values
print(a is b)  # False: two different list objects
\`\`\`
Use \`is\` only for singletons like \`None\` (\`if x is None\`).`,
  },
  {
    qid: "demo#2",
    kind: "theory",
    unit: 1,
    slug: "lists",
    topicTitle: "Lists",
    level: "basic",
    text: "What is the difference between a list and a tuple, and when would you choose a tuple?",
    followUp: "Why can a tuple be a dictionary key but a list cannot?",
    idealAnswer: `A **list** is mutable (you can append, remove, change items); a **tuple** is immutable. Choose a tuple for fixed data that shouldn't change, such as coordinates \`(18.52, 73.85)\` or a function returning several values. Tuples are slightly faster and, because they are immutable and hashable, can be **dictionary keys or set items**; lists can't, since their hash would change when they change.`,
  },
  {
    qid: "demo#3",
    kind: "theory",
    unit: 2,
    slug: "single-inheritance",
    topicTitle: "Single Inheritance",
    level: "intermediate",
    text: "What does `super().__init__()` do inside a child class's `__init__`?",
    followUp: "What happens if the child defines `__init__` but never calls `super().__init__()`?",
    idealAnswer: `\`super().__init__(...)\` calls the **parent class's constructor**, so the attributes the parent sets up (for example \`self.brand\` in \`Vehicle\`) also exist on the child object. If the child defines its own \`__init__\` and skips it, the parent's \`__init__\` never runs, and using those attributes later raises an \`AttributeError\`.

\`\`\`python
class Car(Vehicle):
    def __init__(self, brand, seats):
        super().__init__(brand)
        self.seats = seats
\`\`\``,
  },
  {
    qid: "demo#4",
    kind: "theory",
    unit: 3,
    slug: "exception-handling",
    topicTitle: "Exception Handling",
    level: "intermediate",
    text: "Explain `try`, `except`, `else` and `finally`. When does each block run?",
    followUp: "Does `finally` still run if the `try` block contains a `return` statement?",
    idealAnswer: `- \`try\`: the code that might fail.
- \`except\`: runs **only if** a matching exception is raised in \`try\`.
- \`else\`: runs **only if no exception** happened.
- \`finally\`: runs **always**, even after \`return\`, \`break\` or an unhandled error; used for clean-up such as closing files.

Yes: \`finally\` runs before the function actually returns.`,
  },
  {
    qid: "demo#5",
    kind: "coding",
    unit: 1,
    slug: "strings",
    topicTitle: "Strings",
    level: "basic",
    text: "**Reverse a string**\n\nWrite `reverse_string(s)` that returns the string `s` reversed.\n\nExample: `reverse_string(\"hello\")` returns `\"olleh\"`.",
    followUp: "What is the time complexity of your solution, and what does it return for an empty string?",
    idealAnswer: "```python\ndef reverse_string(s):\n    \"\"\"Return s reversed.\"\"\"\n    return s[::-1]  # slicing with step -1 walks backwards\n```\nO(n) time and space; an empty string returns `''`.",
    coding: {
      id: "demo-reverse-string",
      title: "Reverse a string",
      statement: "Write `reverse_string(s)` that returns the string `s` reversed.\n\nExample: `reverse_string(\"hello\")` returns `\"olleh\"`.",
      functionName: "reverse_string",
      starter: 'def reverse_string(s):\n    """Return the string s reversed."""\n    # your code here\n    return s\n',
      visibleTests: [
        { input: "'hello'", output: "'olleh'" },
        { input: "''", output: "''" },
      ],
      hiddenTests: [
        { input: "'a'", output: "'a'" },
        { input: "'Python 3'", output: "'3 nohtyP'" },
        { input: "'racecar'", output: "'racecar'" },
      ],
    },
  },
];

export type DemoScore = { criteria: Criteria; strengths: string[]; gaps: string[] };

const TIERS: { max: number; criteria: Criteria; strengths: string[]; gaps: string[] }[] = [
  {
    max: 30,
    criteria: { correctness: 4, clarity: 4, codeQuality: null, edgeCases: 4 },
    strengths: ["You attempted the question"],
    gaps: ["The answer is too short to show understanding", "Add a small example to support your point"],
  },
  {
    max: 120,
    criteria: { correctness: 7, clarity: 6, codeQuality: null, edgeCases: 6 },
    strengths: ["Covers the main idea", "Stays on topic"],
    gaps: ["Explain the 'why', not just the 'what'", "Mention an edge case or a code example"],
  },
  {
    max: Infinity,
    criteria: { correctness: 8, clarity: 8, codeQuality: null, edgeCases: 8 },
    strengths: ["Clear, complete explanation", "Good use of detail"],
    gaps: ["Keep answers crisp: lead with a one-line definition"],
  },
];

/** Theory score from the total length of the student's answers to this question. */
export function demoTheoryScore(totalChars: number): DemoScore {
  const t = TIERS.find((x) => totalChars < x.max) ?? TIERS[TIERS.length - 1];
  return { criteria: { ...t.criteria }, strengths: [...t.strengths], gaps: [...t.gaps] };
}

/** Coding score from the real pass ratio of all tests (visible + hidden). */
export function demoCodingScore(tests: TestSummary | undefined, explanationChars: number): DemoScore {
  const ratio = tests && tests.total ? tests.passed / tests.total : 0;
  const all = ratio === 1;
  return {
    criteria: {
      correctness: Math.round(ratio * 100) / 10,
      codeQuality: all ? 8 : ratio >= 0.6 ? 6 : 4,
      edgeCases: all ? 8 : Math.round(ratio * 80) / 10,
      clarity: explanationChars >= 30 ? 8 : 6,
    },
    strengths: all ? ["All tests pass, including the hidden ones", "Concise solution"] : ratio > 0 ? ["Some tests pass"] : ["You submitted an attempt"],
    gaps: all
      ? ["Mention the time complexity up front"]
      : [`${tests?.passed ?? 0}/${tests?.total ?? 0} tests passed: check the failing cases`, "Test edge cases such as the empty string"],
  };
}
