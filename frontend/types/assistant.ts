export interface AssistantResponse {
  type?: string;
  answer?: string;
  error?: string;
  session_id?: number;
  citations?: Array<{
    source: string;
    page: number;
    section?: string;
  }>;
  result?: Record<string, unknown>;
}

export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
  response?: AssistantResponse;
}
