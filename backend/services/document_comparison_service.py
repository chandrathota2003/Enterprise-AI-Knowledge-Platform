import json

from backend.utils.chroma_manager import (
    collection
)

from backend.services.llm_service import (
    client
)

from backend.config import settings


# ==========================================
# GET DOCUMENT CONTENT
# ==========================================

def get_document_content(
    document_name: str
):
    """
    Retrieve all chunks belonging
    to a document using
    case-insensitive matching.
    """

    results = collection.get()

    matching_docs = []

    for doc, metadata in zip(
        results["documents"],
        results["metadatas"]
    ):

        source = metadata["source"]

        if (
            source.lower()
            ==
            document_name.lower()
        ):

            matching_docs.append(doc)

    return "\n\n".join(
        matching_docs
    )


# ==========================================
# DOCUMENT COMPARISON
# ==========================================

def compare_documents(
    document_1: str,
    document_2: str
):
    """
    Compare two documents using
    grounded LLM reasoning.
    """

    doc1_content = get_document_content(
        document_1
    )

    doc2_content = get_document_content(
        document_2
    )

    print("\n===== DOC1 LENGTH =====")
    print(len(doc1_content))

    print("\n===== DOC2 LENGTH =====")
    print(len(doc2_content))

    if not doc1_content:

        return {
            "error":
            f"Document not found: {document_1}"
        }

    if not doc2_content:

        return {
            "error":
            f"Document not found: {document_2}"
        }

    prompt = f"""
You are an enterprise document comparison analyst.

IMPORTANT RULES:

1. Use ONLY information explicitly present in the documents.
2. Do NOT infer policies from filenames.
3. Do NOT invent findings.
4. Do NOT make assumptions.
5. If information is unavailable, return "Not found in document".
6. Return ONLY valid JSON.
7. Do NOT wrap JSON in markdown.
8. Do NOT use ```json blocks.

Compare ONLY the provided content.

JSON FORMAT:

{{
    "document_1_topics": [
        "...",
        "..."
    ],

    "document_2_topics": [
        "...",
        "..."
    ],

    "common_topics": [
        "...",
        "..."
    ],

    "differences": [
        "...",
        "..."
    ],

    "important_numbers": [
        "...",
        "..."
    ],

    "summary": "..."
}}

========================
DOCUMENT 1
========================

Content:
{doc1_content[:8000]}

========================
DOCUMENT 2
========================

Content:
{doc2_content[:8000]}
"""

    try:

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

        content = (
            response
            .choices[0]
            .message
            .content
        )

        print("\n===== RAW COMPARISON =====")
        print(content)

        # ==========================================
        # CLEAN JSON RESPONSE
        # ==========================================

        cleaned_content = (
            content
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        try:

            return json.loads(
                cleaned_content
            )

        except Exception as parse_error:

            print(
                "\n===== JSON PARSE ERROR ====="
            )
            print(str(parse_error))

            return {
                "error":
                "Failed to parse comparison",

                "raw_output":
                content
            }

    except Exception as e:

        print(
            "\n===== COMPARISON ERROR ====="
        )

        print(str(e))

        return {
            "error": str(e)
        }