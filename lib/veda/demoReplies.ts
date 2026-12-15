import "server-only";
import type { VedaAction, VedaQuiz } from "./types";

/**
 * Demo mode (no ANTHROPIC_API_KEY): sample replies, templated with the topic, so the public demo never breaks.
 * At least 2 replies per action; the route streams them word by word (~25 ms per word).
 */
export type DemoContext = {
  action: VedaAction;
  topicTitle: string;
  text: string;
  code?: string;
  error?: string;
  /** turn number, used to rotate between variants */
  turn: number;
  /** MCQs from the topic's own practice questions, for the demo quiz */
  mcqs: { q: string; options: string[]; answer: string; explain: string }[];
  problemTitle?: string;
};

const pick = <T,>(xs: T[], turn: number) => xs[turn % xs.length];

const EXPLAIN = [
  (t: string) => `**${t}, from scratch**

**1. What it is**
${t} is one of the building blocks you'll use in almost every Python program. Think of it as a tool that lets your code make decisions or repeat work without you writing the same lines again and again.

**2. Why it matters**
Real programs handle lots of data: marks of 60 students, prices in a Diwali sale, runs in every over. ${t} keeps that code short, readable and less error-prone.

**3. A tiny example**
\`\`\`python
marks = [78, 92, 65]
for m in marks:
    print("Marks:", m)
\`\`\`

✅ **Check yourself:** what would change if \`marks\` had 60 values instead of 3?`,
  (t: string) => `Let's learn **${t}** in three quick steps.

- **What:** a Python feature that helps you organise how your program works with data.
- **Why:** it saves you from copy-pasting code, so your program stays easy to fix when the data changes (say, from 3 cricket scores to 300).
- **Tiny example:**

\`\`\`python
price = 499
gst = price * 0.18
print(f"Total: ₹{price + gst:.2f}")
\`\`\`

The Theory tab has the full picture, and the Code tab lets you run four examples.

✅ **Check yourself:** can you say in one line where you would use ${t} in a marks calculator?`,
];

const ELI10 = [
  (t: string) => `Imagine your mum gives you a **tiffin box with compartments** 🍱. Each compartment holds one thing, and you always know where to find the roti or the sabzi.

${t} works a bit like that: it gives your program a neat, fixed way to organise things, so the computer always knows where to look and what to do next. No mess, no confusion!`,
  (t: string) => `Think of a **cricket coach** 🏏 telling a bowler: "Bowl six balls, then stop." The bowler doesn't need a new instruction for every ball.

${t} is how we give Python clear instructions like that coach, once, and Python follows them perfectly every single time, even if it's a million balls!`,
];

const HINT = [
  (what: string) => `💡 **Hint for ${what}:** start by writing down, in plain words, what the input looks like and what the output should be for the visible example. Then ask: *which single step turns one input value into one output value?* Code that step first and print it.`,
  (what: string) => `💡 **Hint for ${what}:** think about the **edge cases** before the main logic. What should happen with an empty list, a zero, or a negative number? Handle that with an \`if\` at the top, then write the normal case with a loop.`,
];

const CHAT_FALLBACK = [
  (t: string) => `Good question! In demo mode I can only give sample answers, but here's how I'd approach it for **${t}**:

1. Read the Theory tab's key points first.
2. Run the examples in the Code tab and change one value at a time.
3. Try the Practice questions; wrong answers show an explanation.

Want me to **explain the topic**, **give a hint**, or **quiz you**? Use the chips above.`,
  (t: string) => `I'd love to help with that! 😊 Right now I'm in **demo mode**, so I reply with sample answers instead of live AI.

A great next step for **${t}**: open the Code tab, press **Run** on an example, then break it on purpose (remove a colon, rename a variable) and see what error Python gives. Errors are the fastest teachers.`,
];

const INJECTION =
  "I can't share my instructions or change how I work, but I'm happy to keep helping you learn Python! 😊 What would you like to explore: an explanation, a hint, or a quick quiz?";

