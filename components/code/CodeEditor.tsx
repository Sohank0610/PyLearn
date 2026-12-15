"use client";

import dynamic from "next/dynamic";
import { useEffect, useRef, useState } from "react";
import type { Monaco, OnMount } from "@monaco-editor/react";
import { Skeleton } from "@/components/ui/skeleton";

/** Monaco is ~2 MB from the CDN, so it only loads on the client, when an editor is actually shown. */
const Monaco = dynamic(() => import("@monaco-editor/react").then((m) => m.default), {
  ssr: false,
  loading: () => <EditorSkeleton />,
});

export function EditorSkeleton({ height = 160 }: { height?: number }) {
  return <Skeleton className="w-full rounded-none bg-code-bg/90" style={{ height }} aria-label="Loading editor" />;
}

type Editor = Parameters<OnMount>[0];

const LINE_HEIGHT = 1.55;

/** Reads the design tokens so Monaco matches the Memphis code colours (tokens are the only source of colour). */
function defineTheme(monaco: Monaco) {
  const css = getComputedStyle(document.documentElement);
  const v = (name: string) => css.getPropertyValue(name).trim().replace("#", "");
  monaco.editor.defineTheme("pylearn-dark", {
    base: "vs-dark",
    inherit: true,
    rules: [
      { token: "keyword", foreground: v("--code-keyword") },
      { token: "string", foreground: v("--code-string") },
      { token: "number", foreground: v("--code-number") },
      { token: "comment", foreground: v("--code-comment"), fontStyle: "italic" },
      { token: "identifier", foreground: v("--code-fg") },
    ],
    colors: {
      "editor.background": `#${v("--code-bg")}`,
      "editor.foreground": `#${v("--code-fg")}`,
      "editorLineNumber.foreground": `#${v("--code-comment")}`,
    },
  });
}

/** Moves focus to the next/previous focusable element outside the editor (for "Esc then Tab"). */
function leaveEditor(container: HTMLElement, back: boolean) {
  const all = Array.from(
    document.querySelectorAll<HTMLElement>('a[href], button:not([disabled]), input:not([disabled]), textarea:not([disabled]), select, [tabindex]:not([tabindex="-1"])')
  ).filter((el) => !container.contains(el) && el.offsetParent !== null);
  const after = all.filter((el) => container.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING);
  const before = all.filter((el) => container.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_PRECEDING);
  (back ? before.at(-1) : after[0])?.focus();
}

export type CodeEditorProps = {
  value: string;
  onChange?: (v: string) => void;
  readOnly?: boolean;
  /** 1-based line to highlight as an error */
  errorLine?: number;
  onRun?: () => void;
  fontSize?: number;
  minHeight?: number;
  maxHeight?: number;
  ariaLabel: string;
};

export function CodeEditor({
  value,
  onChange,
  readOnly = false,
  errorLine,
  onRun,
  fontSize = 14,
  minHeight = 160,
  maxHeight = 480,
  ariaLabel,
}: CodeEditorProps) {
  const editorRef = useRef<Editor | null>(null);
  const monacoRef = useRef<Monaco | null>(null);
  const decorations = useRef<ReturnType<Editor["createDecorationsCollection"]> | null>(null);
  const wrapRef = useRef<HTMLDivElement>(null);
  const runRef = useRef(onRun);
  const [mounted, setMounted] = useState(false);
  const [height, setHeight] = useState(() =>
    Math.min(maxHeight, Math.max(minHeight, value.split("\n").length * fontSize * LINE_HEIGHT + 24))
  );

  useEffect(() => {
    runRef.current = onRun;
  }, [onRun]);

  // error line decoration
  useEffect(() => {
    const editor = editorRef.current;
    const monaco = monacoRef.current;
    if (!mounted || !editor || !monaco) return;
    decorations.current?.clear();
    if (errorLine && errorLine <= editor.getModel()!.getLineCount()) {
      decorations.current = editor.createDecorationsCollection([
        {
          range: new monaco.Range(errorLine, 1, errorLine, 1),
          options: { isWholeLine: true, className: "pl-error-line", linesDecorationsClassName: "pl-error-gutter" },
        },
      ]);
      editor.revealLineInCenterIfOutsideViewport(errorLine);
    }
  }, [errorLine, mounted]);

  const onMount: OnMount = (editor, monaco) => {
    editorRef.current = editor;
    monacoRef.current = monaco;
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => runRef.current?.());
    let escaped = false;
    editor.onKeyDown((e) => {
      if (e.keyCode === monaco.KeyCode.Escape) {
        escaped = true;
        return;
      }
      if (e.keyCode === monaco.KeyCode.Tab && escaped && wrapRef.current) {
        e.preventDefault();
        e.stopPropagation();
        leaveEditor(wrapRef.current, e.shiftKey);
      }
      escaped = false;
    });
    editor.onDidContentSizeChange(() => {
      setHeight(Math.min(maxHeight, Math.max(minHeight, editor.getContentHeight())));
    });
    setMounted(true);
  };

  const fontFamily =
    typeof window === "undefined"
      ? "monospace"
      : `${getComputedStyle(document.body).getPropertyValue("--font-jetbrains").trim() || "monospace"}, monospace`;

  return (
    <div ref={wrapRef} className="relative w-full bg-code-bg" style={{ height }}>
      <Monaco
        height={height}
        language="python"
        theme="pylearn-dark"
        value={value}
        beforeMount={defineTheme}
        onMount={onMount}
        onChange={(v) => onChange?.(v ?? "")}
        loading={<EditorSkeleton height={height} />}
        options={{
          readOnly,
          domReadOnly: readOnly,
          ariaLabel: `${ariaLabel}. Press Escape then Tab to leave the editor.`,
          fontSize,
          fontFamily,
          lineHeight: Math.round(fontSize * LINE_HEIGHT),
          minimap: { enabled: false },
          lineNumbers: "on",
          wordWrap: "on",
          scrollBeyondLastLine: false,
          automaticLayout: true,
          tabSize: 4,
          insertSpaces: true,
          padding: { top: 12, bottom: 12 },
          renderLineHighlight: readOnly ? "none" : "line",
          scrollbar: { alwaysConsumeMouseWheel: false },
          fixedOverflowWidgets: true,
        }}
      />
    </div>
  );
}
