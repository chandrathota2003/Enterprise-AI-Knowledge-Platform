from rank_bm25 import BM25Okapi

from backend.config import settings

from backend.utils.chroma_manager import (
    collection,
    generate_embedding
)


def reciprocal_rank_fusion(results, k=60):
    """
    Apply Reciprocal Rank Fusion (RRF).
    """

    fused_scores = {}

    for docs in results:

        for rank, doc in enumerate(docs):

            doc_id = doc["id"]

            if doc_id not in fused_scores:

                fused_scores[doc_id] = 0

            fused_scores[doc_id] += 1 / (rank + k)

    reranked = sorted(
        fused_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return [doc_id for doc_id, _ in reranked]


def hybrid_retrieve(query: str):
    """
    Hybrid retrieval using:
    - Semantic Search
    - BM25 Search
    - RRF Fusion
    """

    # =========================
    # GET ALL CHUNKS
    # =========================

    all_chunks = collection.get()

    documents = all_chunks["documents"]
    metadatas = all_chunks["metadatas"]
    ids = all_chunks["ids"]

    # =========================
    # SEMANTIC SEARCH
    # =========================

    query_embedding = generate_embedding(query)

    semantic_results = collection.query(
        query_embeddings=[query_embedding],
        n_results=settings.TOP_K_RESULTS
    )

    semantic_docs = []

    for idx, doc in enumerate(
        semantic_results["documents"][0]
    ):

        semantic_docs.append({
            "id": semantic_results["ids"][0][idx],
            "text": doc
        })

    # =========================
    # BM25 SEARCH
    # =========================

    tokenized_docs = [
        doc.split()
        for doc in documents
    ]

    bm25 = BM25Okapi(tokenized_docs)

    tokenized_query = query.split()

    bm25_scores = bm25.get_scores(
        tokenized_query
    )

    ranked_indices = sorted(
        range(len(bm25_scores)),
        key=lambda i: bm25_scores[i],
        reverse=True
    )[:settings.TOP_K_RESULTS]

    bm25_docs = []

    for idx in ranked_indices:

        bm25_docs.append({
            "id": ids[idx],
            "text": documents[idx]
        })

    # =========================
    # RRF FUSION
    # =========================

    fused_ids = reciprocal_rank_fusion(
        [semantic_docs, bm25_docs]
    )

    # =========================
    # FINAL RESULTS
    # =========================

    final_results = []

    seen = set()

    for doc_id in fused_ids:

        if doc_id in seen:

            continue

        seen.add(doc_id)

        idx = ids.index(doc_id)

        final_results.append({
            "text": documents[idx],
            "source": metadatas[idx]["source"],
            "page": metadatas[idx]["page"],
            "section": metadatas[idx].get(
                "section",
                "Unknown"
            )
        })

        if len(final_results) >= settings.TOP_K_RESULTS:

            break

    return final_results