from backend.utils.chroma_manager import (
    collection
)

from backend.services.llm_service import (
    client
)

from backend.config import settings


def get_document_content(
    document_name: str
):
    """
    Retrieve all chunks belonging
    to a document.
    """

    results = collection.get(
        where={
            "source": document_name
        }
    )

    documents = results.get(
        "documents",
        []
    )

    return "\n\n".join(documents)


def generate_document_insights(
    document_name: str
):

    document_content = get_document_content(
        document_name
    )

    prompt = f"""
You are an enterprise document analyst.

Analyze ONLY the provided document.

Rules:

- Use ONLY facts found in the document.
- Do NOT invent information.
- Do NOT assume missing policies.
- If information is unavailable,
  write "Not found in document".

Return ONLY valid JSON.

{{
    "executive_summary": "...",

    "key_topics": [
        "...",
        "..."
    ],

    "important_numbers": [
        "...",
        "..."
    ],

    "suggested_questions": [
        "...",
        "..."
    ]
}}

DOCUMENT:

{document_content[:10000]}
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
        max_tokens=800
    )

    import json

    content = (
        response
        .choices[0]
        .message
        .content
    )

    try:

        return json.loads(content)

    except Exception:

        print(content)

        return {
            "executive_summary":
                "Failed to parse insights",

            "key_topics": [],

            "important_numbers": [],

            "suggested_questions": []
        }