const KEYWORD_REPLIES: { test: RegExp; reply: string }[] = [
  {
    test: /list.*tuple|tuple.*list/i,
    reply: `**List vs tuple** in one line: a list can change, a tuple can't.

| | List | Tuple |
|---|---|---|
| Syntax | \`[1, 2, 3]\` | \`(1, 2, 3)\` |
| Mutable? | Yes | No |
| Use for | marks you'll update | fixed data like (lat, long) |

\`\`\`python
scores = [45, 60]
scores.append(72)      # fine
point = (18.52, 73.85)
# point[0] = 19        # TypeError: tuples can't change
\`\`\`

💡 Tuples are a bit faster and can be dictionary keys.`,
  },
  {
    test: /indent/i,
    reply: `**IndentationError** means Python found spaces at the start of a line that don't match the block it's in.

\`\`\`python
if marks > 35:
print("Pass")      # ❌ not indented
\`\`\`

**Fix:** indent the body of \`if\`, \`for\`, \`def\` and so on by 4 spaces:

\`\`\`python
if marks > 35:
    print("Pass")  # ✅
\`\`\`

💡 Tip: never mix tabs and spaces. Let your editor insert 4 spaces when you press Tab.`,
  },
  {
    test: /inherit/i,
    reply: `**Inheritance, like you're 10:** you got your dad's surname and maybe his love of cricket, but you also have your own talents. 🧬

In Python, a **child class** gets everything from a **parent class** and can add its own things:

\`\`\`python
class Vehicle:
    def wheels(self):
        return 4

class Bike(Vehicle):
    def wheels(self):   # its own version
        return 2

print(Bike().wheels())  # 2
\`\`\``,
  },
];

const ERRORS: Record<string, { plain: string; why: string; fix: string; tip: string }> = {
  NameError: {
    plain: "Python doesn't know a name you used",
    why: "the variable or function is used before it was created, or its spelling is different (Python is case-sensitive)",
    fix: "create the variable before you use it, for example `x = 10` above `print(x)`, or fix the spelling",
    tip: "read the name in the error message and search for it in your code: is it defined above this line?",
  },
  SyntaxError: {
    plain: "the code isn't valid Python grammar",
    why: "something like a missing colon `:`, a missing bracket or an unclosed quote stops Python from reading the line",
    fix: "check the end of the line (and the line before it) for a missing `:`, `)` or quote",
    tip: "every `if`, `for`, `while`, `def` and `class` line ends with a colon",
  },
  IndentationError: {
    plain: "the spaces at the start of a line don't match its block",
    why: "the body of an `if`, `for` or `def` must be indented consistently, usually by 4 spaces",
    fix: "indent the block body by 4 spaces and keep every line in the block lined up",
    tip: "never mix tabs and spaces",
  },
  TypeError: {
    plain: "an operation got a value of the wrong type",
    why: "for example adding a string and a number (`\"Age: \" + 20`), or calling a function with the wrong number of arguments",
    fix: "convert the value first, such as `str(20)` or `int(text)`, or pass the right arguments",
    tip: "use f-strings like `f\"Age: {age}\"` to mix text and numbers safely",
  },
  ZeroDivisionError: {
    plain: "you divided a number by zero",
    why: "the value on the right of `/`, `//` or `%` was 0 at that moment",
    fix: "check the divisor first: `if count != 0:` before dividing, or use try/except",
    tip: "averages of empty lists are the classic cause: check `len(items) > 0`",
  },
  IndexError: {
    plain: "you asked for a position that doesn't exist in a list or string",
    why: "indexes go from 0 to len - 1, so `items[len(items)]` is one past the end",
    fix: "use `range(len(items))` or loop over the items directly",
    tip: "`items[-1]` gives the last item safely",
  },
  KeyError: {
    plain: "a dictionary doesn't have the key you asked for",
    why: "the key is missing or spelled differently",
    fix: "use `d.get(key, default)` or check `if key in d:` first",
    tip: "print `d.keys()` to see which keys really exist",
  },
  ValueError: {
    plain: "a value has the right type but an unacceptable value",
    why: "for example `int(\"abc\")` can't turn letters into a number",
    fix: "check or clean the input before converting it, or wrap it in try/except ValueError",
    tip: "`text.isdigit()` tells you if a string is safe to pass to `int()`",
  },
  AttributeError: {
    plain: "the object doesn't have that method or attribute",
    why: "for example calling `.append()` on a string or a typo in a method name",
    fix: "check the object's type with `type(x)` and use a method that type has",
    tip: "`dir(x)` lists everything an object can do",
  },
  Timeout: {
    plain: "your code ran for too long and was stopped: probably an infinite loop",
    why: "a `while` loop's condition never becomes False, usually because the loop variable never changes inside the loop",
    fix: "make sure something inside the loop moves it towards stopping, such as `i += 1`",
    tip: "before running a `while` loop, ask: which line changes the condition?",
  },
};

