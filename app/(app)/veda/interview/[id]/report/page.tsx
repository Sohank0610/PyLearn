import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Suspense } from "react";
import { requireUser } from "@/lib/auth";
import { Skeleton } from "@/components/ui/skeleton";
import { InterviewReportView } from "@/components/interview/InterviewReportView";

export const metadata: Metadata = { title: "Interview report", robots: { index: false } };

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

async function Report({ params }: { params: PageProps<"/veda/interview/[id]/report">["params"] }) {
  const { id } = await params;
  if (!UUID.test(id)) notFound();
  const user = await requireUser(`/veda/interview/${id}/report`);
  return <InterviewReportView user={user} id={id} />;
}

export default function ReportPage(props: PageProps<"/veda/interview/[id]/report">) {
  return (
    <Suspense fallback={<Skeleton className="mx-auto h-[60vh] w-full max-w-5xl rounded-2xl" />}>
      <Report params={props.params} />
    </Suspense>
  );
}
