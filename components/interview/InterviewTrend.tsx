"use client";

import { useRouter } from "next/navigation";
import { CartesianGrid, Line, LineChart, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import type { InterviewRecord } from "@/lib/settings";

/** Score trend of the last 10 completed interviews (x = date, y = overall). Loaded with next/dynamic. */
export default function InterviewTrend({ records }: { records: InterviewRecord[] }) {
  const router = useRouter();
  const data = records
    .filter((r) => r.status === "completed" && r.overall !== null)
    .slice(0, 10)
    .reverse()
    .map((r) => ({
      id: r.id,
      score: r.overall,
      label: new Date(r.date).toLocaleDateString("en-IN", { day: "numeric", month: "short" }),
    }));

  return (
    <div className="h-52 w-full" role="img" aria-label={`Score trend of your last ${data.length} mock interviews: ${data.map((d) => d.score).join(", ")} out of 10`}>
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={data} margin={{ top: 8, right: 12, bottom: 0, left: -18 }}>
          <CartesianGrid stroke="var(--border)" strokeDasharray="3 3" />
          <XAxis dataKey="label" tick={{ fontSize: 12, fill: "var(--muted-foreground)" }} stroke="var(--outline)" />
          <YAxis domain={[0, 10]} ticks={[0, 2.5, 5, 7.5, 10]} tick={{ fontSize: 12, fill: "var(--muted-foreground)" }} stroke="var(--outline)" />
          <ReferenceLine
            y={7.5}
            stroke="var(--success)"
            strokeDasharray="5 5"
            label={{ value: "Interview ready", position: "insideTopLeft", fontSize: 11, fill: "var(--success-text)" }}
          />
          <Tooltip
            formatter={(v) => [`${v} / 10`, "Score"]}
            contentStyle={{ background: "var(--card)", border: "2px solid var(--outline)", borderRadius: 8, color: "var(--foreground)" }}
          />
          <Line
            type="monotone"
            dataKey="score"
            stroke="var(--veda)"
            strokeWidth={3}
            isAnimationActive={false}
            dot={{ r: 5, fill: "var(--veda)", stroke: "var(--outline)", strokeWidth: 2, cursor: "pointer" }}
            activeDot={{
              r: 7,
              cursor: "pointer",
              onClick: (_e: unknown, payload: unknown) => {
                const id = (payload as { payload?: { id?: string } })?.payload?.id;
                if (id) router.push(`/veda/interview/${id}/report`);
              },
            }}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
