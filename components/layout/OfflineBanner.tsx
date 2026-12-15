"use client";

import { useSyncExternalStore } from "react";
import { WifiOff } from "lucide-react";

function subscribe(cb: () => void) {
  window.addEventListener("online", cb);
  window.addEventListener("offline", cb);
  return () => {
    window.removeEventListener("online", cb);
    window.removeEventListener("offline", cb);
  };
}

/** Shown while the browser reports no network. Code you already loaded keeps running (Pyodide is local). */
export function OfflineBanner() {
  const online = useSyncExternalStore(subscribe, () => navigator.onLine, () => true);
  if (online) return null;
  return (
    <div role="status" className="fixed inset-x-0 top-0 z-[60] flex items-center justify-center gap-2 border-b-3 border-outline bg-warning-soft px-4 py-2 text-sm font-bold">
      <WifiOff className="size-4" aria-hidden="true" /> You&apos;re offline. Your progress is saved on this device; Veda and new pages need a connection.
    </div>
  );
}
