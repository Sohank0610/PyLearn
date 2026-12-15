"use client";

import { useCallback, useState } from "react";
import { CheckCircle2, Copy, ExternalLink, Keyboard, Play, RotateCcw, Sparkles, XCircle } from "lucide-react";
import { toast } from "sonner";
import { cn } from "@/lib/utils";
import { colabUrl } from "@/lib/config";
import { runPython, useRunnerState, type RunResult, type RunStatus } from "@/lib/pyodide/runner";
import { Button } from "@/components/ui/button";
import { askVeda } from "@/lib/veda/client";
import { MAX_CODE_CHARS, MAX_ERROR_CHARS } from "@/lib/veda/types";
import { CodeEditor } from "./CodeEditor";

/** Trailing whitespace on each line and trailing blank lines are ignored when comparing output. */
export const normalizeOutput = (s: string) =>
  s
    .replace(/\r\n/g, "\n")
    .split("\n")
    .map((l) => l.trimEnd())
    .join("\n")
    .trimEnd();

const STATUS_LABEL: Record<RunStatus, string> = {
  idle: "Ready",
  "loading-runtime": "Loading Python…",
  "loading-packages": "Loading packages…",
  running: "Running…",
  done: "Done",
  error: "Error",
};

const STATUS_STYLE: Record<RunStatus, string> = {
  idle: "bg-surface text-foreground",
  "loading-runtime": "bg-highlight text-on-accent",
  "loading-packages": "bg-highlight text-on-accent",
  running: "bg-sky text-on-accent",
  done: "bg-success text-on-accent",
  error: "bg-destructive text-on-accent",
};

export function StatusPill({ status, packages }: { status: RunStatus; packages?: string[] }) {
  const label =
    status === "loading-packages" && packages?.length
      ? `Loading ${packages.join(", ")} (first time ~5s)…`
      : STATUS_LABEL[status];
  return (
    <span
      role="status"
      aria-live="polite"
      className={cn("ink-2 inline-flex h-7 items-center rounded-full px-2.5 text-xs font-bold whitespace-nowrap", STATUS_STYLE[status])}
    >
      {label}
    </span>
  );
}

/** Opens the Veda sheet (components/veda/VedaFab) with a request. */
export function AskVedaButton({ size = "xs", label = "Ask Veda", onClick }: { size?: "xs" | "sm"; label?: string; onClick: () => void }) {
  return (
    <Button type="button" variant="veda" size={size} onClick={onClick} aria-haspopup="dialog">
      <Sparkles aria-hidden="true" /> {label}
    </Button>
  );
}

/** One line for Veda: "NameError: name 'x' is not defined (line 1)" plus the traceback, capped at 2,000 chars. */
export function formatRunError(err: NonNullable<RunResult["error"]>): string {
  const head = `${err.type === "Timeout" ? "" : `${err.type}: `}${err.message}${err.line ? ` (line ${err.line})` : ""}`;
  return (err.traceback ? `${head}\n${err.traceback}` : head).slice(0, MAX_ERROR_CHARS);
}

/** Debug when the last run failed, otherwise "Explain this code". */
export function askVedaAboutRun(code: string, result: RunResult | null) {
  const err = result?.error;
  if (err && err.type !== "RuntimeLoadError" && err.type !== "InputNeeded") {
    askVeda({
      action: "debug",
      text: err.type === "Timeout" ? "My code was stopped. Why does it never finish?" : `I got a ${err.type}. Help me fix it.`,
      code: code.slice(0, MAX_CODE_CHARS),
      error: formatRunError(err),
    });
  } else {
    askVeda({ action: "chat", text: "Explain this code", code: code.slice(0, MAX_CODE_CHARS) });
  }
}

function OutputDiff({ expected, got }: { expected: string; got: string }) {
  const e = expected.split("\n");
  const g = got.split("\n");
  const rows = Math.max(e.length, g.length);
  return (
    <div className="mt-3">
      <p className="flex items-center gap-1.5 text-sm font-bold text-danger-text">
        <XCircle className="size-4" aria-hidden="true" /> Output differs from the expected output
      </p>
      <div className="mt-2 grid gap-2 font-mono text-xs sm:grid-cols-2">
        {(["Expected", "Your output"] as const).map((label, col) => (
          <div key={label} className="ink-2 overflow-x-auto rounded-md bg-surface p-2">
            <p className="mb-1 font-sans font-bold">{label}</p>
            {Array.from({ length: rows }, (_, i) => {
              const line = (col === 0 ? e : g)[i];
              const diff = e[i] !== g[i];
              return (
                <pre key={i} className={cn("min-h-4 whitespace-pre", diff && (col === 0 ? "bg-success-soft" : "bg-danger-soft"))}>
                  {line ?? ""}
                </pre>
              );
            })}
          </div>
        ))}
      </div>
    </div>
  );
}

