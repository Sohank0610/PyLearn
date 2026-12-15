import { ALL_TOPICS, UNITS } from "./syllabus";

/**
 * Demo class data for the teacher view: 24 fictional students, generated with a seeded RNG so every
 * visit shows the same class. In a real deployment this would come from a database.
 */
export type DemoStudent = {
  id: string;
  name: string;
  /** completion % per topic, in ALL_TOPICS order */
  topics: number[];
  unitPercent: number[];
  overall: number;
  xp: number;
  streak: number;
  /** average practice score out of 10 */
  practiceAvg: number;
  /** last 5 mock interview scores, oldest first (may be empty) */
  interviews: number[];
  lastInterview: number | null;
  /** days since the student was last active */
  lastActiveDays: number;
};

const FIRST = [
  "Aarav", "Diya", "Kabir", "Meera", "Rohan", "Ananya", "Vihaan", "Ishita", "Arjun", "Saanvi", "Aditya", "Priya",
  "Reyansh", "Kavya", "Nikhil", "Pooja", "Siddharth", "Sneha", "Yash", "Tanvi", "Harsh", "Riya", "Omkar", "Neha",
];
const LAST = ["Sharma", "Patil", "Iyer", "Kulkarni", "Reddy", "Nair", "Gupta", "Deshmukh", "Joshi", "Menon", "Verma", "Kale"];

function rng(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const round1 = (n: number) => Math.round(n * 10) / 10;

export function unitAverages(topics: number[]): number[] {
  return UNITS.map((u) => {
    const idx = ALL_TOPICS.map((t, i) => (t.unit === u.number ? i : -1)).filter((i) => i >= 0);
    return Math.round(idx.reduce((s, i) => s + topics[i], 0) / idx.length);
  });
}

let cache: DemoStudent[] | null = null;

export function demoClass(): DemoStudent[] {
  if (cache) return cache;
  const r = rng(20261215);
  cache = FIRST.map((first, s) => {
    const diligence = 0.25 + r() * 0.75; // how far this student has got
    const reach = Math.floor(diligence * ALL_TOPICS.length + r() * 4);
    const topics = ALL_TOPICS.map((t, i) => {
      if (i > reach) return 0;
      const hard = t.unit >= 4 ? 0.75 : t.unit === 2 ? 0.85 : 1; // later units are harder
      return Math.min(100, Math.round((45 + r() * 60) * hard * (i === reach ? 0.5 : 1)));
    });
    const unitPercent = unitAverages(topics);
    const overall = Math.round(topics.reduce((a, b) => a + b, 0) / topics.length);
    const nInterviews = Math.floor(r() * 6 * diligence);
    let level = 3.5 + r() * 3;
    const interviews = Array.from({ length: nInterviews }, () => {
      level = Math.min(9.6, level + r() * 1.2 - 0.3);
      return round1(level);
    });
    return {
      id: `s${s + 1}`,
      name: `${first} ${LAST[Math.floor(r() * LAST.length)]}`,
      topics,
      unitPercent,
      overall,
      xp: Math.round(overall * 18 + r() * 300),
      streak: Math.floor(r() * 14 * diligence),
      practiceAvg: round1(4 + r() * 5.5 * diligence + 0.5),
      interviews,
      lastInterview: interviews.at(-1) ?? null,
      lastActiveDays: Math.floor(r() * r() * 21),
    };
  });
  return cache;
}

/** Class average completion per topic (ALL_TOPICS order). */
export function topicAverages(students: { topics: number[] }[]): number[] {
  return ALL_TOPICS.map((_, i) => Math.round(students.reduce((s, st) => s + st.topics[i], 0) / students.length));
}
