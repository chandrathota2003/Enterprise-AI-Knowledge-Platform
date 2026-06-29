from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from backend.database.db import get_db

from backend.services.document_service import (
    get_all_documents,
    get_document_by_id
)

from backend.schemas.document_models import (
    DocumentResponse
)
from backend.services.document_service import (
    get_all_documents,
    get_document_by_id,
    delete_document
)

router = APIRouter()


@router.get(
    "/documents",
    response_model=list[DocumentResponse]
)
def list_documents(
    db: Session = Depends(get_db)
):

    return get_all_documents(db)


@router.get(
    "/documents/{document_id}",
    response_model=DocumentResponse
)
def get_document(
    document_id: int,
    db: Session = Depends(get_db)
):

    document = get_document_by_id(
        db,
        document_id
    )

    if not document:

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return document
@router.delete(
    "/documents/{document_id}"
)
def remove_document(
    document_id: int,
    db: Session = Depends(get_db)
):

    document = delete_document(
        db,
        document_id
    )

    if not document:

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return {
        "message": (
            f"{document.filename} deleted"
        )
    }