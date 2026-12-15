import { readFile } from "node:fs/promises";
import path from "node:path";
import { ImageResponse } from "next/og";

export const alt = "PyLearn: Learn Python. Practise. Ace the interview.";
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

// Satori renders plain values only, so the Memphis colours are written out here (the one allowed exception).
const INK = "#17140d";
const CREAM = "#f5efe2";
const UNITS: [string, string, string][] = [
  ["Unit I", "#6b5be6", "#ffffff"],
  ["Unit II", "#12b3a4", INK],
  ["Unit III", "#ff5b57", INK],
  ["Unit IV", "#ffc531", INK],
  ["Unit V", "#3aa0ff", INK],
];

export default async function OpengraphImage() {
  const mark = await readFile(path.join(process.cwd(), "public/brand/pylearn-mark.png"));
  const markSrc = `data:image/png;base64,${mark.toString("base64")}`;
  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          flexDirection: "column",
          justifyContent: "space-between",
          background: CREAM,
          color: INK,
          padding: 72,
          fontFamily: "sans-serif",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 24 }}>
          {/* eslint-disable-next-line @next/next/no-img-element -- Satori needs a plain img */}
          <img
            src={markSrc}
            alt=""
            width={96}
            height={96}
            style={{ borderRadius: 24, border: `6px solid ${INK}`, boxShadow: `10px 10px 0 ${INK}` }}
          />
          <div style={{ fontSize: 72, fontWeight: 800, letterSpacing: -2 }}>PyLearn</div>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
          <div style={{ fontSize: 76, fontWeight: 800, lineHeight: 1.02, letterSpacing: -2 }}>Learn Python.</div>
          <div style={{ fontSize: 76, fontWeight: 800, lineHeight: 1.02, letterSpacing: -2 }}>Practise. Ace the interview.</div>
        </div>
        <div style={{ display: "flex", gap: 18 }}>
          {UNITS.map(([label, bg, fg]) => (
            <div
              key={label}
              style={{
                display: "flex",
                padding: "12px 26px",
                borderRadius: 999,
                background: bg,
                color: fg,
                border: `5px solid ${INK}`,
                boxShadow: `6px 6px 0 ${INK}`,
                fontSize: 30,
                fontWeight: 800,
              }}
            >
              {label}
            </div>
          ))}
        </div>
      </div>
    ),
    { ...size }
  );
}
