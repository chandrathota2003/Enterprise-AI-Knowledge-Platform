from openai import OpenAI

from backend.config import settings


client = OpenAI(
    api_key=settings.GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)


def route_query(
    question: str,
    history: list = None

):
    """
    Decide which tool should handle
    the user's request.
    """

    history_text = ""

    if history:

        history_text = "\n".join(
            [
                f"{msg['role']}: {msg['content']}"
                for msg in history[-6:]
                if "content" in msg
            ]
        )

    prompt = f"""
You are a routing classifier.

Classify the user request into ONE category.

========================
RAG
========================

Use RAG for:

- Questions about policy content
- Leave policies
- Travel policies
- Employee benefits
- Reimbursement
- Eligibility
- Procedures
- Rules
- Dates
- Numbers inside documents

Examples:

- How many annual leaves are employees entitled to?
- What is the travel allowance?
- What is the reimbursement limit?
- What is the maternity leave policy?

========================
COMPARE
========================

Use COMPARE only when:

- User explicitly asks to compare
- User mentions two specific documents

Examples:

- Compare A.pdf and B.pdf
- Compare LeavePolicy.pdf with TravelPolicy.pdf

========================
INSIGHTS
========================

Use INSIGHTS only when:

- User wants insights
- User wants a summary
- User wants document analysis

Examples:

- Generate insights for LeavePolicy.pdf
- Analyze TravelPolicy.pdf

========================
ANALYTICS
========================

Use ANALYTICS ONLY for system statistics.

Examples:

- How many documents are uploaded?
- How many chunks are indexed?
- How many sessions exist?
- Total queries?
- Upload statistics

IMPORTANT:
Questions about leave counts,
reimbursement amounts,
benefits,
or policy numbers
are NOT analytics.

========================
CROSS_DOCUMENT
========================

Use CROSS_DOCUMENT when:

- Question spans multiple documents
- User asks about all policies
- User asks about all documents
- User asks which document/policy

Examples:

- Which policy provides the most benefits?
- Which documents mention reimbursement?
- How do policies differ?
- What similarities exist across all policies?

========================

Conversation History:

{history_text}

========================

Return ONLY ONE WORD:

RAG
COMPARE
INSIGHTS
ANALYTICS
CROSS_DOCUMENT

Current Question:

{question}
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

    return (
        response
        .choices[0]
        .message
        .content
        .strip()
        .upper()
    )