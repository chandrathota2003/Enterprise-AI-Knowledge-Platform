from collections import defaultdict

from backend.utils.chroma_manager import (
    collection,
    generate_embedding
)

from backend.services.llm_service import (
    client
)

from backend.config import settings


def retrieve_cross_document_context(
    question: str,
    n_results: int = 20
):
    """
    Retrieve a larger set of chunks
    for cross-document reasoning.
    """

    embedding = generate_embedding(
        question
    )

    results = collection.query(
        query_embeddings=[
            embedding
        ],
        n_results=n_results
    )

    chunks = []

    documents = results.get(
        "documents",
        [[]]
    )[0]

    metadatas = results.get(
        "metadatas",
        [[]]
    )[0]

    for doc, metadata in zip(
        documents,
        metadatas
    ):

        chunks.append(
            {
                "text": doc,
                "source": metadata.get(
                    "source",
                    "Unknown"
                ),
                "page": metadata.get(
                    "page",
                    "Unknown"
                ),
                "section": metadata.get(
                    "section",
                    "Unknown"
                )
            }
        )

    return chunks


def cross_document_analysis(
    question: str
):
    """
    Analyze information
    across multiple documents.
    """

    chunks = retrieve_cross_document_context(
        question,
        n_results=20
    )

    print("\n===== RETRIEVED CHUNKS =====")

    for chunk in chunks:

        print(
            f"{chunk['source']} | "
            f"Page {chunk['page']}"
        )

    grouped_docs = defaultdict(list)

    for chunk in chunks:

        grouped_docs[
            chunk["source"]
        ].append(
            chunk["text"]
        )

    print("\n===== DOCUMENTS FOUND =====")

    for source in grouped_docs:

        print(source)

    if not grouped_docs:

        return (
            "No relevant information "
            "found in uploaded documents."
        )

    document_context = []

    for source, texts in grouped_docs.items():

        unique_texts = []

        seen = set()

        for text in texts:

            if text not in seen:

                seen.add(text)

                unique_texts.append(
                    text
                )

        combined_text = "\n\n".join(
            unique_texts[:5]
        )

        document_context.append(
            f"""
DOCUMENT:
{source}

CONTENT:
{combined_text[:4000]}
"""
        )

    final_context = "\n\n".join(
        document_context
    )

    prompt = f"""
You are an enterprise knowledge analyst.

Your job is to reason across
multiple documents.

QUESTION:

{question}

DOCUMENTS:

{final_context}

Rules:

1. Compare information across documents.
2. Mention document names.
3. Explain differences and similarities.
4. Use ONLY information found in documents.
5. Do NOT invent facts.
6. If only one document contains
   relevant information, clearly state that.
7. If multiple documents contain
   relevant information, compare them.
8. Return a professional answer.
"""

    response = client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        max_tokens=1200
    )

    answer = (
        response
        .choices[0]
        .message
        .content
    )

    return answer