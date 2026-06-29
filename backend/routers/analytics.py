from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from backend.database.db import (
    get_db
)

from backend.services.analytics_service import (
    get_analytics
)

from backend.schemas.analytics_models import (
    AnalyticsResponse
)


router = APIRouter()


@router.get(
    "/analytics",
    response_model=AnalyticsResponse
)
def analytics(
    db: Session = Depends(get_db)
):

    return get_analytics(db)