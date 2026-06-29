from backend.services.hybrid_retrieval_service import (
    hybrid_retrieve
)

from backend.services.rerank_service import (
    rerank_chunks
)


query = (
    "How many annual leaves are employees entitled to?"
)


retrieved = hybrid_retrieve(query)


reranked = rerank_chunks(
    query,
    retrieved
)


for idx, chunk in enumerate(
    reranked,
    start=1
):

    print(f"\n===== RERANKED {idx} =====")

    print(chunk["text"][:700])