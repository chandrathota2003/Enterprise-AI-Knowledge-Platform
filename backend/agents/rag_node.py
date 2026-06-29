from backend.services.retrieval_service import (
    retrieve_context
)

from backend.services.llm_service import (
    generate_answer
)

from backend.services.query_rewriter_service import (
    rewrite_query
)

from backend.services.citation_service import (
    build_citations
)


def _format_history(history: list):

    lines = []

    for message in history or []:

        role = message.get(
            "role",
            ""
        )

        content = message.get(
            "content",
            ""
        )

        if role and content:

            lines.append(
                f"{role}: {content}"
            )

    return "\n".join(lines)


def rag_node(
    state
):

    history_text = _format_history(
        state.get(
            "history",
            []
        )
    )

    rewritten_question = rewrite_query(
        state["question"],
        history_text
    )

    chunks = retrieve_context(
        rewritten_question
    )

    answer = generate_answer(
        rewritten_question,
        chunks,
        history_text
    )

    state["result"] = {

        "type": "rag",

        "question": state["question"],

        "rewritten_question": rewritten_question,

        "answer": answer,

        "citations": build_citations(
            chunks
        )
    }

    return state
