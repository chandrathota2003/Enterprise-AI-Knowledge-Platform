from backend.utils.chroma_manager import collection

print(
    "TOTAL CHUNKS:",
    collection.count()
)