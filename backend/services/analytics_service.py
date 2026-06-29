from sqlalchemy.orm import Session

from backend.database.models import (
    Document,
    ChatSession,
    ChatMessage
)


def get_analytics(
    db: Session
):

    total_documents = (
        db.query(Document)
        .count()
    )

    total_sessions = (
        db.query(ChatSession)
        .count()
    )

    total_messages = (
        db.query(ChatMessage)
        .count()
    )

    total_chunks = sum([
        document.chunk_count
        for document in db.query(Document).all()
    ])

    total_queries = (
        db.query(ChatMessage)
        .filter(
            ChatMessage.role == "user"
        )
        .count()
    )

    return {
        "total_documents": total_documents,
        "total_chunks": total_chunks,
        "total_sessions": total_sessions,
        "total_messages": total_messages,
        "total_queries": total_queries
    }