"use client";

import { useState } from "react";
import { Send } from "lucide-react";

interface ChatInputProps {
  onSend: (question: string) => void;
  loading: boolean;
}

export default function ChatInput({
  onSend,
  loading,
}: ChatInputProps) {
  const [question, setQuestion] =
    useState("");

  function handleSend() {
    const trimmedQuestion =
      question.trim();

    if (!trimmedQuestion || loading) {
      return;
    }

    onSend(trimmedQuestion);
    setQuestion("");
  }

  return (
    <div className="flex items-end gap-2 rounded-md border border-zinc-300 bg-white p-2 shadow-sm">
      <textarea
        value={question}
        onChange={(event) =>
          setQuestion(event.target.value)
        }
        onKeyDown={(event) => {
          if (
            event.key === "Enter" &&
            !event.shiftKey
          ) {
            event.preventDefault();
            handleSend();
          }
        }}
        placeholder="Ask about your documents..."
        rows={1}
        className="max-h-40 min-h-11 flex-1 resize-none border-0 bg-transparent px-2 py-3 text-sm text-zinc-950 outline-none placeholder:text-zinc-400"
      />

      <button
        onClick={handleSend}
        disabled={loading || !question.trim()}
        aria-label="Send message"
        className="flex size-10 shrink-0 items-center justify-center rounded-md bg-zinc-950 text-white disabled:cursor-not-allowed disabled:bg-zinc-300"
      >
        <Send size={17} />
      </button>
    </div>
  );
}
