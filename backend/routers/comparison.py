from fastapi import APIRouter

from backend.schemas.comparison_models import (
    CompareRequest
)

from backend.services.document_comparison_service import (
    compare_documents
)

router = APIRouter()


@router.post("/compare")
def compare(
    request: CompareRequest
):

    result = compare_documents(
        request.document_1,
        request.document_2
    )

    return {
        "comparison": result
    }