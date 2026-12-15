import { cn } from "@/lib/utils";
import type { Preview } from "@/lib/content/schema";

/**
 * An HTML/CSS mock of a Tkinter window. Browsers can't open a Tk window, so learners see roughly what
 * their code draws. Colours mimic the native Tk look (.tk-* in globals.css), not the PyLearn theme.
 */
export function TkinterPreview({ preview }: { preview: Preview }) {
  const rows = Math.max(1, ...preview.widgets.map((w) => w.row + 1));
  const cols = Math.max(1, ...preview.widgets.map((w) => w.col + (w.colspan ?? 1)));
  return (
    <figure className="w-full overflow-x-auto">
      <div
        className="tk-window mx-auto overflow-hidden rounded-md border-2 border-outline shadow-hard-sm"
        style={{ width: preview.width, maxWidth: "100%" }}
        role="img"
        aria-label={`Window preview: "${preview.title}" with ${preview.widgets.map((w) => `${w.type} ${w.text}`.trim()).join(", ")}`}
      >
        <div className="tk-titlebar flex h-8 items-center justify-between px-3 text-xs">
          <span className="truncate font-sans">{preview.title}</span>
          <span className="flex gap-3" aria-hidden="true">
            <span>—</span>
            <span>☐</span>
            <span>✕</span>
          </span>
        </div>
        <div
          className="grid gap-2 p-3 font-sans text-sm"
          style={{
            minHeight: preview.height,
            gridTemplateColumns: `repeat(${cols}, minmax(0, auto))`,
            gridTemplateRows: `repeat(${rows}, auto)`,
            alignContent: "start",
            justifyContent: "start",
          }}
        >
          {preview.widgets.map((w, i) => (
            <div
              key={i}
              style={{ gridRow: w.row + 1, gridColumn: `${w.col + 1} / span ${w.colspan ?? 1}` }}
              className={cn(
                "flex items-center",
                w.type === "button" && "tk-button justify-center px-3 py-1",
                w.type === "entry" && "tk-entry min-w-36 px-1.5 py-1",
                w.type === "frame" && "tk-frame min-h-10 p-2",
                w.type === "label" && "px-1 py-1"
              )}
            >
              {w.text}
            </div>
          ))}
        </div>
      </div>
      <figcaption className="mt-2 text-center text-xs text-muted-foreground">Window preview (approximate)</figcaption>
    </figure>
  );
}
