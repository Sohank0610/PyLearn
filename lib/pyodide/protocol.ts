/** Messages between the page and the Pyodide web worker. */

export const PYODIDE_VERSION = "0.27.7";
export const PYODIDE_INDEX_URL = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;

export type RunStatus = "idle" | "loading-runtime" | "loading-packages" | "running" | "done" | "error";

export type PyError = {
  /** e.g. "NameError", "Timeout", "InputNeeded", "RuntimeLoadError" */
  type: string;
  message: string;
  /** 1-based line in the user's code, when known */
  line?: number;
  /** traceback limited to the user's code */
  traceback?: string;
};

export type TestSpec = { input: string; output: string };
export type TestResult = { pass: boolean; got?: string; error?: string };

export type RunResult = {
  stdout: string;
  stderr: string;
  error?: PyError;
  /** base64 PNG (no data: prefix) */
  images: string[];
  durationMs: number;
  /** only for runTests() */
  tests?: TestResult[];
};

export type WorkerRequest =
  | { type: "init" }
  | {
      type: "run";
      id: number;
      code: string;
      stdin: string[];
      packages: string[];
      keepGlobals: boolean;
      tests?: { functionName: string; specs: TestSpec[] };
    };

export type WorkerResponse =
  | { type: "status"; status: RunStatus; packages?: string[]; id?: number }
  | { type: "ready" }
  | { type: "init-error"; message: string }
  | { type: "result"; id: number; result: RunResult };
