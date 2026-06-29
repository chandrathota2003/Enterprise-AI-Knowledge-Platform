from sentence_transformers import util

from backend.utils.chroma_manager import (
    generate_embedding
)


def rerank_chunks(
    query: str,
    retrieved_chunks: list,
    top_k: int = 2
):
    """
    Enterprise reranking using:
    - semantic similarity
    - metadata-aware section boosting
    """

    query_embedding = generate_embedding(
        query
    )

    query_lower = query.lower()

    scored_chunks = []

    for chunk in retrieved_chunks:

        # ==================================
        # SEMANTIC SCORE
        # ==================================

        chunk_embedding = generate_embedding(
            chunk["text"]
        )

        semantic_score = util.cos_sim(
            query_embedding,
            chunk_embedding
        ).item()

        # ==================================
        # SECTION BOOSTING
        # ==================================

        section = chunk.get(
            "section",
            ""
        ).lower()

        section_boost = 0

        query_terms = query_lower.split()

        for term in query_terms:

            if term in section:

                section_boost += 0.15

        # ==================================
        # FINAL SCORE
        # ==================================

        final_score = (
            semantic_score +
            section_boost
        )

        scored_chunks.append({
            "score": final_score,
            "chunk": chunk
        })

    # ======================================
    # SORT BY FINAL SCORE
    # ======================================

    reranked = sorted(
        scored_chunks,
        key=lambda x: x["score"],
        reverse=True
    )

    return [
        item["chunk"]
        for item in reranked[:top_k]
    ]