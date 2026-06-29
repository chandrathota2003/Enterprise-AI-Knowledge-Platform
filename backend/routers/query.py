from fastapi import APIRouter

from backend.schemas.request_models import (
    QueryRequest
)

from backend.schemas.response_models import (
    QueryResponse
)

from backend.services.retrieval_service import (
    retrieve_context
)

from backend.services.llm_service import (
    generate_answer
)

from backend.services.chat_service import (
    create_session,
    add_message,
    get_recent_messages
)

from backend.services.query_rewriter_service import (
    rewrite_query
)

from backend.services.citation_service import (
    build_citations
)

from backend.services.evidence_service import (
    select_best_evidence
)


router = APIRouter()


@router.post(
    "/query",
    response_model=QueryResponse
)
def query_documents(request: QueryRequest):

    # ==========================
    # SESSION HANDLING
    # ==========================

    if request.session_id is None:

        session_id = create_session()

    else:

        session_id = request.session_id

    # ==========================
    # STORE USER MESSAGE
    # ==========================

    add_message(
        session_id=session_id,
        role="user",
        message=request.question
    )

    # ==========================
    # LOAD CHAT HISTORY
    # ==========================

    messages = get_recent_messages(
        session_id=session_id,
        limit=5
    )

    history_text = ""

    for msg in messages:

        history_text += (
            f"{msg.role}: "
            f"{msg.message}\n"
        )

    # ==========================
    # QUERY REWRITE
    # ==========================

    rewritten_query = rewrite_query(
        request.question,
        history_text
    )

    print(
        "\n===== REWRITTEN QUERY ====="
    )
    print(rewritten_query)

    # ==========================
    # RETRIEVAL
    # ==========================

    retrieved_chunks = retrieve_context(
        rewritten_query,
        request.document_name
    )

    # ==========================
    # GENERATION
    # ==========================

    answer = generate_answer(
        rewritten_query,
        retrieved_chunks,
        history_text
    )

    # ==========================
    # EVIDENCE SELECTION
    # ==========================

    evidence_chunks = select_best_evidence(
        answer,
        retrieved_chunks,
        top_k=1
    )

    citations = build_citations(
        evidence_chunks
    )

    # ==========================
    # STORE ASSISTANT MESSAGE
    # ==========================

    add_message(
        session_id=session_id,
        role="assistant",
        message=answer
    )

    # ==========================
    # RESPONSE
    # ==========================

    return QueryResponse(
        session_id=session_id,
        question=request.question,
        answer=answer,
        citations=citations
    )