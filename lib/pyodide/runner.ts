"use client";

import { useSyncExternalStore } from "react";
import type { RunResult, RunStatus, TestSpec, WorkerRequest, WorkerResponse } from "./protocol";

export type { RunResult, RunStatus, TestResult, TestSpec, PyError } from "./protocol";

/**
 * One shared Pyodide worker per tab.
 * - Created lazily (first Run, or a hover/focus prefetch of the Code tab).
 * - Runs are queued, so two editors never run at the same time.
 * - On timeout the worker is terminated and the next run starts a fresh one.
 */

export type RunOptions = {
  stdin?: string[];
  /** counted from the moment the code starts running (runtime and package downloads are not counted);
   *  raised to 30 s for code that imports matplotlib, pandas, scipy, scikit-learn, statsmodels or nltk */
  timeoutMs?: number;
  packages?: string[];
  /** Playground only: keep variables between runs */
  keepGlobals?: boolean;
};

type State = { status: RunStatus; packages: string[]; runtimeReady: boolean; runtimeFailed: boolean };

let state: State = { status: "idle", packages: [], runtimeReady: false, runtimeFailed: false };
const listeners = new Set<() => void>();
const setState = (patch: Partial<State>) => {
  state = { ...state, ...patch };
  listeners.forEach((l) => l());
};

let worker: Worker | null = null;
let nextId = 1;
let queue: Promise<unknown> = Promise.resolve();
const pending = new Map<number, (r: RunResult) => void>();
const onRunning = new Map<number, () => void>();

function getWorker(): Worker {
  if (worker) return worker;
  const w = new Worker(new URL("./pyodide.worker.ts", import.meta.url), { type: "module", name: "pyodide" });
  w.onmessage = (ev: MessageEvent<WorkerResponse>) => {
    const m = ev.data;
    if (m.type === "status") {
      if (m.status === "running" && m.id !== undefined) onRunning.get(m.id)?.();
      setState({ status: m.status, packages: m.packages ?? [] });
    } else if (m.type === "ready") {
      setState({ runtimeReady: true, runtimeFailed: false, status: state.status === "loading-runtime" ? "idle" : state.status });
    } else if (m.type === "init-error") {
      setState({ runtimeFailed: true, status: "error" });
    } else if (m.type === "result") {
      const done = pending.get(m.id);
      pending.delete(m.id);
      onRunning.delete(m.id);
      if (m.result.error?.type === "RuntimeLoadError") setState({ runtimeFailed: true });
      setState({ status: m.result.error ? "error" : "done", packages: [] });
      done?.(m.result);
    }
  };
  w.onerror = () => {
    setState({ runtimeFailed: true, status: "error" });
    for (const resolve of pending.values()) resolve(loadFailure());
    pending.clear();
  };
  worker = w;
  return w;
}

function loadFailure(): RunResult {
  return {
    stdout: "",
    stderr: "",
    images: [],
    durationMs: 0,
    error: { type: "RuntimeLoadError", message: "Couldn't load the Python runtime. Check your connection." },
  };
}

function killWorker() {
  worker?.terminate();
  worker = null;
  setState({ runtimeReady: false });
}

/** Start downloading Pyodide without running anything (hover/focus prefetch). */
export function prefetchPython() {
  if (typeof window === "undefined" || state.runtimeReady || worker) return;
  getWorker().postMessage({ type: "init" } satisfies WorkerRequest);
}

/** Importing big scientific libraries (first matplotlib import builds a font cache) takes seconds by itself. */
const HEAVY_IMPORT = /^\s*(?:import|from)\s+(matplotlib|sklearn|scipy|statsmodels|pandas|seaborn|nltk)\b/m;

function send(code: string, opts: RunOptions, tests?: { functionName: string; specs: TestSpec[] }): Promise<RunResult> {
  const { stdin = [], packages = [], keepGlobals = false } = opts;
  const base = opts.timeoutMs ?? 8000;
  const timeoutMs = HEAVY_IMPORT.test(code) ? Math.max(base, 30000) : base;
  const task = () =>
    new Promise<RunResult>((resolve) => {
      const id = nextId++;
      const w = getWorker();
      if (!state.runtimeReady) setState({ status: "loading-runtime" });
      let timer: ReturnType<typeof setTimeout> | undefined;
      pending.set(id, (r) => {
        clearTimeout(timer);
        resolve(r);
      });
      onRunning.set(id, () => {
        timer = setTimeout(() => {
          if (!pending.has(id)) return;
          pending.delete(id);
          onRunning.delete(id);
          killWorker();
          setState({ status: "error", packages: [] });
          resolve({
            stdout: "",
            stderr: "",
            images: [],
            durationMs: timeoutMs,
            error: { type: "Timeout", message: `Stopped after ${Math.round(timeoutMs / 1000)}s: is there an infinite loop?` },
          });
        }, timeoutMs);
      });
      w.postMessage({ type: "run", id, code, stdin, packages, keepGlobals, tests } satisfies WorkerRequest);
    });
  const p = queue.then(task, task);
  queue = p.catch(() => undefined);
  return p;
}

/** Run Python in the shared worker. Never throws: failures come back in `result.error`. */
export function runPython(code: string, opts: RunOptions = {}): Promise<RunResult> {
  return send(code, opts);
}

/** Run the user's code, then call `functionName(*args)` for each test. Comparison happens in Python. */
export function runTests(code: string, functionName: string, specs: TestSpec[], opts: RunOptions = {}): Promise<RunResult> {
  return send(code, opts, { functionName, specs });
}

const subscribe = (l: () => void) => {
  listeners.add(l);
  return () => listeners.delete(l);
};
const SERVER: State = { status: "idle", packages: [], runtimeReady: false, runtimeFailed: false };

/** Shared runner status for the status pill. */
export function useRunnerState(): State {
  return useSyncExternalStore(subscribe, () => state, () => SERVER);
}
