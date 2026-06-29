from backend.services.hybrid_retrieval_service import (
    hybrid_retrieve
)

from backend.services.context_compression_service import (
    compress_context
)


query = (
    "How many annual leaves are employees entitled to?"
)


retrieved_chunks = hybrid_retrieve(query)


compressed = compress_context(
    query,
    retrieved_chunks
)


for idx, chunk in enumerate(
    compressed,
    start=1
):

    print(f"\n===== COMPRESSED {idx} =====")

    print(chunk["text"])