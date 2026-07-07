from backend.config import settings


embedding_model = None
chroma_client = None
_collection = None


class LazyCollection:

    def __getattr__(
        self,
        name
    ):

        return getattr(
            get_collection(),
            name
        )


def get_embedding_model():
    """
    Load the embedding model lazily.

    Render expects the web service to bind to its port quickly.
    Loading sentence-transformers at module import time can block
    startup while the model downloads or initializes.
    """

    global embedding_model

    if embedding_model is None:

        from sentence_transformers import (
            SentenceTransformer
        )

        embedding_model = SentenceTransformer(
            settings.EMBED_MODEL
        )

    return embedding_model


def get_collection():
    """
    Open Chroma lazily so FastAPI can start quickly on Render.
    """

    global chroma_client
    global _collection

    if _collection is None:

        import chromadb

        from chromadb.config import (
            Settings as ChromaSettings
        )

        chroma_client = chromadb.PersistentClient(
            path=settings.CHROMA_PERSIST_DIR,
            settings=ChromaSettings(
                anonymized_telemetry=False
            )
        )

        _collection = (
            chroma_client
            .get_or_create_collection(
                name="enterprise_knowledge_base"
            )
        )

    return _collection


collection = LazyCollection()


def generate_embedding(text: str):
    """
    Convert text into embedding vector.
    """

    model = get_embedding_model()

    return model.encode(text).tolist()
