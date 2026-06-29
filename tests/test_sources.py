from backend.utils.chroma_manager import (
    collection
)

results = collection.get()

sources = set()

for metadata in results["metadatas"]:

    sources.add(
        metadata["source"]
    )

print("\n===== AVAILABLE SOURCES =====\n")

for source in sorted(sources):

    print(source)