export function RunOutput({ result, expectedOutput, onAskVedaWhy }: { result: RunResult; expectedOutput?: string; onAskVedaWhy?: () => void }) {
  const err = result.error;
  const out = normalizeOutput(result.stdout);
  const showCompare = expectedOutput !== undefined && !err;
  const matches = showCompare && out === normalizeOutput(expectedOutput);
  return (
    <div className="border-t-3 border-outline bg-card p-3" aria-live="polite">
      <div className="mb-2 flex items-center justify-between gap-2">
        <span className="text-xs font-bold tracking-wide uppercase">Output</span>
        <span className="ink-2 rounded-full bg-surface px-2 text-xs font-bold">{result.durationMs} ms</span>
      </div>
      {result.stdout ? (
        <pre className="max-h-80 overflow-auto rounded-md bg-code-bg p-3 font-mono text-sm whitespace-pre-wrap text-code-fg">{result.stdout}</pre>
      ) : !err ? (
        <p className="text-sm text-muted-foreground">(no output)</p>
      ) : null}
      {result.stderr ? (
        <pre className="mt-2 max-h-48 overflow-auto rounded-md bg-danger-soft p-3 font-mono text-sm whitespace-pre-wrap text-danger-text">{result.stderr}</pre>
      ) : null}
      {err ? (
        <div className="mt-2 rounded-md border-3 border-outline bg-danger-soft p-3 text-danger-text">
          <p className="font-bold">
            {err.type === "Timeout" || err.type === "InputNeeded" || err.type === "RuntimeLoadError"
              ? err.message
              : `${err.type}: ${err.message}`}
            {err.line ? <span className="font-normal"> (line {err.line})</span> : null}
          </p>
          {err.traceback ? <pre className="mt-2 overflow-x-auto font-mono text-xs whitespace-pre-wrap">{err.traceback}</pre> : null}
          {err.type === "Timeout" && onAskVedaWhy ? (
            <Button type="button" variant="link" size="xs" className="mt-1 h-auto text-danger-text" onClick={onAskVedaWhy}>
              <Sparkles aria-hidden="true" /> Ask Veda why
            </Button>
          ) : null}
        </div>
      ) : null}
      {result.images.map((b64, i) => (
        // eslint-disable-next-line @next/next/no-img-element -- base64 PNG produced by matplotlib in the browser
        <img key={i} src={`data:image/png;base64,${b64}`} alt={`Plot ${i + 1} from your code`} className="ink-2 mt-3 max-w-full rounded-md" />
      ))}
      {showCompare ? (
        matches ? (
          <p className="mt-3 flex items-center gap-1.5 text-sm font-bold text-success-text">
            <CheckCircle2 className="size-4" aria-hidden="true" /> Matches expected output
          </p>
        ) : (
          <OutputDiff expected={normalizeOutput(expectedOutput)} got={out} />
        )
      ) : null}
    </div>
  );
}

export type CodeRunnerProps = {
  code: string;
  title: string;
  expectedOutput?: string;
  runnable?: boolean;
  colab?: string;
  image?: string;
  stdin?: string[];
  fontSize?: number;
  /** called after every run; `ok` = no error and (if expectedOutput is set) output matches */
  onRun?: (ok: boolean, result: RunResult) => void;
};

