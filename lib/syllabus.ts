/**
 * PyLearn syllabus: 5 units, 27 topics, 45 lecture hours.
 * Single source for routes (/learn/[unit]/[topic]), the syllabus page, the landing preview and the sitemap.
 */

export type Runnable = "full" | "partial" | "none";
export type UnitNumber = 1 | 2 | 3 | 4 | 5;

export interface Topic {
  unit: UnitNumber;
  slug: string;
  /** 1-27, global order across the syllabus */
  order: number;
  title: string;
  subPoints: string[];
  hours: number;
  runnable: Runnable;
}

export interface Unit {
  number: UnitNumber;
  roman: "I" | "II" | "III" | "IV" | "V";
  title: string;
  hours: number;
  /** Tailwind colour token for badges and card top borders */
  color: "unit-1" | "unit-2" | "unit-3" | "unit-4" | "unit-5";
  topics: Topic[];
}

type TopicSeed = [slug: string, title: string, subPoints: string[], hours: number, runnable?: Runnable];

const SEEDS: Record<UnitNumber, { roman: Unit["roman"]; title: string; topics: TopicSeed[] }> = {
  1: {
    roman: "I",
    title: "Introduction to Python",
    topics: [
      ["features-setup-syntax", "Features of Python, setting up path, basic syntax", ["Features of Python", "Setting up PATH", "Basic syntax", "print() and comments"], 1],
      ["variables-datatypes-operators", "Variables, data types, operators", ["Variables", "Data types", "Type casting", "Operators"], 1],
      ["conditional-statements", "Conditional statements", ["if", "if-else", "nested if-else", "elif"], 1],
      ["looping", "Looping", ["for loop", "while loop", "nested loops", "range()"], 1],
      ["control-statements", "Control statements", ["break", "continue", "pass", "loop else"], 1],
      ["strings", "String manipulation", ["Accessing strings", "Basic operations", "String methods", "f-strings"], 1],
      ["lists", "Lists", ["Accessing lists", "Operations", "Functions and methods", "List comprehension"], 1],
      ["tuples", "Tuples", ["Accessing tuples", "Operations", "Functions and methods", "Packing and unpacking"], 1],
      ["dictionaries", "Dictionaries", ["Accessing values", "Working with dictionaries", "Dictionary methods"], 1],
      ["functions", "Functions", ["Defining functions", "Calling functions", "Types of functions", "*args and **kwargs"], 1],
    ],
  },
  2: {
    roman: "II",
    title: "Classes, Objects & Inheritance",
    topics: [
      ["classes-user-defined-types", "Classes as user-defined data types", ["class syntax", "Attributes and methods", "__init__", "Class vs instance attributes"], 2.5],
      ["objects-instances", "Objects as instances of classes", ["Creating objects", "self", "__str__ and __repr__", "isinstance()"], 2.5],
      ["single-inheritance", "Single inheritance", ["Parent and child classes", "super()", "Method overriding"], 2.5],
      ["multilevel-inheritance", "Multilevel inheritance", ["A to B to C chains", "Method resolution order", "super() through levels"], 2],
      ["interfaces-polymorphism", "Interfaces and polymorphism", ["Abstract base classes", "Duck typing", "Operator overloading"], 2.5],
    ],
  },
  3: {
    roman: "III",
    title: "Modules, Packages & Exceptions",
    topics: [
      ["builtin-modules-importing", "Built-in modules and importing", ["import and from-import", "math, datetime, os, sys", "dir() and help()"], 1.5],
      ["random-module", "The random module", ["randint and random", "choice, choices, sample", "shuffle", "seed()"], 1],
      ["user-defined-modules", "User-defined functions and module structure", ["Writing a module", "Importing your module", "__name__ == \"__main__\""], 1.5],
      ["packages", "Packages (predefined and user-defined)", ["Predefined packages", "__init__.py", "User-defined packages", "pip and venv"], 1.5],
      ["exception-handling", "Exception handling", ["try-except-else", "finally", "except with no exception named", "raise and custom exceptions"], 1.5],
    ],
  },
  4: {
    roman: "IV",
    title: "GUI Programming",
    topics: [
      ["tkinter-intro", "GUI introduction and Tkinter programming", ["Event-driven programming", "Tk() and mainloop()", "pack, grid, place"], 4, "none"],
      ["tkinter-widgets", "Tkinter widgets", ["Frame", "Button", "Label", "Entry"], 4, "none"],
    ],
  },
  5: {
    roman: "V",
    title: "Python Libraries",
    topics: [
      ["statistical-analysis", "Statistical analysis", ["NumPy", "SciPy", "Pandas", "StatsModels"], 2, "full"],
      ["data-visualization", "Data visualization", ["Matplotlib", "Seaborn", "Plotly"], 1.5, "partial"],
      ["ml-modelling", "Data modelling and machine learning", ["Scikit-learn", "XGBoost", "ELI5"], 1.5, "partial"],
      ["deep-learning", "Deep learning", ["TensorFlow", "PyTorch", "Keras"], 1.5, "none"],
      ["nlp", "Natural language processing", ["NLTK", "spaCy", "Gensim"], 1.5, "partial"],
    ],
  },
};

let order = 0;
export const UNITS: Unit[] = ([1, 2, 3, 4, 5] as const).map((n) => {
  const seed = SEEDS[n];
  const topics: Topic[] = seed.topics.map(([slug, title, subPoints, hours, runnable = "full"]) => ({
    unit: n,
    slug,
    order: ++order,
    title,
    subPoints,
    hours,
    runnable,
  }));
  return {
    number: n,
    roman: seed.roman,
    title: seed.title,
    hours: topics.reduce((sum, t) => sum + t.hours, 0),
    color: `unit-${n}` as Unit["color"],
    topics,
  };
});

export const ALL_TOPICS: Topic[] = UNITS.flatMap((u) => u.topics);
export const TOTAL_HOURS = UNITS.reduce((sum, u) => sum + u.hours, 0);

export const RUNNABLE_LABEL: Record<Runnable, string> = {
  full: "Runs in browser",
  partial: "Partly in browser",
  none: "Code + preview",
};

export function getUnit(n: number): Unit | undefined {
  return UNITS.find((u) => u.number === n);
}

export function getTopic(unit: number | string, slug: string): Topic | undefined {
  return getUnit(Number(unit))?.topics.find((t) => t.slug === slug);
}

export function topicHref(t: Pick<Topic, "unit" | "slug">): string {
  return `/learn/${t.unit}/${t.slug}`;
}

export function nextTopic(t: Pick<Topic, "order">): Topic | undefined {
  return ALL_TOPICS[t.order];
}

export function prevTopic(t: Pick<Topic, "order">): Topic | undefined {
  return t.order > 1 ? ALL_TOPICS[t.order - 2] : undefined;
}

export function formatHours(h: number): string {
  return h === 1 ? "1 hr" : `${h} hrs`;
}

/** Case-insensitive match on title and sub-points (used by the syllabus search). */
export function matchesQuery(t: Topic, query: string): boolean {
  const q = query.trim().toLowerCase();
  if (!q) return true;
  return [t.title, ...t.subPoints].some((s) => s.toLowerCase().includes(q));
}

/** Matching runnable file in python-programs/, e.g. "unit-1/04_looping.py". */
export function programPath(t: Topic): string {
  return `unit-${t.unit}/${String(t.order).padStart(2, "0")}_${t.slug.replaceAll("-", "_")}.py`;
}
