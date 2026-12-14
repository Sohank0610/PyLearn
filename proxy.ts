/**
 * Route protection (Next.js 16 "proxy", formerly middleware). Optimistic checks only:
 * pages re-check the session with requireUser()/requireRole() before showing anything private.
 */
import { NextResponse } from "next/server";
import { auth } from "@/lib/auth";
import { safeNext } from "@/lib/safeNext";

const TEACHER_ROLES = new Set(["teacher", "admin"]);

export default auth((req) => {
  const { pathname, search } = req.nextUrl;
  const user = req.auth?.user;

  // Signed-in users skip the login page.
  if (pathname === "/login") {
    if (!user) return NextResponse.next();
    const next = safeNext(req.nextUrl.searchParams.get("next"));
    return NextResponse.redirect(new URL(next, req.nextUrl.origin));
  }

  if (!user) {
    const login = new URL("/login", req.nextUrl.origin);
    login.searchParams.set("next", `${pathname}${search}`);
    return NextResponse.redirect(login);
  }

  if (pathname.startsWith("/teacher") && !TEACHER_ROLES.has(String(user.role))) {
    return NextResponse.redirect(new URL("/dashboard?notice=teachers-only", req.nextUrl.origin));
  }

  return NextResponse.next();
});

export const config = {
  matcher: [
    "/login",
    "/dashboard/:path*",
    "/learn/:unit/:topic",
    "/veda/:path*",
    "/interview/:path*",
    "/playground/:path*",
    "/profile/:path*",
    "/teacher/:path*",
  ],
};
