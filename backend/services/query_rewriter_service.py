from openai import OpenAI

from backend.config import settings


client = OpenAI(
    api_key=settings.GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)


def rewrite_query(
    current_question: str,
    chat_history: str
):
    """
    Rewrite follow-up questions into
    standalone questions.
    """

    try:

        prompt = f"""
You are a query rewriting assistant.

Rewrite the user's latest question into a standalone question.

Rules:
1. Use conversation history when needed.
2. Resolve references such as:
   - it
   - they
   - them
   - this
   - that
3. Return ONLY the rewritten question.
4. If already standalone, return unchanged.

Conversation:

{chat_history}

Latest Question:

{current_question}

Standalone Question:
"""

        response = client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        rewritten_query = (
            response
            .choices[0]
            .message
            .content
            .strip()
        )

        return rewritten_query

    except Exception as e:

        print("\n===== QUERY REWRITER ERROR =====")
        print(str(e))

        return current_question