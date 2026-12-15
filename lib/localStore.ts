"use client";

import { useCallback, useSyncExternalStore } from "react";

/**
 * Tiny typed localStorage store shared by progress, settings and interview history.
 * - The server snapshot is `null`, so pages render skeletons first and never mismatch during hydration.
 * - Same-tab writes notify through a custom event; other tabs through the native `storage` event.
 * - Corrupt or missing values fall back to `fallback()`.
 */
const EVENT = "pylearn:store";
const cache = new Map<string, { raw: string | null; value: unknown }>();

export function subscribeStore(onChange: () => void) {
  window.addEventListener("storage", onChange);
  window.addEventListener(EVENT, onChange);
  return () => {
    window.removeEventListener("storage", onChange);
    window.removeEventListener(EVENT, onChange);
  };
}

export function readStore<T>(key: string, fallback: () => T, validate: (v: unknown) => v is T): T {
  let raw: string | null = null;
  try {
    raw = window.localStorage.getItem(key);
  } catch {
    raw = null; // private mode / blocked storage
  }
  const hit = cache.get(key);
  if (hit && hit.raw === raw) return hit.value as T;
  let value: T = fallback();
  if (raw) {
    try {
      const parsed: unknown = JSON.parse(raw);
      if (validate(parsed)) value = parsed;
    } catch {
      /* corrupt JSON -> fallback */
    }
  }
  cache.set(key, { raw, value });
  return value;
}

export function writeStore<T>(key: string, value: T) {
  try {
    window.localStorage.setItem(key, JSON.stringify(value));
  } catch {
    /* quota or blocked storage: keep going without persistence */
  }
  window.dispatchEvent(new Event(EVENT));
}

export function removeStore(key: string) {
  try {
    window.localStorage.removeItem(key);
  } catch {
    /* ignore */
  }
  window.dispatchEvent(new Event(EVENT));
}

/** Returns `null` until the client has hydrated, then the stored value. */
export function useStore<T>(key: string | null, fallback: () => T, validate: (v: unknown) => v is T): T | null {
  const getSnapshot = useCallback(() => (key ? readStore(key, fallback, validate) : null), [key, fallback, validate]);
  return useSyncExternalStore(subscribeStore, getSnapshot, () => null);
}

export const storeKey = (email: string, name: "progress" | "settings" | "interviews") => `pylearn:${email}:${name}`;
