from sqlalchemy.orm import Session

from backend.database.models import Document

from backend.database.models import Document

from backend.utils.chroma_manager import (
    collection
)

from backend.database.models import Document


def create_document(
    db,
    filename: str,
    chunk_count: int
):

    document = Document(
        filename=filename,
        chunk_count=chunk_count,
        status="indexed"
    )

    db.add(document)

    db.commit()

    db.refresh(document)

    return document


def get_all_documents(db: Session):

    return (
        db.query(Document)
        .order_by(Document.uploaded_at.desc())
        .all()
    )


def get_document_by_id(
    db: Session,
    document_id: int
):

    return (
        db.query(Document)
        .filter(
            Document.id == document_id
        )
        .first()
    )

def delete_document(
    db,
    document_id: int
):

    document = (
        db.query(Document)
        .filter(
            Document.id == document_id
        )
        .first()
    )

    if not document:

        return None

    # ==========================
    # DELETE CHROMA CHUNKS
    # ==========================

    collection.delete(
        where={
            "source": document.filename
        }
    )

    # ==========================
    # DELETE SQLITE RECORD
    # ==========================

    db.delete(document)

    db.commit()

    return document