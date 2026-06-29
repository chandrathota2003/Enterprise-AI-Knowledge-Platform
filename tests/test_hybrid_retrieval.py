from backend.services.hybrid_retrieval_service import (
    hybrid_retrieve
)


query = "How many annual leaves are employees entitled to?"


results = hybrid_retrieve(query)


for idx, chunk in enumerate(results, start=1):

    print(f"\n===== RESULT {idx} =====")

    print(f"Source: {chunk['source']}")
    print(f"Page: {chunk['page']}")

    print(chunk["text"][:500])