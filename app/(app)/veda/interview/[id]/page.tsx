import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Suspense } from "react";
import { requireUser } from "@/lib/auth";
import { Skeleton } from "@/components/ui/skeleton";
import { InterviewRoom } from "@/components/interview/InterviewRoom";

export const metadata: Metadata = { title: "Mock interview", robots: { index: false } };

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

async function Room({ params }: { params: PageProps<"/veda/interview/[id]">["params"] }) {
  const { id } = await params;
  if (!UUID.test(id)) notFound();
  const user = await requireUser(`/veda/interview/${id}`);
  return <InterviewRoom user={user} id={id} />;
}

export default function InterviewPage(props: PageProps<"/veda/interview/[id]">) {
  return (
    <Suspense fallback={<Skeleton className="mx-auto h-[70vh] w-full max-w-7xl rounded-2xl" />}>
      <Room params={props.params} />
    </Suspense>
  );
}
