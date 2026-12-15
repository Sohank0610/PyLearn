"use client";

import { useCallback } from "react";
import { Download, FileDown, Monitor } from "lucide-react";
import type { Example } from "@/lib/content/schema";
import { CodeRunner } from "@/components/code/CodeRunner";
import { CodeEditor } from "@/components/code/CodeEditor";
import { Button } from "@/components/ui/button";
import { TkinterPreview } from "./TkinterPreview";
import { useTopic } from "./TopicContext";
import { InlineText } from "./InlineText";

function ExampleCard({ ex, index }: { ex: Example; index: number }) {
  const { unit, slug, fontSize, actions } = useTopic();
  const onRun = useCallback(
    (ok: boolean) => {
      if (ok) actions.recordExampleRun(unit, slug, ex.title);
    },
    [actions, unit, slug, ex.title]
  );
  return (
    <article className="space-y-3" aria-labelledby={`example-${index}`}>
      <h3 id={`example-${index}`} className="text-2xl">
        <span className="text-muted-foreground">{index + 1}.</span> {ex.title}
      </h3>
      <CodeRunner
        code={ex.code}
        title={ex.title}
        expectedOutput={ex.expectedOutput}
        runnable={ex.runnable}
        colab={ex.colab}
        image={ex.image}
        stdin={ex.stdin}
        fontSize={fontSize}
        onRun={onRun}
      />
      <div className="ink-2 rounded-xl bg-surface p-4">
        <p className="text-xs font-bold tracking-wide uppercase">What&apos;s happening</p>
        <p className="mt-1">
          <InlineText text={ex.explain} />
        </p>
      </div>
    </article>
  );
}

/** Unit IV: Tkinter can't run in a browser, so show the code, a window mock and how to run it locally. */
function TkinterExample({ ex, index, programFile }: { ex: Example; index: number; programFile?: string }) {
  const { fontSize } = useTopic();
  const fileName = programFile?.split("/").pop();
  return (
    <article className="space-y-3" aria-labelledby={`example-${index}`}>
      <h3 id={`example-${index}`} className="text-2xl">
        <span className="text-muted-foreground">{index + 1}.</span> {ex.title}
      </h3>
      <div className="grid gap-4 lg:grid-cols-2">
        <div className="ink min-w-0 overflow-hidden rounded-xl bg-card shadow-hard">
          <CodeEditor value={ex.code} readOnly ariaLabel={`${ex.title} code (read only)`} fontSize={fontSize} />
        </div>
        <div className="space-y-3">
          {ex.preview ? <TkinterPreview preview={ex.preview} /> : null}
          <div className="ink-2 rounded-xl bg-card p-4">
            <p className="flex items-center gap-2 font-bold">
              <Monitor className="size-4" aria-hidden="true" /> Run this on your PC
            </p>
            {fileName ? (
              <pre className="mt-2 overflow-x-auto rounded-md bg-code-bg p-2 font-mono text-sm text-code-fg">python {fileName}</pre>
            ) : null}
            <p className="mt-2 text-sm text-muted-foreground">Tkinter needs a desktop window, so browsers can&apos;t run it.</p>
            {programFile ? (
              <Button asChild variant="secondary" size="xs" className="mt-3">
                <a href={programFile} download={fileName}>
                  <Download aria-hidden="true" /> {fileName}
                </a>
              </Button>
            ) : null}
          </div>
        </div>
      </div>
      <div className="ink-2 rounded-xl bg-surface p-4">
        <p className="text-xs font-bold tracking-wide uppercase">What&apos;s happening</p>
        <p className="mt-1">
          <InlineText text={ex.explain} />
        </p>
      </div>
    </article>
  );
}

export function CodeTab({ examples, tkinter, programFile }: { examples: Example[]; tkinter: boolean; programFile?: string }) {
  const fileName = programFile?.split("/").pop();
  return (
    <div className="space-y-12">
      {programFile ? (
        <div className="ink-2 flex flex-wrap items-center justify-between gap-3 rounded-xl bg-surface p-3">
          <p className="text-sm">
            All {examples.length} examples are also in <code className="font-mono font-bold">{fileName}</code>, ready to run on your PC.
          </p>
          <Button asChild variant="secondary" size="xs">
            <a href={programFile} download={fileName}>
              <FileDown aria-hidden="true" /> Download .py
            </a>
          </Button>
        </div>
      ) : null}
      {examples.map((ex, i) =>
        tkinter ? (
          <TkinterExample key={ex.title} ex={ex} index={i} programFile={programFile} />
        ) : (
          <ExampleCard key={ex.title} ex={ex} index={i} />
        )
      )}
    </div>
  );
}
