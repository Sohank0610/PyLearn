import type { ReactNode } from "react";
import { getCurrentUser } from "@/lib/auth";
import { AppShell } from "@/components/layout/AppShell";
import { UserProvider } from "@/components/auth/UserProvider";

/**
 * Logged-in area. The session promise is created once here (not awaited, so the shell stays static)
 * and unwrapped with use() by components inside <Suspense>. proxy.ts already redirects logged-out
 * visitors; each page also calls requireUser()/requireRole() before showing private data.
 */
export default function AppLayout({ children }: { children: ReactNode }) {
  const userPromise = getCurrentUser();
  return (
    <UserProvider userPromise={userPromise}>
      <AppShell>{children}</AppShell>
    </UserProvider>
  );
}
