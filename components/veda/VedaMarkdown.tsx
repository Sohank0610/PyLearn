"use client";

import { isValidElement, memo, useEffect, useState, type ReactElement, type ReactNode } from "react";
import Markdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";
import Link from "next/link";
import { Copy, Play } from "lucide-react";
import { toast } from "sonner";
import type { HighlighterCore } from "shiki/core";
import { playgroundHref } from "@/lib/veda/client";
import { Button } from "@/components/ui/button";

/**
 * Markdown for Veda's replies, rendered in the browser (replies arrive as a stream).
 * Python code blocks are highlighted with Shiki (core + Python grammar + JS regex engine), loaded only
 * when the first code block appears, using the same CSS-variable theme as the server-rendered pages.
 */
let highlighter: Promise<HighlighterCore> | null = null;
function getHighlighter() {
  highlighter ??= Promise.all([import("shiki/core"), import("shiki/engine/javascript"), import("@shikijs/langs/python")]).then(
    ([core, engine, python]) =>
      core.createHighlighterCore({
        themes: [core.createCssVariablesTheme({ name: "pylearn-css-vars", variablePrefix: "--shiki-", fontStyle: true })],
        langs: [python.default],
        engine: engine.createJavaScriptRegexEngine(),
      })
  );
  return highlighter;
}

const PY_LANGS = new Set(["python", "py", "python3", ""]);

function ChatCodeBlock({ code, lang }: { code: string; lang: string }) {
  const isPython = PY_LANGS.has(lang);
  const [html, setHtml] = useState<{ code: string; html: string } | null>(null);

  useEffect(() => {
    if (!isPython) return;
    let live = true;
    getHighlighter()
      .then((h) => {
        if (live) setHtml({ code, html: h.codeToHtml(code, { lang: "python", theme: "pylearn-css-vars" }) });
      })
      .catch(() => {
        /* plain text fallback */
      });
    return () => {
      live = false;
    };
  }, [code, isPython]);

  const copy = async () => {
    try {
      await navigator.clipboard.writeText(code);
      toast.success("Code copied");
    } catch {
      toast.error("Couldn't copy. Select the code and press Ctrl+C.");
    }
  };

  return (
    <div className="ink-2 not-prose my-2 overflow-hidden rounded-lg bg-code-bg">
      <div className="flex items-center gap-1.5 border-b-2 border-code-comment/40 px-2 py-1">
        <span className="mr-auto font-mono text-xs text-code-number">{lang || "python"}</span>
        <Button type="button" size="xs" variant="secondary" onClick={copy} aria-label="Copy code">
          <Copy aria-hidden="true" /> Copy
        </Button>
        {isPython ? (
          <Button asChild size="xs" variant="secondary">
            <Link href={playgroundHref(code)} target="_blank" rel="noreferrer" aria-label="Run this code in the Playground (opens a new tab)">
              <Play aria-hidden="true" /> Run in Playground
            </Link>
          </Button>
        ) : null}
      </div>
      {html && html.code === code ? (
        <div className="code-block" dangerouslySetInnerHTML={{ __html: html.html }} />
      ) : (
        <div className="code-block">
          <pre className="text-code-fg">
            <code>{code}</code>
          </pre>
        </div>
      )}
    </div>
  );
}

const textOf = (node: ReactNode): string => {
  if (typeof node === "string" || typeof node === "number") return String(node);
  if (Array.isArray(node)) return node.map(textOf).join("");
  if (isValidElement(node)) return textOf((node as ReactElement<{ children?: ReactNode }>).props.children);
  return "";
};

const components: Components = {
  pre({ children }) {
    const child = Array.isArray(children) ? children[0] : children;
    const className = isValidElement(child) ? ((child as ReactElement<{ className?: string }>).props.className ?? "") : "";
    const lang = /language-([\w+-]+)/.exec(className)?.[1]?.toLowerCase() ?? "";
    return <ChatCodeBlock code={textOf(children).replace(/\n$/, "")} lang={lang} />;
  },
  a({ href, children }) {
    const safe = href && /^(https?:|\/)/.test(href) ? href : undefined;
    return safe ? (
      <a href={safe} target={safe.startsWith("/") ? undefined : "_blank"} rel="noreferrer">
        {children}
      </a>
    ) : (
      <span>{children}</span>
    );
  },
  img() {
    return null; // no remote images from model output
  },
};

export const VedaMarkdown = memo(function VedaMarkdown({ text }: { text: string }) {
  return (
    <div className="prose-pl min-w-0 text-[0.95rem] break-words">
      <Markdown remarkPlugins={[remarkGfm]} components={components}>
        {text}
      </Markdown>
    </div>
  );
});
