from backend.services.hybrid_retrieval_service import (
    hybrid_retrieve
)

from backend.services.rerank_service import (
    rerank_chunks
)

from backend.services.context_compression_service import (
    compress_context
)


def advanced_retrieve(query: str):
    """
    Enterprise retrieval pipeline:
    1. Hybrid Retrieval
    2. Semantic Reranking
    3. Context Compression
    4. Deduplication
    """

    # =====================================
    # HYBRID RETRIEVAL
    # =====================================

    retrieved_chunks = hybrid_retrieve(
        query
    )

    # =====================================
    # RERANKING
    # =====================================

    reranked_chunks = rerank_chunks(
        query,
        retrieved_chunks,
        top_k=5
    )

    # =====================================
    # CONTEXT COMPRESSION
    # =====================================

    compressed_chunks = compress_context(
        query,
        reranked_chunks
    )

    # =====================================
    # DEDUPLICATION
    # =====================================

    unique_chunks = []

    seen_texts = set()

    for chunk in compressed_chunks:

        normalized_text = (
            chunk["text"]
            .strip()
            .lower()
        )

        if normalized_text in seen_texts:

            continue

        seen_texts.add(
            normalized_text
        )

        unique_chunks.append(chunk)

    return unique_chunks