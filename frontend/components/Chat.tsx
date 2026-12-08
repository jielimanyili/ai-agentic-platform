"use client";

import { useEffect, useRef, useState } from "react";
import type { FormEvent, KeyboardEvent } from "react";
import { queryApi } from "@/lib/api";
import type { Message } from "@/lib/types";
import { AnswerCard } from "./AnswerCard";

const SUGGESTIONS = [
  "What are California's data-breach notification requirements?",
  "What is the minimum wage in New York?",
  "Which states require paid family and medical leave?",
  "What are the money-transmitter licensing requirements in Texas?",
];

function makeId(): string {
  return `${Date.now()}-${Math.random().toString(36).slice(2, 9)}`;
}

export function Chat() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  async function submit(question: string): Promise<void> {
    const q = question.trim();
    if (!q || loading) return;
    setInput("");
    setMessages((prev) => [...prev, { id: makeId(), role: "user", question: q }]);
    setLoading(true);
    try {
      const data = await queryApi(q);
      setMessages((prev) => [...prev, { id: makeId(), role: "assistant", data }]);
    } catch (err) {
      const message = err instanceof Error ? err.message : "Unexpected error";
      setMessages((prev) => [
        ...prev,
        { id: makeId(), role: "assistant", error: message },
      ]);
    } finally {
      setLoading(false);
    }
  }

  function onSubmit(e: FormEvent<HTMLFormElement>): void {
    e.preventDefault();
    void submit(input);
  }

  function onKeyDown(e: KeyboardEvent<HTMLTextAreaElement>): void {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      void submit(input);
    }
  }

  return (
    <div className="flex min-h-0 flex-1 flex-col">
      <div className="flex-1 overflow-y-auto px-4 py-6 sm:px-6">
        {messages.length === 0 ? (
          <div className="mx-auto flex h-full w-full max-w-3xl flex-col items-center justify-center gap-4 text-center">
            <h2 className="text-xl font-semibold tracking-tight">
              Ask a state-compliance question
            </h2>
            <p className="max-w-md text-sm text-muted-foreground">
              Answers are grounded in the retrieved source chunks — with citations and
              per-call token &amp; latency telemetry.
            </p>
            <div className="mt-2 flex flex-wrap justify-center gap-2">
              {SUGGESTIONS.map((s) => (
                <button
                  key={s}
                  type="button"
                  onClick={() => void submit(s)}
                  className="rounded-full border border-border bg-surface px-3 py-1.5 text-sm text-muted-foreground transition-colors hover:bg-muted hover:text-foreground"
                >
                  {s}
                </button>
              ))}
            </div>
          </div>
        ) : (
          <div className="mx-auto flex w-full max-w-3xl flex-col gap-4">
            {messages.map((m) => {
              if (m.role === "user") {
                return (
                  <div key={m.id} className="flex justify-end">
                    <div className="max-w-[85%] rounded-2xl rounded-br-sm bg-accent px-4 py-2.5 text-[15px] leading-relaxed text-accent-foreground">
                      {m.question}
                    </div>
                  </div>
                );
              }
              if (m.error) {
                return (
                  <div
                    key={m.id}
                    role="alert"
                    className="rounded-xl border border-destructive/40 bg-destructive/10 px-4 py-3 text-sm text-destructive"
                  >
                    {m.error}
                  </div>
                );
              }
              if (m.data) {
                return <AnswerCard key={m.id} data={m.data} />;
              }
              return null;
            })}
            {loading && (
              <div
                className="flex items-center gap-2 text-sm text-muted-foreground"
                aria-live="polite"
              >
                <span className="h-2 w-2 animate-pulse rounded-full bg-accent" />
                Retrieving &amp; generating…
              </div>
            )}
            <div ref={bottomRef} />
          </div>
        )}
      </div>

      <form onSubmit={onSubmit} className="border-t border-border bg-background">
        <div className="mx-auto flex w-full max-w-3xl items-end gap-2 px-4 py-4 sm:px-6">
          <label htmlFor="question" className="sr-only">
            Compliance question
          </label>
          <textarea
            id="question"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={onKeyDown}
            rows={1}
            placeholder="Ask a compliance question… (Enter to send · Shift+Enter for a new line)"
            className="min-h-[46px] flex-1 resize-none rounded-xl border border-border bg-surface px-3.5 py-2.5 text-[15px] text-foreground placeholder:text-muted-foreground"
          />
          <button
            type="submit"
            disabled={loading || !input.trim()}
            className="inline-flex h-11 shrink-0 items-center justify-center rounded-xl bg-accent px-4 text-sm font-medium text-accent-foreground transition-opacity hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? "…" : "Send"}
          </button>
        </div>
        <p className="pb-3 text-center text-xs text-muted-foreground">
          Demo — seed corpus only, not legal advice.
        </p>
      </form>
    </div>
  );
}
