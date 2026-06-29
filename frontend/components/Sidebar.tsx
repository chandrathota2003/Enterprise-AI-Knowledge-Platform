"use client";

import {
  MessageSquare,
  Plus,
} from "lucide-react";

export interface ChatSession {
  id: number;
  title: string;
  created_at?: string;
  updated_at?: string;
}

interface SidebarProps {
  sessions?: ChatSession[];
  activeSessionId?: number | null;
  onNewChat?: () => void;
  onSelectSession?: (sessionId: number) => void;
}

export default function Sidebar({
  sessions,
  activeSessionId,
  onNewChat,
  onSelectSession,
}: SidebarProps) {
  const chatSessions = sessions || [];

  return (
    <aside className="flex h-screen w-72 shrink-0 flex-col border-r border-zinc-200 bg-zinc-950 text-white">
      <div className="border-b border-white/10 p-3">
        <button
          onClick={onNewChat || (() => {})}
          className="flex h-11 w-full items-center justify-center gap-2 rounded-md border border-white/15 px-3 text-sm font-medium hover:bg-white/10"
        >
          <Plus size={17} />
          New chat
        </button>
      </div>

      <div className="flex-1 overflow-y-auto px-2 py-3">
        <p className="px-2 pb-2 text-xs font-medium uppercase tracking-wide text-zinc-500">
          Chats
        </p>

        <div className="space-y-1">
          {chatSessions.map((session) => {
            const active =
              session.id === activeSessionId;

            return (
              <button
                key={session.id}
                onClick={() =>
                  onSelectSession?.(session.id)
                }
                className={[
                  "flex w-full items-center gap-2 rounded-md px-3 py-2 text-left text-sm",
                  active
                    ? "bg-white text-zinc-950"
                    : "text-zinc-300 hover:bg-white/10 hover:text-white",
                ].join(" ")}
              >
                <MessageSquare
                  size={16}
                  className="shrink-0"
                />
                <span className="truncate">
                  {session.title || "New chat"}
                </span>
              </button>
            );
          })}
        </div>

        {chatSessions.length === 0 && (
          <p className="px-3 py-4 text-sm text-zinc-500">
            No chats yet.
          </p>
        )}
      </div>
    </aside>
  );
}
