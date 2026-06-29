import ReactMarkdown from "react-markdown";

import SourceCard from "./SourceCard";

interface Props {
  message: {
    role: "user" | "assistant";
    content: string;
    response?: {
      type?: string;
      answer?: string;
      error?: string;
      citations?: Array<{
        source: string;
        page: number;
        section?: string;
      }>;
      result?: Record<string, unknown>;
    };
  };
}

export default function ChatMessage({
  message,
}: Props) {

  if (message.role === "user") {

    return (

      <div className="mb-4 flex justify-end">

        <div className="max-w-[80%] rounded-md bg-zinc-950 px-4 py-3 text-sm leading-6 text-white">

          {message.content}

        </div>

      </div>

    );
  }

  const response =
    message.response;

  const result =
    response?.result || {};

  const value = (
    key: string
  ) => String(result[key] || "");

  if (!response) {

    return (

      <div className="mb-6 max-w-3xl text-sm leading-7 text-zinc-900">
        <ReactMarkdown>
          {message.content}
        </ReactMarkdown>
      </div>

    );
  }

  return (

    <div className="mb-6">

      <div className="rounded-md border border-zinc-200 bg-white p-5">

        {response?.type === "error" && (

          <p className="text-sm text-red-700">
            {response.answer ||
              response.error ||
              message.content}
          </p>

        )}

        {/* RAG */}

        {response?.type === "rag" && (

          <>

            <h3 className="font-bold text-black mb-2">
              Answer
            </h3>

            <div className="mb-4 text-sm leading-7 text-zinc-900">
              <ReactMarkdown>
                {response.answer || message.content}
              </ReactMarkdown>
            </div>

            <h3 className="font-bold text-black mb-2">
              Sources
            </h3>

            {response.citations?.map(
              (
                citation,
                index: number
              ) => (

                <SourceCard
                  key={index}
                  source={citation.source}
                  page={citation.page}
                  section={citation.section}
                />

              )
            )}

          </>

        )}

        {/* ANALYTICS */}

        {response?.type === "analytics" && (

          <div className="grid grid-cols-2 gap-4">

            <div className="border rounded p-4">
              <p className="text-black">
                Documents
              </p>
              <p className="text-2xl font-bold text-black">
                {value("total_documents")}
              </p>
            </div>

            <div className="border rounded p-4">
              <p className="text-black">
                Chunks
              </p>
              <p className="text-2xl font-bold text-black">
                {value("total_chunks")}
              </p>
            </div>

            <div className="border rounded p-4">
              <p className="text-black">
                Sessions
              </p>
              <p className="text-2xl font-bold text-black">
                {value("total_sessions")}
              </p>
            </div>

            <div className="border rounded p-4">
              <p className="text-black">
                Queries
              </p>
              <p className="text-2xl font-bold text-black">
                {value("total_queries")}
              </p>
            </div>

          </div>

        )}

        {/* CROSS DOCUMENT */}

        {response?.type === "cross_document" && (

          <>

            <h3 className="font-bold text-black text-xl mb-4">
              Cross Document Analysis
            </h3>

            <div className="prose max-w-none text-black">

              <ReactMarkdown>
                {response.answer}
              </ReactMarkdown>

            </div>

          </>

        )}

        {/* COMPARISON */}

        {response?.type === "comparison" && (

          <div>

            <h3 className="font-bold text-black text-xl mb-4">
              Document Comparison
            </h3>

            <div className="mb-5">

              <h4 className="font-semibold text-black mb-2">
                Document 1 Topics
              </h4>

              <ul className="list-disc pl-6 text-black">

                {(result.document_1_topics as string[] | undefined)?.map(
                  (
                    item: string,
                    index: number
                  ) => (

                    <li key={index}>
                      {item}
                    </li>

                  )
                )}

              </ul>

            </div>

            <div className="mb-5">

              <h4 className="font-semibold text-black mb-2">
                Document 2 Topics
              </h4>

              <ul className="list-disc pl-6 text-black">

                {(result.document_2_topics as string[] | undefined)?.map(
                  (
                    item: string,
                    index: number
                  ) => (

                    <li key={index}>
                      {item}
                    </li>

                  )
                )}

              </ul>

            </div>

            <div className="mb-5">

              <h4 className="font-semibold text-black mb-2">
                Common Topics
              </h4>

              <ul className="list-disc pl-6 text-black">

                {(result.common_topics as string[] | undefined)?.map(
                  (
                    item: string,
                    index: number
                  ) => (

                    <li key={index}>
                      {item}
                    </li>

                  )
                )}

              </ul>

            </div>

            <div className="mb-5">

              <h4 className="font-semibold text-black mb-2">
                Key Differences
              </h4>

              <ul className="list-disc pl-6 text-black">

                {(result.differences as string[] | undefined)?.map(
                  (
                    item: string,
                    index: number
                  ) => (

                    <li key={index}>
                      {item}
                    </li>

                  )
                )}

              </ul>

            </div>

            <div className="mb-5">

              <h4 className="font-semibold text-black mb-2">
                Important Numbers
              </h4>

              <ul className="list-disc pl-6 text-black">

                {(result.important_numbers as string[] | undefined)?.map(
                  (
                    item: string,
                    index: number
                  ) => (

                    <li key={index}>
                      {item}
                    </li>

                  )
                )}

              </ul>

            </div>

            <div>

              <h4 className="font-semibold text-black mb-2">
                Summary
              </h4>

              <p className="text-black">
                {value("summary")}
              </p>

            </div>

          </div>

        )}

        {/* INSIGHTS */}

        {response?.type === "insights" && (

          <div>

            <h3 className="font-bold text-black text-xl mb-4">
              Document Insights
            </h3>

            <div className="mb-5">

              <h4 className="font-semibold text-black mb-2">
                Executive Summary
              </h4>

              <p className="text-black">
                {value("executive_summary")}
              </p>

            </div>

            <div className="mb-5">

              <h4 className="font-semibold text-black mb-2">
                Key Topics
              </h4>

              <ul className="list-disc pl-6 text-black">

                {(result.key_topics as string[] | undefined)?.map(
                  (
                    topic: string,
                    index: number
                  ) => (

                    <li key={index}>
                      {topic}
                    </li>

                  )
                )}

              </ul>

            </div>

            <div className="mb-5">

              <h4 className="font-semibold text-black mb-2">
                Important Numbers
              </h4>

              <ul className="list-disc pl-6 text-black">

                {(result.important_numbers as string[] | undefined)?.map(
                  (
                    item: string,
                    index: number
                  ) => (

                    <li key={index}>
                      {item}
                    </li>

                  )
                )}

              </ul>

            </div>

            <div>

              <h4 className="font-semibold text-black mb-2">
                Suggested Questions
              </h4>

              <ul className="list-disc pl-6 text-black">

                {(result.suggested_questions as string[] | undefined)?.map(
                  (
                    item: string,
                    index: number
                  ) => (

                    <li key={index}>
                      {item}
                    </li>

                  )
                )}

              </ul>

            </div>

          </div>

        )}

        {!response?.type && (

          <div className="text-sm leading-7 text-zinc-900">
            <ReactMarkdown>
              {response.answer ||
                response.error ||
                message.content}
            </ReactMarkdown>
          </div>

        )}

      </div>

    </div>

  );
}
