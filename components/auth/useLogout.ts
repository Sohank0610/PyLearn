"use client";

import { useRouter } from "next/navigation";
import { signOut } from "next-auth/react";
import { toast } from "sonner";

/** Signs out, goes home and shows "Signed out". */
export function useLogout() {
  const router = useRouter();
  return async () => {
    await signOut({ redirect: false });
    toast.success("Signed out");
    router.push("/");
    router.refresh();
  };
}