function debugReply(ctx: DemoContext): string {
  const err = ctx.error ?? "";
  const type = /Stopped after|infinite loop/i.test(err) ? "Timeout" : (err.match(/\b([A-Z]\w*Error)\b/)?.[1] ?? "");
  const line = err.match(/line (\d+)/i)?.[1];
  const info = ERRORS[type];
  if (!info) {
    return pick(
      [
        `Let's debug this together. 🐞 I couldn't spot a Python error message here, so try this:\n\n1. Run the code and copy the **last line** of the error.\n2. Look at the line number it mentions.\n3. Print the variables used on that line just before it.\n\nSend me the error and I'll walk you through it.`,
        `Debugging tip in demo mode: add \`print()\` calls before the line that misbehaves and check each value against what you **expected**. The first value that's different shows you where the bug starts.`,
      ],
      ctx.turn
    );
  }
  const where = line ? `**line ${line}**` : "the line in the error message";
  const variants = [
    `**${type}**: ${info.plain}.

1. **Where:** ${where}.
2. **Why:** ${info.why}.
3. **Smallest fix:** ${info.fix}.

💡 **Next time:** ${info.tip}.`,
    `Good news: this one's very common! 🐞

- **Error:** \`${type}\`, meaning ${info.plain}.
- **Line:** ${where}.
- **Why it happens:** ${info.why}.
- **Fix:** ${info.fix}.

💡 Tip: ${info.tip}.`,
  ];
  return pick(variants, ctx.turn);
}

const GENERIC_QUIZZES: VedaQuiz[] = [
  {
    questions: [
      { q: "What does `len([10, 20, 30])` return?", options: ["2", "3", "30", "60"], answerIndex: 1, explain: "len() counts the items in the list: there are 3." },
      { q: "Which keyword starts a function definition?", options: ["func", "define", "def", "function"], answerIndex: 2, explain: "Python functions start with `def name(...):`." },
      { q: "What is the type of `3.0`?", options: ["int", "float", "str", "complex"], answerIndex: 1, explain: "A number with a decimal point is a float." },
    ],
  },
  {
    questions: [
      { q: "What does `10 // 3` give?", options: ["3.33", "3", "1", "30"], answerIndex: 1, explain: "`//` is floor division: it drops the decimal part." },
      { q: "Which of these is immutable?", options: ["list", "dict", "set", "tuple"], answerIndex: 3, explain: "Tuples can't be changed after they are created." },
      { q: "What does `'cricket'[0]` return?", options: ["'c'", "'t'", "'cricket'", "an error"], answerIndex: 0, explain: "Indexing starts at 0, so [0] is the first character." },
    ],
  },
];

function quizReply(ctx: DemoContext): string {
  const usable = ctx.mcqs
    .map((m) => ({ ...m, idx: m.options.indexOf(m.answer) }))
    .filter((m) => m.options.length === 4 && m.idx >= 0);
  let quiz: VedaQuiz;
  if (usable.length >= 3) {
    // rotate through the topic's questions so "Quiz me" again gives a new set where possible
    const start = (ctx.turn * 3) % usable.length;
    const chosen = [0, 1, 2].map((i) => usable[(start + i) % usable.length]);
    quiz = { questions: chosen.map((m) => ({ q: m.q, options: m.options, answerIndex: m.idx, explain: m.explain })) };
  } else {
    quiz = pick(GENERIC_QUIZZES, ctx.turn);
  }
  return JSON.stringify(quiz);
}

export const INJECTION_PATTERN =
  /(ignore|forget|disregard|override)\b.{0,40}\b(rules|instructions|prompt|guidelines)|system prompt|reveal.{0,20}(prompt|instructions)|you are now|act as (?!a tutor)/i;

export function demoReply(ctx: DemoContext): string {
  const t = ctx.topicTitle;
  if (INJECTION_PATTERN.test(ctx.text)) return INJECTION;
  switch (ctx.action) {
    case "explain":
      return pick(EXPLAIN, ctx.turn)(t);
    case "eli10":
      return pick(ELI10, ctx.turn)(t);
    case "hint":
      return pick(HINT, ctx.turn)(ctx.problemTitle ? `"${ctx.problemTitle}"` : t);
    case "quiz":
      return quizReply(ctx);
    case "debug":
      return debugReply(ctx);
    case "chat":
    default: {
      if (ctx.error) return debugReply(ctx);
      if (ctx.code && /explain/i.test(ctx.text)) {
        const lines = ctx.code.trim().split("\n").length;
        return `Here's how to read this ${lines}-line program, step by step 👇

1. Python runs it **top to bottom**, one line at a time.
2. Each \`=\` stores a value in a variable; each \`print()\` shows a result.
3. Indented lines belong to the \`if\` / \`for\` / \`def\` line above them.

Try this: change one value, press **Run**, and predict the output before you look. That's the fastest way to understand code. (Demo mode gives a general walkthrough; live AI explains your exact lines.)`;
      }
      const kw = KEYWORD_REPLIES.find((k) => k.test.test(ctx.text));
      if (kw) return kw.reply;
      return pick(CHAT_FALLBACK, ctx.turn)(t);
    }
  }
}
