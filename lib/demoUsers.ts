import "server-only";
import { timingSafeEqual } from "node:crypto";

/**
 * Hard-coded demo accounts. Server-only: this module (with the passwords) must never reach a client bundle.
 * The login page shows the public list from lib/design.ts (DEMO_ACCOUNTS), which has no passwords.
 */
export const DEMO_USERS = [
  { id: "u-student", email: "student@pylearn.demo", password: "demo123", name: "Aarav Sharma", role: "student", avatar: "AS", level: "beginner" },
  { id: "u-teacher", email: "teacher@pylearn.demo", password: "demo123", name: "Prof. Meera Iyer", role: "teacher", avatar: "MI", level: "advanced" },
  { id: "u-admin", email: "admin@pylearn.demo", password: "demo123", name: "Admin", role: "admin", avatar: "AD", level: "advanced" },
] as const;

export type Role = (typeof DEMO_USERS)[number]["role"];
export type Level = (typeof DEMO_USERS)[number]["level"];

export interface SessionUser {
  id: string;
  name: string;
  email: string;
  role: Role;
  level: Level;
  avatar: string;
}

/** Constant-time string compare (lengths are padded so timing doesn't leak the length either). */
function safeEqual(a: string, b: string): boolean {
  const len = Math.max(a.length, b.length, 1);
  const ba = Buffer.alloc(len);
  const bb = Buffer.alloc(len);
  ba.write(a);
  bb.write(b);
  return timingSafeEqual(ba, bb) && a.length === b.length;
}

/** Returns the public user (no password) when email + password match a demo account. */
export function verifyDemoUser(email: string, password: string): SessionUser | null {
  const normalized = email.trim().toLowerCase();
  let match: SessionUser | null = null;
  // Check every account so the time taken doesn't reveal which email exists.
  for (const u of DEMO_USERS) {
    const ok = safeEqual(u.email, normalized) && safeEqual(u.password, password);
    if (ok) match = { id: u.id, name: u.name, email: u.email, role: u.role, level: u.level, avatar: u.avatar };
  }
  return match;
}
