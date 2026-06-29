from backend.config import settings

from backend.utils.chroma_manager import (
    collection,
    generate_embedding
)


def retrieve_context(
    query: str,
    document_name: str | None = None
):
    """
    Retrieve relevant chunks from ChromaDB.
    """

    print("\n===== QUERY =====")
    print(query)

    print("\n===== COLLECTION COUNT =====")
    print(collection.count())

    query_embedding = generate_embedding(
        query
    )

    if document_name:

        results = collection.query(
            query_embeddings=[
                query_embedding
            ],
            n_results=settings.TOP_K_RESULTS,
            where={
                "source": document_name
            }
        )

    else:

        results = collection.query(
            query_embeddings=[
                query_embedding
            ],
            n_results=settings.TOP_K_RESULTS
        )


    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    retrieved_chunks = []

    for doc, metadata in zip(
        documents,
        metadatas
    ):

        retrieved_chunks.append({

            "text": doc,

            "source":
            metadata["source"],

            "page":
            metadata["page"],

            "section":
            metadata.get(
                "section",
                "Unknown"
            )

        })

    print("\n===== RETRIEVED CHUNKS =====")

    for chunk in retrieved_chunks:

        print(
            chunk["source"],
            "|",
            chunk["page"],
            "|",
            chunk["section"]
        )

    return retrieved_chunks