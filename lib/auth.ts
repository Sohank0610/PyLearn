import "server-only";
import { randomBytes } from "node:crypto";
import NextAuth, { CredentialsSignin, type DefaultSession } from "next-auth";
import Credentials from "next-auth/providers/credentials";
import { redirect } from "next/navigation";
import { verifyDemoUser, type Level, type Role, type SessionUser } from "./demoUsers";
import { clientIp, takeLoginAttempt } from "./loginRateLimit";
import { safeNext } from "./safeNext";

declare module "next-auth" {
  interface Session {
    user: SessionUser & DefaultSession["user"];
  }
  interface User {
    role?: Role;
    level?: Level;
    avatar?: string;
  }
}

/** Shown on the login form when the server limit (10/min per IP) is hit. */
class RateLimited extends CredentialsSignin {
  code = "rate_limited";
}

function resolveSecret(): string {
  if (process.env.AUTH_SECRET) return process.env.AUTH_SECRET;
  if (process.env.NODE_ENV === "production") {
    throw new Error("AUTH_SECRET is not set. Generate one with `npx auth secret` and add it to the environment.");
  }
  const g = globalThis as typeof globalThis & { __pylearnDevSecret?: string };
  if (!g.__pylearnDevSecret) {
    g.__pylearnDevSecret = randomBytes(32).toString("base64");
    console.warn("[auth] AUTH_SECRET is missing; using a random dev secret. Sessions reset when the server restarts.");
  }
  return g.__pylearnDevSecret;
}

const SEVEN_DAYS = 7 * 24 * 60 * 60;

export const { handlers, auth, signIn, signOut } = NextAuth({
  secret: resolveSecret(),
  trustHost: true,
  session: { strategy: "jwt", maxAge: SEVEN_DAYS },
  pages: { signIn: "/login" },
  logger: {
    // A wrong demo password is expected, not a server error: log one line instead of a stack trace.
    error(error) {
      const type = (error as { type?: string }).type;
      if (type === "CredentialsSignin") {
        console.info(`[auth] sign-in rejected (${(error as { code?: string }).code ?? "credentials"})`);
        return;
      }
      console.error(error);
    },
  },
  providers: [
    Credentials({
      credentials: { email: { label: "Email", type: "email" }, password: { label: "Password", type: "password" } },
      async authorize(credentials, request) {
        const { allowed } = takeLoginAttempt(clientIp(request.headers));
        if (!allowed) throw new RateLimited();
        const email = typeof credentials?.email === "string" ? credentials.email : "";
        const password = typeof credentials?.password === "string" ? credentials.password : "";
        return verifyDemoUser(email, password); // null -> CredentialsSignin
      },
    }),
  ],
  callbacks: {
    jwt({ token, user }) {
      if (user) {
        token.uid = user.id;
        token.role = user.role;
        token.level = user.level;
        token.avatar = user.avatar;
      }
      return token;
    },
    session({ session, token }) {
      session.user.id = String(token.uid ?? token.sub ?? "");
      session.user.role = token.role as Role;
      session.user.level = token.level as Level;
      session.user.avatar = String(token.avatar ?? "");
      return session;
    },
  },
});

/** The signed-in demo user, or null. Reads cookies, so call it inside a <Suspense> boundary. */
export async function getCurrentUser(): Promise<SessionUser | null> {
  const session = await auth();
  const u = session?.user;
  if (!u?.email || !u.role) return null;
  return { id: u.id, name: u.name ?? "", email: u.email, role: u.role, level: u.level, avatar: u.avatar };
}

/** Redirects to /login?next=<path> when nobody is signed in. */
export async function requireUser(nextPath = "/dashboard"): Promise<SessionUser> {
  const user = await getCurrentUser();
  if (!user) redirect(`/login?next=${encodeURIComponent(safeNext(nextPath))}`);
  return user;
}

/** Teacher-only pages: admins pass too. Others go to the dashboard with a notice. */
export async function requireRole(role: "teacher" | "admin", nextPath = "/dashboard"): Promise<SessionUser> {
  const user = await requireUser(nextPath);
  const allowed = role === "teacher" ? user.role === "teacher" || user.role === "admin" : user.role === "admin";
  if (!allowed) redirect(`/dashboard?notice=${role === "admin" ? "admins-only" : "teachers-only"}`);
  return user;
}
