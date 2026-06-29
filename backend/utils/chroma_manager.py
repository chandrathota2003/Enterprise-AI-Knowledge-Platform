import chromadb

from chromadb.config import Settings as ChromaSettings

from sentence_transformers import SentenceTransformer

from backend.config import settings


# Initialize embedding model once
embedding_model = SentenceTransformer(
    settings.EMBED_MODEL
)


# Persistent ChromaDB client
chroma_client = chromadb.PersistentClient(
    path=settings.CHROMA_PERSIST_DIR,
    settings=ChromaSettings(anonymized_telemetry=False)
)


# Create or get collection
collection = chroma_client.get_or_create_collection(
    name="enterprise_knowledge_base"
)


def generate_embedding(text: str):
    """
    Convert text into embedding vector.
    """
    return embedding_model.encode(text).tolist()