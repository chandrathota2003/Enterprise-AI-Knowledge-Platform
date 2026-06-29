from fastapi import (
    APIRouter,
    HTTPException
)

from backend.services.document_insight_service import (
    generate_document_insights
)

router = APIRouter()


@router.post(
    "/documents/{document_name}/insights"
)
def document_insights(
    document_name: str
):

    try:

        insights = generate_document_insights(
            document_name
        )

        return {
            "document": document_name,
            "insights": insights
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )