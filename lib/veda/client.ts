"use client";

import { useMemo, useSyncExternalStore } from "react";
import { subscribeStore } from "@/lib/localStore";
import type { ChatMessage, VedaAction } from "./types";

/** A request from anywhere on a topic page (code runner, practice, coding) to the Veda sheet. */
export type VedaAsk = {
  action: VedaAction;
  /** what the student "says" (shown as their bubble and sent as the message) */
  text: string;
  code?: string;
  error?: string;
  problemId?: string;
  /** use a different topic for the prompt context (starter prompts on /veda) */
  topic?: { unit: number; slug: string };
};

const ASK_EVENT = "pylearn:ask-veda";

export function askVeda(ask: VedaAsk) {
  window.dispatchEvent(new CustomEvent<VedaAsk>(ASK_EVENT, { detail: ask }));
}

export function onAskVeda(handler: (ask: VedaAsk) => void) {
  const listener = (e: Event) => handler((e as CustomEvent<VedaAsk>).detail);
  window.addEventListener(ASK_EVENT, listener);
  return () => window.removeEventListener(ASK_EVENT, listener);
}

/** "1/looping" for a topic chat, "general" otherwise. */
export const chatScope = (topic: { unit: number; slug: string } | null) => (topic ? `${topic.unit}/${topic.slug}` : "general");
export const chatKey = (email: string, scope: string) => `pylearn:${email}:veda:${scope}`;
export const MAX_STORED = 50;

export const isChat = (v: unknown): v is ChatMessage[] =>
  Array.isArray(v) &&
  v.every((m) => m && typeof m === "object" && (m.role === "user" || m.role === "assistant") && typeof m.content === "string" && typeof m.id === "string");

/** Scopes this user has chatted in (for the /veda left rail). */
export function useChatScopes(email: string): string[] | null {
  const prefix = `pylearn:${email}:veda:`;
  const snapshot = useSyncExternalStore(
    subscribeStore,
    () => {
      try {
        const keys: string[] = [];
        for (let i = 0; i < window.localStorage.length; i++) {
          const k = window.localStorage.key(i);
          if (k?.startsWith(prefix) && window.localStorage.getItem(k) !== "[]") keys.push(k.slice(prefix.length));
        }
        return keys.sort().join("|");
      } catch {
        return "";
      }
    },
    () => null
  );
  return useMemo(() => (snapshot === null ? null : snapshot ? snapshot.split("|") : []), [snapshot]);
}

/** Run in Playground: /playground?code=<base64 of the UTF-8 code> */
export function playgroundHref(code: string) {
  const bytes = new TextEncoder().encode(code);
  let bin = "";
  bytes.forEach((b) => (bin += String.fromCharCode(b)));
  return `/playground?code=${encodeURIComponent(btoa(bin))}`;
}

export function decodePlaygroundCode(param: string | null): string | null {
  if (!param) return null;
  try {
    const bin = atob(param);
    return new TextDecoder().decode(Uint8Array.from(bin, (c) => c.charCodeAt(0)));
  } catch {
    return null;
  }
}
