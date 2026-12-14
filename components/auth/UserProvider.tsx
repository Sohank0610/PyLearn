"use client";

import { createContext, use, type ReactNode } from "react";

/** Public shape of the signed-in user on the client (no secrets). */
export type ClientUser = {
  id: string;
  name: string;
  email: string;
  role: "student" | "teacher" | "admin";
  level: "beginner" | "advanced";
  avatar: string;
};

const UserContext = createContext<Promise<ClientUser | null> | null>(null);

/** The layout creates the session promise once; client components unwrap it with use(). */
export function UserProvider({ userPromise, children }: { userPromise: Promise<ClientUser | null>; children: ReactNode }) {
  return <UserContext value={userPromise}>{children}</UserContext>;
}

/** Suspends until the session resolves. Call inside a <Suspense> boundary. */
export function useUser(): ClientUser | null {
  const p = use(UserContext);
  if (!p) throw new Error("useUser must be used inside <UserProvider>");
  return use(p);
}