export function CodeRunner({ code, title, expectedOutput, runnable = true, colab, image, stdin, fontSize = 14, onRun }: CodeRunnerProps) {
  const [value, setValue] = useState(code);
  const [input, setInput] = useState((stdin ?? []).join("\n"));
  const [showInput, setShowInput] = useState(!!stdin?.length);
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState<RunResult | null>(null);
  const runner = useRunnerState();

  const run = useCallback(async () => {
    if (busy) return;
    setBusy(true);
    const lines = input === "" ? [] : input.replace(/\r\n/g, "\n").split("\n");
    const r = await runPython(value, { stdin: lines });
    setResult(r);
    setBusy(false);
    const ok = !r.error && (expectedOutput === undefined || normalizeOutput(r.stdout) === normalizeOutput(expectedOutput));
    onRun?.(ok, r);
  }, [busy, input, value, expectedOutput, onRun]);

  const copy = async () => {
    try {
      await navigator.clipboard.writeText(value);
      toast.success("Code copied");
    } catch {
      toast.error("Couldn't copy. Select the code and press Ctrl+C.");
    }
  };

  const status: RunStatus = busy ? runner.status : result ? (result.error ? "error" : "done") : "idle";
  const runtimeDown = result?.error?.type === "RuntimeLoadError";

  if (!runnable) {
    return (
      <div className="ink overflow-hidden rounded-xl bg-card shadow-hard">
        <CodeEditor value={code} readOnly ariaLabel={`${title} code (read only)`} fontSize={fontSize} />
        <div className="border-t-3 border-outline p-3">
          <p className="text-sm font-bold">This library can&apos;t run in the browser. Here&apos;s the real output:</p>
          {expectedOutput ? (
            <pre className="mt-2 max-h-96 overflow-auto rounded-md bg-code-bg p-3 font-mono text-sm whitespace-pre text-code-fg">{expectedOutput}</pre>
          ) : null}
          {image ? (
            // eslint-disable-next-line @next/next/no-img-element -- pre-rendered plot from public/plots
            <img src={image} alt={`Real output of ${title}`} width={800} loading="lazy" className="ink-2 mt-3 h-auto w-full max-w-2xl rounded-md" />
          ) : null}
          {colab ? (
            <Button asChild variant="secondary" size="xs" className="mt-3">
              <a href={colabUrl(colab)} target="_blank" rel="noreferrer">
                <ExternalLink aria-hidden="true" /> Open in Colab
              </a>
            </Button>
          ) : null}
        </div>
      </div>
    );
  }

  return (
    <div className="ink overflow-hidden rounded-xl bg-card shadow-hard">
      <div className="flex flex-wrap items-center gap-2 border-b-3 border-outline bg-surface p-2" role="toolbar" aria-label={`${title} toolbar`}>
        <Button type="button" size="xs" onClick={run} disabled={busy} aria-keyshortcuts="Control+Enter Meta+Enter" title="Run (Ctrl/Cmd+Enter)">
          <Play aria-hidden="true" /> {busy ? "Running" : "Run"}
        </Button>
        <Button type="button" size="xs" variant="secondary" onClick={() => { setValue(code); setResult(null); }} title="Reset to the original code">
          <RotateCcw aria-hidden="true" /> Reset
        </Button>
        <Button type="button" size="xs" variant="secondary" onClick={copy}>
          <Copy aria-hidden="true" /> Copy
        </Button>
        <Button
          type="button"
          size="xs"
          variant={showInput ? "highlight" : "secondary"}
          onClick={() => setShowInput((s) => !s)}
          aria-expanded={showInput}
          aria-controls={`${title}-input`.replace(/\W+/g, "-")}
        >
          <Keyboard aria-hidden="true" /> Input
        </Button>
        <span className="ml-auto flex items-center gap-2">
          <StatusPill status={status} packages={runner.packages} />
          <AskVedaButton onClick={() => askVedaAboutRun(value, result)} />
        </span>
      </div>
      {showInput ? (
        <div id={`${title}-input`.replace(/\W+/g, "-")} className="border-b-3 border-outline bg-surface p-2">
          <label className="block text-xs font-bold" htmlFor={`${title}-stdin`.replace(/\W+/g, "-")}>
            Input for input(): one value per line
          </label>
          <textarea
            id={`${title}-stdin`.replace(/\W+/g, "-")}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            rows={3}
            spellCheck={false}
            className="ink-2 mt-1 w-full rounded-md bg-card p-2 font-mono text-sm"
          />
        </div>
      ) : null}
      <CodeEditor
        value={value}
        onChange={setValue}
        onRun={run}
        errorLine={result?.error?.line}
        ariaLabel={`${title} code editor`}
        fontSize={fontSize}
      />
      {result ? (
        <RunOutput result={result} expectedOutput={runtimeDown ? undefined : expectedOutput} onAskVedaWhy={() => askVedaAboutRun(value, result)} />
      ) : null}
      {runtimeDown && expectedOutput ? (
        <div className="border-t-3 border-outline p-3">
          <p className="text-sm font-bold">Here&apos;s the output this code produces:</p>
          <pre className="mt-2 overflow-x-auto rounded-md bg-code-bg p-3 font-mono text-sm text-code-fg">{expectedOutput}</pre>
        </div>
      ) : null}
    </div>
  );
}
