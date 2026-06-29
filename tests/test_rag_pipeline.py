from backend.services.retrieval_service import (
    retrieve_context
)

from backend.services.llm_service import (
    generate_answer
)


query = "How many annual leaves are employees entitled to?"


retrieved_chunks = retrieve_context(query)


answer = generate_answer(
    query,
    retrieved_chunks
)


print("\n===== FINAL ANSWER =====\n")

print(answer)