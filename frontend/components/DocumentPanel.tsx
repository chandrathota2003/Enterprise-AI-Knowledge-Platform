"use client";

import {
  FileText,
  Trash2,
  Upload,
} from "lucide-react";
import { useEffect, useRef, useState } from "react";

import api from "../services/api";

interface DocumentItem {
  id: number;
  filename: string;
  chunk_count: number;
  status: string;
  uploaded_at: string;
}

export default function DocumentPanel() {
  const [documents, setDocuments] =
    useState<DocumentItem[]>([]);
  const [loading, setLoading] =
    useState(false);
  const [uploading, setUploading] =
    useState(false);
  const [error, setError] =
    useState("");

  const fileInputRef =
    useRef<HTMLInputElement | null>(null);

  useEffect(() => {
    fetchDocuments();
  }, []);

  async function fetchDocuments() {
    try {
      setLoading(true);
      setError("");

      const response =
        await api.get("/documents");

      setDocuments(response.data || []);
    } catch (requestError) {
      console.error(requestError);
      setError("Could not load documents.");
    } finally {
      setLoading(false);
    }
  }

  async function handleUpload(
    event: React.ChangeEvent<HTMLInputElement>
  ) {
    const files = event.target.files;

    if (!files || files.length === 0) {
      return;
    }

    const formData = new FormData();

    Array.from(files).forEach((file) => {
      formData.append("files", file);
    });

    try {
      setUploading(true);
      setError("");

      await api.post(
        "/upload",
        formData,
        {
          headers: {
            "Content-Type":
              "multipart/form-data",
          },
        }
      );

      await fetchDocuments();
    } catch (requestError) {
      console.error(requestError);
      setError("Upload failed.");
    } finally {
      setUploading(false);

      if (fileInputRef.current) {
        fileInputRef.current.value = "";
      }
    }
  }

  async function handleDelete(
    documentId: number
  ) {
    const confirmed = window.confirm(
      "Remove this document from the knowledge base?"
    );

    if (!confirmed) {
      return;
    }

    try {
      setError("");

      await api.delete(
        `/documents/${documentId}`
      );

      await fetchDocuments();
    } catch (requestError) {
      console.error(requestError);
      setError("Delete failed.");
    }
  }

  return (
    <aside className="hidden h-screen w-80 shrink-0 flex-col border-l border-zinc-200 bg-zinc-50 xl:flex">
      <div className="border-b border-zinc-200 p-4">
        <div className="flex items-center justify-between gap-3">
          <div>
            <h2 className="text-sm font-semibold text-zinc-950">
              Documents
            </h2>
            <p className="mt-1 text-xs text-zinc-500">
              PDFs available to the assistant
            </p>
          </div>

          <button
            onClick={() =>
              fileInputRef.current?.click()
            }
            disabled={uploading}
            className="flex size-9 items-center justify-center rounded-md bg-zinc-950 text-white disabled:bg-zinc-300"
            aria-label="Upload PDFs"
            title="Upload PDFs"
          >
            <Upload size={16} />
          </button>
        </div>

        <input
          ref={fileInputRef}
          type="file"
          multiple
          accept=".pdf"
          className="hidden"
          onChange={handleUpload}
        />

        {uploading && (
          <p className="mt-3 text-xs text-zinc-500">
            Uploading and indexing...
          </p>
        )}

        {error && (
          <p className="mt-3 text-xs text-red-600">
            {error}
          </p>
        )}
      </div>

      <div className="flex-1 overflow-y-auto p-3">
        {loading && (
          <p className="px-2 py-3 text-sm text-zinc-500">
            Loading documents...
          </p>
        )}

        {!loading && documents.length === 0 && (
          <div className="rounded-md border border-dashed border-zinc-300 p-4 text-sm text-zinc-500">
            Upload a PDF to start asking questions from your own documents.
          </div>
        )}

        <div className="space-y-2">
          {documents.map((document) => (
            <div
              key={document.id}
              className="rounded-md border border-zinc-200 bg-white p-3"
            >
              <div className="flex items-start gap-3">
                <FileText
                  size={18}
                  className="mt-0.5 shrink-0 text-zinc-500"
                />

                <div className="min-w-0 flex-1">
                  <p className="truncate text-sm font-medium text-zinc-950">
                    {document.filename}
                  </p>
                  <p className="mt-1 text-xs text-zinc-500">
                    {document.chunk_count} chunks · {document.status}
                  </p>
                </div>

                <button
                  onClick={() =>
                    handleDelete(document.id)
                  }
                  className="flex size-8 shrink-0 items-center justify-center rounded-md text-zinc-500 hover:bg-red-50 hover:text-red-600"
                  aria-label={`Delete ${document.filename}`}
                  title="Remove document"
                >
                  <Trash2 size={15} />
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </aside>
  );
}
