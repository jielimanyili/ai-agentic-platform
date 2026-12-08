import type { QueryResponse } from "@/lib/types";
import { CitationCard } from "./CitationCard";
import { MetricBadge } from "./MetricBadge";

export function AnswerCard({ data }: { data: QueryResponse }) {
  const t = data.tokens ?? {};
  const seconds = (data.latency_ms / 1000).toFixed(2);

  return (
    <article className="rounded-xl border border-border bg-surface p-4 sm:p-5">
      <h2 className="text-xs font-semibold uppercase tracking-wider text-muted-foreground">
        Answer
      </h2>
      <p className="mt-2 whitespace-pre-wrap text-[15px] leading-relaxed text-foreground">
        {data.answer}
      </p>

      {data.citations.length > 0 && (
        <section className="mt-4">
          <h3 className="text-xs font-semibold uppercase tracking-wider text-muted-foreground">
            Sources
          </h3>
          <ul className="mt-2 flex flex-col gap-2">
            {data.citations.map((c, i) => (
              <CitationCard key={`${c.chunk_id}-${i}`} citation={c} index={i} />
            ))}
          </ul>
        </section>
      )}

      <footer className="mt-4 flex flex-wrap items-center gap-2 border-t border-border pt-3">
        {t.model && <MetricBadge label="Model" value={String(t.model)} />}
        {typeof t.total_tokens === "number" && (
          <MetricBadge label="Tokens" value={`${t.total_tokens.toLocaleString()} total`} />
        )}
        {typeof t.input_tokens === "number" && typeof t.output_tokens === "number" && (
          <MetricBadge
            label="In / Out"
            value={`${t.input_tokens.toLocaleString()} / ${t.output_tokens.toLocaleString()}`}
          />
        )}
        <MetricBadge label="Latency" value={`${seconds}s`} />
      </footer>
    </article>
  );
}
