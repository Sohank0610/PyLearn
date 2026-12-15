"use client";

import { useCallback, useEffect, useMemo, useState, useSyncExternalStore, type ReactNode } from "react";
import Link from "next/link";
import { useWindowVirtualizer } from "@tanstack/react-virtual";
import { Check, ChevronDown, Copy, Download, FileText, MessagesSquare, Mic, Search, Shuffle, X } from "lucide-react";
import { toast } from "sonner";
import { cn } from "@/lib/utils";
import { UNITS } from "@/lib/syllabus";
import { UNIT_STYLE } from "@/lib/design";
import { subscribeStore, writeStore } from "@/lib/localStore";
import { plain } from "@/lib/veda/reportPdf";
import { Button } from "@/components/ui/button";
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { VedaMarkdown } from "@/components/veda/VedaMarkdown";
import type { ClientUser } from "@/components/auth/UserProvider";

export type BankItem = {
  id: string;
  unit: number;
  slug: string;
  topicTitle: string;
  /** position in the topic's interview[] (the "I knew this" flags use it) */
  index: number;
  level: "basic" | "intermediate" | "advanced";
  q: string;
  a: string;
};

type Level = BankItem["level"] | "all";
const LEVEL_LABEL = { basic: "Basic", intermediate: "Intermediate", advanced: "Advanced" } as const;
const LEVEL_STYLE: Record<BankItem["level"], string> = {
  basic: "bg-teal text-on-accent",
  intermediate: "bg-highlight text-on-accent",
  advanced: "bg-primary text-on-accent",
};

/** All "I knew this" flags for the user: { "1/looping": [0, 3] } (same keys as the topic page). */
function useKnewFlags(email: string): Record<string, number[]> | null {
  const prefix = `pylearn:${email}:knew:`;
  const snap = useSyncExternalStore(
    subscribeStore,
    () => {
      try {
        const parts: string[] = [];
        for (let i = 0; i < window.localStorage.length; i++) {
          const k = window.localStorage.key(i);
          if (k?.startsWith(prefix)) parts.push(`${k.slice(prefix.length)}=${window.localStorage.getItem(k)}`);
        }
        return parts.sort().join("\n");
      } catch {
        return "";
      }
    },
    () => null
  );
  return useMemo(() => {
    if (snap === null) return null;
    const out: Record<string, number[]> = {};
    for (const line of snap ? snap.split("\n") : []) {
      const eq = line.indexOf("=");
      try {
        const v: unknown = JSON.parse(line.slice(eq + 1));
        if (Array.isArray(v)) out[line.slice(0, eq)] = v.filter((n): n is number => typeof n === "number");
      } catch {
        /* ignore a corrupt flag */
      }
    }
    return out;
  }, [snap]);
}

/** Highlight matches of `query` in `text`; backtick spans render as code. */
function Highlight({ text, query }: { text: string; query: string }): ReactNode {
  const q = query.trim();
  const mark = (s: string, key: string) => {
    if (!q) return <span key={key}>{s}</span>;
    const re = new RegExp(`(${q.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "ig");
    return (
      <span key={key}>
        {s.split(re).map((part, i) =>
          i % 2 ? (
            <mark key={i} className="rounded bg-highlight px-0.5 text-on-accent">
              {part}
            </mark>
          ) : (
            part
          )
        )}
      </span>
    );
  };
  return (
    <>
      {text.split(/(`[^`]+`)/g).map((part, i) =>
        part.startsWith("`") && part.endsWith("`") && part.length > 2 ? (
          <code key={i} className="ink-2 rounded bg-surface px-1 font-mono text-[0.9em]">
            {mark(part.slice(1, -1), `c${i}`)}
          </code>
        ) : (
          mark(part, `t${i}`)
        )
      )}
    </>
  );
}

