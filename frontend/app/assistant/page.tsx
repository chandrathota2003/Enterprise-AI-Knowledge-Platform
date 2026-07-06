"use client";

import { useEffect, useRef, useState } from "react";

import ChatInput from "../../components/ChatInput";
import ChatMessage from "../../components/ChatMessage";
import DocumentPanel from "../../components/DocumentPanel";
import Sidebar, {
  ChatSession,
} from "../../components/Sidebar";
import api from "../../services/api";
import { ChatMessage as Message } from "../../types/assistant";

export default function AssistantPage() {
  const [messages, setMessages] =
    useState<Message[]>([]);

  const [sessions, setSessions] =
    useState<ChatSession[]>([]);

  const [sessionId, setSessionId] =
    useState<number | null>(() => {
      if (typeof window === "undefined") {
        return null;
      }

      const storedSessionId =
        window.localStorage.getItem(
          "assistant_session_id"
        );

      return storedSessionId
        ? Number(storedSessionId)
        : null;
    });

  const [loading, setLoading] =
    useState(false);

  const bottomRef =
    useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    fetchSessions();
  }, []);

  useEffect(() => {
    if (sessionId) {
      loadSession(sessionId);
    }
  }, [sessionId]);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  async function fetchSessions() {
    try {
      const response =
        await api.get(
          "/assistant/sessions"
        );

      setSessions(
        response.data.sessions || []
      );
    } catch (error) {
      console.error(error);
    }
  }

  async function loadSession(
    selectedSessionId: number
  ) {
    try {
      const response =
        await api.get(
          `/assistant/sessions/${selectedSessionId}`
        );

      setMessages(
        response.data.messages || []
      );
    } catch (error) {
      console.error(error);
    }
  }

  function handleNewChat() {
    setSessionId(null);
    setMessages([]);
    window.localStorage.removeItem(
      "assistant_session_id"
    );
  }

  function handleSelectSession(
    selectedSessionId: number
  ) {
    setSessionId(selectedSessionId);
    window.localStorage.setItem(
      "assistant_session_id",
      String(selectedSessionId)
    );
  }

  async function handleSend(
    question: string
  ) {
    const userMessage: Message = {
      role: "user",
      content: question,
    };

    const nextMessages = [
      ...messages,
      userMessage,
    ];

    setMessages(nextMessages);

    try {
      setLoading(true);

      const response =
        await api.post(
          "/assistant",
          {
            question,
            session_id: sessionId,
            history: messages.map(
              (message) => ({
                role: message.role,
                content: message.content,
              })
            ),
          }
        );

      if (response.data.session_id) {
        setSessionId(
          response.data.session_id
        );

        window.localStorage.setItem(
          "assistant_session_id",
          String(response.data.session_id)
        );
      }

      const assistantMessage: Message = {
        role: "assistant",
        content:
          response.data.answer ||
          response.data.result?.summary ||
          response.data.result?.executive_summary ||
          response.data.error ||
          "",
        response: response.data,
      };

      setMessages([
        ...nextMessages,
        assistantMessage,
      ]);

      await fetchSessions();
    } catch (error) {
      console.error(error);

      setMessages([
        ...nextMessages,
        {
          role: "assistant",
          content:
            "Failed to retrieve response.",
          response: {
            type: "error",
            answer:
              "Failed to retrieve response.",
          },
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="flex h-screen bg-white text-zinc-950">
      <Sidebar
        sessions={sessions}
        activeSessionId={sessionId}
        onNewChat={handleNewChat}
        onSelectSession={handleSelectSession}
      />

      <main className="flex min-w-0 flex-1 flex-col">
        <header className="flex h-14 shrink-0 items-center border-b border-zinc-200 px-5">
          <h1 className="text-sm font-semibold">
            Enterprise AI
          </h1>
        </header>

        <section className="flex-1 overflow-y-auto">
          <div className="mx-auto flex min-h-full w-full max-w-3xl flex-col px-4 py-8">
            {messages.length === 0 && (
              <div className="flex flex-1 flex-col items-center justify-center text-center">
                <h2 className="text-3xl font-semibold tracking-normal">
                  How can I help with your documents?
                </h2>

                <div className="mt-8 grid w-full gap-3 sm:grid-cols-2">
                  {[
                    "How many annual leaves are employees entitled to?",
                    "Compare NovaTech_Leave_Expense_Policy.pdf and NovaTech_Travel_IT_Asset_Policy.pdf",
                    "Generate insights for sample.pdf",
                    "Which policy provides the most employee benefits?",
                  ].map((prompt) => (
                    <button
                      key={prompt}
                      onClick={() =>
                        handleSend(prompt)
                      }
                      className="min-h-20 rounded-md border border-zinc-200 p-4 text-left text-sm text-zinc-700 hover:bg-zinc-50"
                    >
                      {prompt}
                    </button>
                  ))}
                </div>
              </div>
            )}

            {messages.map(
              (message, index) => (
                <ChatMessage
                  key={index}
                  message={message}
                />
              )
            )}

            {loading && (
              <div className="mb-5 text-sm text-zinc-500">
                Thinking...
              </div>
            )}

            <div ref={bottomRef} />
          </div>
        </section>

        <div className="shrink-0 border-t border-zinc-200 bg-white px-4 py-4">
          <div className="mx-auto max-w-3xl">
            <ChatInput
              onSend={handleSend}
              loading={loading}
            />
          </div>
        </div>
      </main>

      <DocumentPanel />
    </div>
  );
}
