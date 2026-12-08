import { Chat } from "@/components/Chat";

export default function Home() {
  return (
    <div className="flex h-dvh flex-col">
      <header className="border-b border-border">
        <div className="mx-auto flex w-full max-w-3xl items-baseline justify-between gap-4 px-4 py-4 sm:px-6">
          <div>
            <h1 className="text-base font-semibold tracking-tight">
              AI Agentic Platform
            </h1>
            <p className="text-sm text-muted-foreground">
              Compliance RAG — grounded answers with citations &amp; observability
            </p>
          </div>
          <span className="hidden shrink-0 rounded-full border border-border px-2.5 py-1 font-mono text-xs text-muted-foreground sm:inline-block">
            RAG · gpt-4o-mini
          </span>
        </div>
      </header>
      <Chat />
    </div>
  );
}