function download(name: string, body: BlobPart, type: string) {
  const url = URL.createObjectURL(new Blob([body], { type }));
  const a = document.createElement("a");
  a.href = url;
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

export function InterviewBank({ user, items }: { user: ClientUser; items: BankItem[] }) {
  const [units, setUnits] = useState<number[]>([]);
  const [topic, setTopic] = useState("all");
  const [level, setLevel] = useState<Level>("all");
  const [hideKnew, setHideKnew] = useState(false);
  const [query, setQuery] = useState("");
  const [search, setSearch] = useState("");
  const [open, setOpen] = useState<Set<string>>(() => new Set());
  const [flash, setFlash] = useState<BankItem[] | null>(null);
  const knew = useKnewFlags(user.email);
  const [scrollMargin, setScrollMargin] = useState(0);
  // the list's distance from the top of the page, measured when it mounts (a callback ref, not a read during render)
  const listRef = useCallback((el: HTMLDivElement | null) => {
    if (el) setScrollMargin((m) => (Math.abs(m - el.offsetTop) > 1 ? el.offsetTop : m));
  }, []);

  // debounce search by 200 ms
  useEffect(() => {
    const t = setTimeout(() => setSearch(query), 200);
    return () => clearTimeout(t);
  }, [query]);

  const topics = useMemo(() => {
    const seen = new Map<string, { key: string; title: string; unit: number }>();
    for (const it of items) if (!units.length || units.includes(it.unit)) seen.set(`${it.unit}/${it.slug}`, { key: `${it.unit}/${it.slug}`, title: it.topicTitle, unit: it.unit });
    return [...seen.values()];
  }, [items, units]);

  const isKnown = (it: BankItem) => !!knew?.[`${it.unit}/${it.slug}`]?.includes(it.index);

  const filtered = useMemo(() => {
    const s = search.trim().toLowerCase();
    return items.filter(
      (it) =>
        (!units.length || units.includes(it.unit)) &&
        (topic === "all" || `${it.unit}/${it.slug}` === topic) &&
        (level === "all" || it.level === level) &&
        (!hideKnew || !knew?.[`${it.unit}/${it.slug}`]?.includes(it.index)) &&
        (!s || it.q.toLowerCase().includes(s) || it.a.toLowerCase().includes(s))
    );
  }, [hideKnew, items, knew, level, search, topic, units]);

  const virtualizer = useWindowVirtualizer({
    count: filtered.length,
    estimateSize: () => 150,
    overscan: 6,
    scrollMargin,
    getItemKey: (i) => filtered[i]?.id ?? i,
  });

  const toggleUnit = (u: number) => {
    setUnits((cur) => (cur.includes(u) ? cur.filter((x) => x !== u) : [...cur, u].sort()));
    setTopic("all");
  };

  const toggleKnew = (it: BankItem) => {
    const key = `pylearn:${user.email}:knew:${it.unit}/${it.slug}`;
    const cur = knew?.[`${it.unit}/${it.slug}`] ?? [];
    writeStore(key, cur.includes(it.index) ? cur.filter((n) => n !== it.index) : [...cur, it.index].sort((a, b) => a - b));
  };

  const copy = async (it: BankItem) => {
    try {
      await navigator.clipboard.writeText(`Q: ${it.q}\n\nA: ${it.a}`);
      toast.success("Question and answer copied");
    } catch {
      toast.error("Couldn't copy to the clipboard.");
    }
  };

  const exportMd = () => {
    const md = [
      "# PyLearn interview bank",
      "",
      `${filtered.length} questions${search ? ` matching "${search}"` : ""}.`,
      "",
      ...filtered.flatMap((it, n) => [`## ${n + 1}. ${it.q}`, "", `*Unit ${it.unit} · ${it.topicTitle} · ${LEVEL_LABEL[it.level]}*`, "", it.a, ""]),
    ].join("\n");
    download("PyLearn-Interview-Bank.md", md, "text/markdown;charset=utf-8");
  };

  const exportPdf = async () => {
    const [{ jsPDF }, { autoTable }] = await Promise.all([import("jspdf"), import("jspdf-autotable")]);
    const doc = new jsPDF({ unit: "pt", format: "a4" });
    doc.setFont("helvetica", "bold");
    doc.setFontSize(20);
    doc.text("PyLearn interview bank", 40, 50);
    doc.setFont("helvetica", "normal");
    doc.setFontSize(10);
    doc.text(`${filtered.length} questions`, 40, 68);
    autoTable(doc, {
      startY: 80,
      head: [["#", "Question", "Answer"]],
      body: filtered.map((it, n) => [String(n + 1), plain(`${it.q}\n\nUnit ${it.unit} - ${it.topicTitle} - ${LEVEL_LABEL[it.level]}`), plain(it.a)]),
      styles: { fontSize: 8.5, cellPadding: 4, valign: "top" },
      headStyles: { fillColor: [139, 92, 246] },
      columnStyles: { 0: { cellWidth: 24 }, 1: { cellWidth: 180 } },
      margin: { left: 40, right: 40 },
    });
    const pages = doc.getNumberOfPages();
    for (let i = 1; i <= pages; i++) {
      doc.setPage(i);
      doc.setFontSize(9);
      doc.text(`Page ${i} of ${pages}`, doc.internal.pageSize.getWidth() - 40, doc.internal.pageSize.getHeight() - 20, { align: "right" });
    }
    doc.save("PyLearn-Interview-Bank.pdf");
  };

  const startFlash = () => {
    const pool = filtered.length ? filtered : items;
    const shuffled = [...pool].sort(() => Math.random() - 0.5).slice(0, 10);
    setFlash(shuffled);
  };

  const levelCounts = useMemo(() => {
    const c: Record<Level, number> = { all: 0, basic: 0, intermediate: 0, advanced: 0 };
    for (const it of items) {
      if (units.length && !units.includes(it.unit)) continue;
      if (topic !== "all" && `${it.unit}/${it.slug}` !== topic) continue;
      c.all++;
      c[it.level]++;
    }
    return c;
  }, [items, topic, units]);

  return (
    <div className="mx-auto w-full max-w-5xl space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="flex items-center gap-2 text-3xl sm:text-4xl">
          <MessagesSquare className="size-7 text-veda" aria-hidden="true" /> Interview bank
        </h1>
        <div className="flex flex-wrap gap-2">
          <Button type="button" variant="veda" onClick={startFlash}>
            <Shuffle aria-hidden="true" /> Random 10
          </Button>
          <Button type="button" variant="secondary" onClick={exportMd} disabled={!filtered.length}>
            <FileText aria-hidden="true" /> Markdown
          </Button>
          <Button type="button" variant="secondary" onClick={() => void exportPdf()} disabled={!filtered.length}>
            <Download aria-hidden="true" /> PDF
          </Button>
        </div>
      </div>

      {/* filters */}
      <section aria-label="Filters" className="ink space-y-4 rounded-2xl bg-card p-4 shadow-hard">
        <div className="relative">
          <Search className="pointer-events-none absolute top-1/2 left-3 size-4 -translate-y-1/2 text-muted-foreground" aria-hidden="true" />
          <label htmlFor="bank-search" className="sr-only">
            Search questions and answers
          </label>
          <input
            id="bank-search"
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search 270 questions and answers, e.g. decorator"
            className="ink-2 h-11 w-full rounded-lg bg-background pr-3 pl-9 text-sm"
          />
        </div>
        <div className="flex flex-wrap items-center gap-2" role="group" aria-label="Units">
          <span className="text-sm font-bold">Units:</span>
          {UNITS.map((u) => {
            const on = units.includes(u.number);
            return (
              <button
                key={u.number}
                type="button"
                aria-pressed={on}
                onClick={() => toggleUnit(u.number)}
                className={cn(
                  "ink-2 min-h-9 rounded-full px-3 text-sm font-bold",
                  on ? cn(UNIT_STYLE[u.number].bg, UNIT_STYLE[u.number].text) : "bg-background hover:bg-surface"
                )}
                title={u.title}
              >
                Unit {u.roman}
              </button>
            );
          })}
          {units.length ? (
            <Button type="button" size="xs" variant="link" onClick={() => setUnits([])}>
              <X aria-hidden="true" /> Clear
            </Button>
          ) : null}
        </div>
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-[minmax(0,1fr)_auto_auto] sm:items-center">
          <label className="flex items-center gap-2 text-sm font-bold">
            Topic
            <select value={topic} onChange={(e) => setTopic(e.target.value)} className="ink-2 h-10 min-w-0 flex-1 rounded-lg bg-background px-2 text-sm font-medium">
              <option value="all">All topics</option>
              {topics.map((t) => (
                <option key={t.key} value={t.key}>
                  {t.title}
                </option>
              ))}
            </select>
          </label>
          <div className="flex flex-wrap gap-1.5" role="radiogroup" aria-label="Level">
            {(["all", "basic", "intermediate", "advanced"] as Level[]).map((l) => (
              <button
                key={l}
                type="button"
                role="radio"
                aria-checked={level === l}
                onClick={() => setLevel(l)}
                className={cn("ink-2 min-h-9 rounded-full px-3 text-xs font-bold", level === l ? "bg-foreground text-background" : "bg-background hover:bg-surface")}
              >
                {l === "all" ? "All" : LEVEL_LABEL[l]} ({levelCounts[l]})
              </button>
            ))}
          </div>
          <label className="flex min-h-11 cursor-pointer items-center gap-2 text-sm font-bold">
            <input type="checkbox" checked={hideKnew} onChange={(e) => setHideKnew(e.target.checked)} className="size-5 accent-[var(--veda)]" />
            Hide ones I knew
          </label>
        </div>
      </section>

      <p className="text-sm font-bold" aria-live="polite">
        {filtered.length} {filtered.length === 1 ? "question" : "questions"}
      </p>

      {/* virtualised list */}
      <div ref={listRef} className="relative" style={{ height: virtualizer.getTotalSize() }}>
        {virtualizer.getVirtualItems().map((row) => {
          const it = filtered[row.index];
          const expanded = open.has(it.id);
          const known = isKnown(it);
          return (
            <div
              key={row.key}
              data-index={row.index}
              ref={virtualizer.measureElement}
              className="absolute inset-x-0 top-0 pb-3"
              style={{ transform: `translateY(${row.start - scrollMargin}px)` }}
            >
              <article className="ink rounded-xl bg-card p-4 shadow-hard-sm" aria-labelledby={`q-${row.index}`}>
                <div className="mb-2 flex flex-wrap items-center gap-1.5 text-xs font-bold">
                  <span className={cn("ink-2 rounded-full px-2.5 py-0.5", UNIT_STYLE[it.unit as 1].bg, UNIT_STYLE[it.unit as 1].text)}>Unit {it.unit}</span>
                  <Link href={`/learn/${it.unit}/${it.slug}?tab=interview`} className="ink-2 rounded-full bg-surface px-2.5 py-0.5 hover:underline">
                    {it.topicTitle}
                  </Link>
                  <span className={cn("ink-2 rounded-full px-2.5 py-0.5", LEVEL_STYLE[it.level])}>{LEVEL_LABEL[it.level]}</span>
                  {known ? (
                    <span className="ml-auto inline-flex items-center gap-1 text-success-text">
                      <Check className="size-4" aria-hidden="true" /> Knew it
                    </span>
                  ) : null}
                </div>
                <h2 id={`q-${row.index}`} className="text-base leading-snug font-bold sm:text-lg">
                  <Highlight text={it.q} query={search} />
                </h2>
                {expanded ? (
                  <div className="mt-3 rounded-lg bg-surface p-3">
                    <VedaMarkdown text={it.a} />
                  </div>
                ) : null}
                <div className="mt-3 flex flex-wrap gap-2">
                  <Button
                    type="button"
                    size="xs"
                    variant="secondary"
                    aria-expanded={expanded}
                    onClick={() =>
                      setOpen((s) => {
                        const n = new Set(s);
                        if (n.has(it.id)) n.delete(it.id);
                        else n.add(it.id);
                        return n;
                      })
                    }
                  >
                    <ChevronDown className={cn("transition-transform", expanded && "rotate-180")} aria-hidden="true" /> {expanded ? "Hide answer" : "Show answer"}
                  </Button>
                  <Button type="button" size="xs" variant={known ? "highlight" : "secondary"} aria-pressed={known} onClick={() => toggleKnew(it)} disabled={knew === null}>
                    <Check aria-hidden="true" /> I knew this
                  </Button>
                  <Button type="button" size="xs" variant="secondary" onClick={() => void copy(it)}>
                    <Copy aria-hidden="true" /> Copy
                  </Button>
                  <Button asChild size="xs" variant="veda">
                    <Link href={`/veda/interview?scope=topic&unit=${it.unit}&topic=${it.slug}`}>
                      <Mic aria-hidden="true" /> Practise with Veda
                    </Link>
                  </Button>
                </div>
              </article>
            </div>
          );
        })}
      </div>
      {!filtered.length ? (
        <div className="ink rounded-2xl bg-card p-8 text-center shadow-hard">
          <p className="font-bold">No questions match these filters.</p>
          <p className="text-sm text-muted-foreground">Clear the search or pick another unit.</p>
        </div>
      ) : null}

      <FlashCards cards={flash} onClose={() => setFlash(null)} onKnew={(it) => !isKnown(it) && toggleKnew(it)} />
    </div>
  );
}

function FlashCards({ cards, onClose, onKnew }: { cards: BankItem[] | null; onClose: () => void; onKnew: (it: BankItem) => void }) {
  const [pos, setPos] = useState(0);
  const [shown, setShown] = useState(false);
  const [score, setScore] = useState(0);
  const total = cards?.length ?? 0;
  const done = pos >= total;
  const card = cards?.[pos];

  const reset = () => {
    setPos(0);
    setShown(false);
    setScore(0);
  };
  const next = (knewIt: boolean) => {
    if (knewIt && card) {
      setScore((s) => s + 1);
      onKnew(card);
    }
    setShown(false);
    setPos((p) => p + 1);
  };

  return (
    <Dialog
      open={!!cards}
      onOpenChange={(o) => {
        if (!o) {
          onClose();
          reset();
        }
      }}
    >
      <DialogContent className="max-h-[90dvh] overflow-y-auto sm:max-w-2xl">
        <DialogHeader>
          <DialogTitle>Random 10: flash cards</DialogTitle>
          <DialogDescription>{done ? "Round complete." : `Card ${pos + 1} of ${total}. Answer in your head, then reveal.`}</DialogDescription>
        </DialogHeader>
        {done ? (
          <div className="space-y-4 text-center" aria-live="polite">
            <p className="font-display text-5xl font-bold">
              {score}/{total}
            </p>
            <p>{score === total ? "Perfect. You're interview ready on these!" : "The ones you didn't know are worth a second look."}</p>
            <div className="flex justify-center gap-2">
              <Button type="button" variant="veda" onClick={reset}>
                Go again
              </Button>
              <Button
                type="button"
                variant="secondary"
                onClick={() => {
                  onClose();
                  reset();
                }}
              >
                Close
              </Button>
            </div>
          </div>
        ) : card ? (
          <div className="space-y-4">
            <p className="text-xs font-bold text-muted-foreground">
              Unit {card.unit} · {card.topicTitle} · {LEVEL_LABEL[card.level]}
            </p>
            <p className="text-lg font-bold">
              <Highlight text={card.q} query="" />
            </p>
            {shown ? (
              <>
                <div className="rounded-lg bg-surface p-3">
                  <VedaMarkdown text={card.a} />
                </div>
                <div className="flex flex-wrap gap-2">
                  <Button type="button" variant="highlight" onClick={() => next(true)}>
                    <Check aria-hidden="true" /> Knew it
                  </Button>
                  <Button type="button" variant="secondary" onClick={() => next(false)}>
                    <X aria-hidden="true" /> Didn&apos;t know
                  </Button>
                </div>
              </>
            ) : (
              <Button type="button" variant="veda" onClick={() => setShown(true)}>
                Reveal answer
              </Button>
            )}
          </div>
        ) : null}
      </DialogContent>
    </Dialog>
  );
}
