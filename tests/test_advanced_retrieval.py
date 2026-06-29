from backend.services.advanced_retrieval_service import (
    advanced_retrieve
)


query = (
    "How many annual leaves are employees entitled to?"
)


results = advanced_retrieve(query)


for idx, chunk in enumerate(
    results,
    start=1
):

    print(f"\n===== FINAL RESULT {idx} =====\n")

    print(chunk)