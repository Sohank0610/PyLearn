"use client";

import { Bar, BarChart, CartesianGrid, PolarAngleAxis, PolarGrid, PolarRadiusAxis, Radar, RadarChart, ResponsiveContainer, Tooltip, XAxis, YAxis, Cell } from "recharts";
import type { InterviewReport } from "@/lib/veda/interviewTypes";

const tip = { background: "var(--card)", border: "2px solid var(--outline)", borderRadius: 8, color: "var(--foreground)" };
const barFill = (v: number) => (v >= 7.5 ? "var(--success)" : v >= 5 ? "var(--highlight)" : "var(--destructive)");

/** Criteria radar + scores by topic. Loaded with next/dynamic (Recharts stays off other pages). */
export default function ReportCharts({ report }: { report: InterviewReport }) {
  const c = report.criteriaAvg;
  const radar = [
    { k: "Correctness", v: c.correctness ?? 0 },
    { k: "Clarity", v: c.clarity ?? 0 },
    { k: "Code quality", v: c.codeQuality ?? 0 },
    { k: "Edge cases", v: c.edgeCases ?? 0 },
  ];
  const bars = report.perTopic.map((t) => ({ name: t.title.length > 18 ? `${t.title.slice(0, 17)}…` : t.title, full: t.title, avg: t.avg }));
  return (
    <div className="grid gap-4 md:grid-cols-2">
      <figure className="ink rounded-2xl bg-card p-4 shadow-hard">
        <figcaption className="mb-2 text-lg font-bold">Criteria</figcaption>
        <div
          className="h-64"
          role="img"
          aria-label={`Average criteria scores: ${radar.map((r) => `${r.k} ${r.v}`).join(", ")}${c.codeQuality === null ? " (no coding questions)" : ""}`}
        >
          <ResponsiveContainer width="100%" height="100%">
            <RadarChart data={radar} outerRadius="62%" margin={{ top: 8, right: 36, bottom: 8, left: 36 }}>
              <PolarGrid stroke="var(--border)" />
              <PolarAngleAxis dataKey="k" tick={{ fontSize: 12, fill: "var(--foreground)" }} />
              <PolarRadiusAxis domain={[0, 10]} tickCount={3} tick={{ fontSize: 10, fill: "var(--muted-foreground)" }} />
              <Radar dataKey="v" stroke="var(--veda)" fill="var(--veda)" fillOpacity={0.35} strokeWidth={2} isAnimationActive={false} />
              <Tooltip contentStyle={tip} formatter={(v) => [`${v} / 10`, "Average"]} />
            </RadarChart>
          </ResponsiveContainer>
        </div>
        {c.codeQuality === null ? <p className="text-xs text-muted-foreground">Code quality is only scored on coding questions.</p> : null}
      </figure>
      <figure className="ink rounded-2xl bg-card p-4 shadow-hard">
        <figcaption className="mb-2 text-lg font-bold">Scores by topic</figcaption>
        <div className="h-64" role="img" aria-label={`Average score by topic: ${report.perTopic.map((t) => `${t.title} ${t.avg}`).join(", ")}`}>
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={bars} layout="vertical" margin={{ left: 8, right: 16 }}>
              <CartesianGrid stroke="var(--border)" strokeDasharray="3 3" horizontal={false} />
              <XAxis type="number" domain={[0, 10]} ticks={[0, 2.5, 5, 7.5, 10]} tick={{ fontSize: 11, fill: "var(--muted-foreground)" }} stroke="var(--outline)" />
              <YAxis type="category" dataKey="name" width={120} tick={{ fontSize: 11, fill: "var(--foreground)" }} stroke="var(--outline)" />
              <Tooltip contentStyle={tip} formatter={(v) => [`${v} / 10`, "Average"]} labelFormatter={(_l, p) => (p?.[0]?.payload as { full?: string })?.full ?? ""} />
              <Bar dataKey="avg" stroke="var(--outline)" strokeWidth={2} radius={[0, 6, 6, 0]} isAnimationActive={false}>
                {bars.map((b) => (
                  <Cell key={b.full} fill={barFill(b.avg)} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>
      </figure>
    </div>
  );
}
