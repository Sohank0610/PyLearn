"use client";

import { Suspense, useCallback, useEffect, useState } from "react";
import { usePathname, useRouter } from "next/navigation";
import { Sparkles } from "lucide-react";
import { onAskVeda, type VedaAsk } from "@/lib/veda/client";
import { Button } from "@/components/ui/button";
import { Sheet, SheetContent, SheetDescription, SheetHeader, SheetTitle } from "@/components/ui/sheet";
import { Tooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip";
import { useUser } from "@/components/auth/UserProvider";
import { VedaChat, type ChatTopic } from "./VedaChat";

/** Floating "Ask Veda" button + right-side sheet with the chat locked to the current topic. */
export function VedaFab({ topic }: { topic: ChatTopic | null }) {
  return (
    <Suspense fallback={null}>
      <Fab topic={topic} />
    </Suspense>
  );
}

function Fab({ topic }: { topic: ChatTopic | null }) {
  const user = useUser();
  const router = useRouter();
  const pathname = usePathname();
  const [open, setOpen] = useState(false);
  const [pending, setPending] = useState<VedaAsk | null>(null);
  const hidden = pathname === "/login" || pathname === "/veda" || pathname.startsWith("/veda/");

  const toLogin = useCallback(() => {
    router.push(`/login?next=${encodeURIComponent(window.location.pathname + window.location.search)}`);
  }, [router]);

  const openSheet = useCallback(
    (ask?: VedaAsk) => {
      if (!user) return toLogin();
      if (ask) setPending(ask);
      setOpen(true);
    },
    [toLogin, user]
  );

  // "Ask Veda" buttons in the code runner, practice and coding tabs
  useEffect(() => onAskVeda((ask) => openSheet(ask)), [openSheet]);

  // Ctrl/Cmd+K toggles the sheet
  useEffect(() => {
    if (hidden) return;
    const onKey = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && !e.altKey && e.key.toLowerCase() === "k") {
        e.preventDefault();
        if (!user) return toLogin();
        setOpen((o) => !o);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [hidden, toLogin, user]);

  if (hidden) return null;

  return (
    <>
      <Tooltip>
        <TooltipTrigger asChild>
          <Button
            type="button"
            variant="veda"
            size="lg"
            onClick={() => openSheet()}
            className="fixed right-4 bottom-20 z-30 rounded-full md:right-8 md:bottom-8"
            aria-label={topic ? `Ask Veda about ${topic.title}` : "Ask Veda"}
            aria-keyshortcuts="Control+K Meta+K"
            aria-haspopup="dialog"
          >
            <Sparkles aria-hidden="true" /> Ask Veda
          </Button>
        </TooltipTrigger>
        <TooltipContent>Ask Veda (Ctrl/Cmd+K)</TooltipContent>
      </Tooltip>
      {user ? (
        <Sheet open={open} onOpenChange={setOpen}>
          <SheetContent
            side="right"
            className="gap-0 border-l-3 border-outline p-0 data-[side=right]:w-full data-[side=right]:sm:max-w-[420px]"
          >
            <SheetHeader className="border-b-3 border-outline px-4 py-3 pr-12">
              <SheetTitle className="flex items-center gap-2 text-xl">
                <Sparkles className="size-5 text-veda" aria-hidden="true" /> Veda
              </SheetTitle>
              <SheetDescription className="text-xs">Your Python tutor. Hints before answers.</SheetDescription>
            </SheetHeader>
            <div className="min-h-0 flex-1">
              <VedaChat
                email={user.email}
                name={user.name}
                topic={topic}
                pending={pending}
                onPendingDone={() => setPending(null)}
                variant="sheet"
              />
            </div>
          </SheetContent>
        </Sheet>
      ) : null}
    </>
  );
}
