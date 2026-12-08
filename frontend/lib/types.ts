/** Wire shapes mirroring app/schemas.py (the FastAPI backend). */

export interface Citation {
  chunk_id: string;
  source: string;
  text: string;
  score: number;
}

export interface Tokens {
  model?: string;
  input_tokens?: number;
  output_tokens?: number;
  total_tokens?: number;
}

export interface QueryResponse {
  answer: string;
  citations: Citation[];
  tokens: Tokens;
  latency_ms: number;
}

export interface Message {
  id: string;
  role: "user" | "assistant";
  question?: string;
  data?: QueryResponse;
  error?: string;
}