import { MarkdownAsync } from "react-markdown";
import remarkGfm from "remark-gfm";
import rehypeShikiFromHighlighter from "@shikijs/rehype/core";
import { getHighlighter, highlightPython } from "@/lib/content/highlight";
import { cn } from "@/lib/utils";

/** Server-rendered markdown (react-markdown + GFM, code blocks highlighted by Shiki at build time). */
export async function Markdown({ children, className }: { children: string; className?: string }) {
  const highlighter = await getHighlighter();
  return (
    <div className={cn("prose-pl", className)}>
      <MarkdownAsync
        remarkPlugins={[remarkGfm]}
        rehypePlugins={[[rehypeShikiFromHighlighter, highlighter, { theme: "pylearn-css-vars", defaultLanguage: "python", fallbackLanguage: "text" }]]}
      >
        {children}
      </MarkdownAsync>
    </div>
  );
}

/** A highlighted, read-only Python block (syntax boxes, practice code). */
export async function CodeBlock({ code, className, label }: { code: string; className?: string; label?: string }) {
  const html = await highlightPython(code);
  return (
    <div
      className={cn("code-block", className)}
      aria-label={label}
      role={label ? "region" : undefined}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
}
