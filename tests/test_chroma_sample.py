from backend.utils.chroma_manager import collection

results = collection.get(
    limit=3
)

print(results["ids"])
print(results["metadatas"])