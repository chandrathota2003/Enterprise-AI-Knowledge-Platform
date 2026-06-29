from backend.services.retrieval_service import (
    retrieve_context
)


query = "How many annual leaves are employees entitled to?"

results = retrieve_context(query)

for idx, chunk in enumerate(results, start=1):

    print(f"\n--- Result {idx} ---")

    print(f"Source: {chunk['source']}")
    print(f"Page: {chunk['page']}")

    print(chunk["text"][:500])