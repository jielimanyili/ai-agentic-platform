import type { Citation } from "@/lib/types";

export function CitationCard({ citation, index }: { citation: Citation; index: number }) {
  const pct = Math.round(citation.score * 100);
  return (
    <li className="rounded-lg border border-border bg-muted p-3">
      <div className="flex items-center justify-between gap-3">
        <div className="flex min-w-0 items-center gap-2">
          <span
            aria-hidden="true"
            className="flex h-5 w-5 shrink-0 items-center justify-center rounded bg-accent font-mono text-[11px] font-semibold text-accent-foreground"
          >
            {index + 1}
          </span>
          <span className="truncate font-mono text-xs text-foreground">{citation.source}</span>
        </div>
        <span className="shrink-0 font-mono text-xs text-muted-foreground">
          relevance {citation.score.toFixed(2)}
        </span>
      </div>
      <div className="mt-2 h-1 w-full overflow-hidden rounded-full bg-border" aria-hidden="true">
        <div className="h-full rounded-full bg-accent" style={{ width: `${pct}%` }} />
      </div>
      <p className="mt-2 line-clamp-3 text-sm leading-relaxed text-muted-foreground">
        {citation.text}
      </p>
    </li>
  );
}
