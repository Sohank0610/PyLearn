import type { Metadata } from "next";
import { Suspense } from "react";
import { requireUser } from "@/lib/auth";
import { ProfileView } from "@/components/profile/ProfileView";
import { Skeleton } from "@/components/ui/skeleton";

export const metadata: Metadata = { title: "Profile", robots: { index: false } };

async function Profile() {
  const user = await requireUser("/profile");
  return <ProfileView user={user} />;
}

export default function ProfilePage() {
  return (
    <Suspense fallback={<Skeleton className="mx-auto h-[640px] max-w-3xl rounded-2xl" />}>
      <Profile />
    </Suspense>
  );
}
