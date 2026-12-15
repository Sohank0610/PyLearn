"use client";

import type { InterviewReport } from "./interviewTypes";
import { verdict } from "./interviewTypes";

/**
 * The report card as a PDF (jsPDF + jspdf-autotable), loaded only when "Download PDF" is clicked.
 * Standard PDF fonts cover Latin-1 only, so text is reduced to plain characters first.
 */
const INK: [number, number, number] = [17, 24, 39];
const VIOLET: [number, number, number] = [139, 92, 246];
const PRIMARY: [number, number, number] = [79, 70, 229];
const MUTED: [number, number, number] = [107, 114, 128];

export function plain(md: string): string {
  return md
    .replace(/```[a-z]*\n?/gi, "")
    .replace(/\*\*(.+?)\*\*/g, "$1")
    .replace(/`([^`]+)`/g, "$1")
    .replace(/^#+\s*/gm, "")
    .replace(/[–—]/g, "-")
    .replace(/[‘’]/g, "'")
    .replace(/[“”]/g, '"')
    .replace(/…/g, "...")
    .replace(/₹/g, "Rs ")
    .replace(/→/g, "->")
    .replace(/[•·]/g, "-")
    .replace(/[^\x09\x0a\x0d\x20-\x7e\xa0-\xff]/g, "")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
}

const fmt = (n: number | null) => (n === null ? "-" : n.toFixed(1));

export async function downloadReportPdf(r: InterviewReport, name: string) {
  const [{ jsPDF }, { autoTable }] = await Promise.all([import("jspdf"), import("jspdf-autotable")]);
  const doc = new jsPDF({ unit: "pt", format: "a4" });
  const W = doc.internal.pageSize.getWidth();
  const M = 40;

  // branded header: the PyLearn wordmark
  doc.setFillColor(...VIOLET);
  doc.rect(0, 0, W, 6, "F");
  doc.setFont("helvetica", "bold");
  doc.setFontSize(24);
  doc.setTextColor(...PRIMARY);
  doc.text("Py", M, 46);
  doc.setTextColor(...INK);
  doc.text("Learn", M + doc.getTextWidth("Py"), 46);
  doc.setFontSize(11);
  doc.setFont("helvetica", "normal");
  doc.setTextColor(...MUTED);
  doc.text("Veda mock interview report", W - M, 46, { align: "right" });

  doc.setTextColor(...INK);
  doc.setFont("helvetica", "bold");
  doc.setFontSize(18);
  doc.text(`${fmt(r.overall)} / 10  -  ${verdict(r.overall)}`, M, 82);
  doc.setFont("helvetica", "normal");
  doc.setFontSize(10);
  const date = new Date(r.date);
  doc.text(
    plain(
      `${name}  |  ${date.toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric" })}  |  ${Math.max(1, Math.round(r.durationSec / 60))} min  |  ${r.n} questions on ${r.scopeLabel}${r.demo ? "  |  demo mode" : ""}`
    ),
    M,
    100
  );

  autoTable(doc, {
    startY: 116,
    head: [["Criterion", "Average (0-10)"]],
    body: [
      ["Correctness", fmt(r.criteriaAvg.correctness)],
      ["Clarity", fmt(r.criteriaAvg.clarity)],
      ["Code quality", r.criteriaAvg.codeQuality === null ? "n/a (no coding)" : fmt(r.criteriaAvg.codeQuality)],
      ["Edge cases", fmt(r.criteriaAvg.edgeCases)],
      ...r.perTopic.map((t) => [plain(`Topic: ${t.title}`), `${fmt(t.avg)} (${t.count} q)`]),
    ],
    theme: "grid",
    headStyles: { fillColor: VIOLET, textColor: [255, 255, 255] },
    styles: { fontSize: 10, cellPadding: 5 },
    margin: { left: M, right: M },
  });

  autoTable(doc, {
    head: [["#", "Question", "Score", "Strengths / gaps", "Ideal answer"]],
    body: r.questions.map((q) => [
      String(q.index + 1),
      plain(`${q.question}\n\nTopic: ${q.topicTitle}${q.tests ? `\nTests: ${q.tests.passed}/${q.tests.total} passed` : ""}${q.timedOut ? "\n(time ran out)" : ""}`),
      fmt(q.score),
      plain([...q.strengths.map((s) => `+ ${s}`), ...q.gaps.map((g) => `- ${g}`)].join("\n")),
      plain(q.idealAnswer),
    ]),
    theme: "striped",
    headStyles: { fillColor: PRIMARY, textColor: [255, 255, 255] },
    styles: { fontSize: 8.5, cellPadding: 4, valign: "top", overflow: "linebreak" },
    columnStyles: { 0: { cellWidth: 20 }, 1: { cellWidth: 140 }, 2: { cellWidth: 38, halign: "center" }, 3: { cellWidth: 140 } },
    margin: { left: M, right: M, top: 40 },
  });

  // page numbers
  const pages = doc.getNumberOfPages();
  for (let i = 1; i <= pages; i++) {
    doc.setPage(i);
    doc.setFontSize(9);
    doc.setTextColor(...MUTED);
    doc.text(`Page ${i} of ${pages}`, W - M, doc.internal.pageSize.getHeight() - 20, { align: "right" });
    doc.text("pylearn-demo.vercel.app", M, doc.internal.pageSize.getHeight() - 20);
  }

  const d = date;
  const ymd = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  doc.save(`PyLearn-Interview-${ymd}.pdf`);
}
