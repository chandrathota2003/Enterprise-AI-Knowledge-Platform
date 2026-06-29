from openai import OpenAI

from backend.config import settings


# ==========================================
# GROQ CLIENT
# ==========================================

client = OpenAI(
    api_key=settings.GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)


# ==========================================
# PROMPT BUILDER
# ==========================================

def build_prompt(
    query: str,
    retrieved_chunks: list,
    chat_history: str = ""
):
    """
    Build enterprise RAG prompt using:
    - Chat history
    - Retrieved context
    """

    context = "\n\n".join([
        f"Source: {chunk['source']} | "
        f"Page: {chunk['page']}\n"
        f"{chunk['text']}"
        for chunk in retrieved_chunks
    ])

    prompt = f"""
You are an enterprise AI assistant.

Answer the user's question ONLY using the provided context.

If the answer is not present in the context,
reply exactly with:

"I could not find the answer in the uploaded documents."

Keep answers concise, factual, and professional.

================ CHAT HISTORY ================

{chat_history}

================================================

================ CONTEXT ================

{context}

=========================================

Question:
{query}

Answer:
"""

    return prompt


# ==========================================
# ANSWER GENERATION
# ==========================================

def generate_answer(
    query: str,
    retrieved_chunks: list,
    chat_history: str = ""
):
    """
    Generate grounded RAG answer using Groq.
    """

    try:

        prompt = build_prompt(
            query,
            retrieved_chunks,
            chat_history
        )

        response = client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a helpful enterprise AI assistant."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_tokens=300
        )

        answer = (
            response
            .choices[0]
            .message
            .content
        )

        return answer.strip()

    except Exception as e:

        print("\n===== GROQ ERROR =====")
        print(str(e))

        return (
            "Unexpected error occurred while "
            "generating answer."
        )