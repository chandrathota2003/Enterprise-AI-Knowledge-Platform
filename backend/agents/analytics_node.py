from backend.database.db import (
    SessionLocal
)

from backend.services.analytics_service import (
    get_analytics
)


def analytics_node(
    state
):

    db = SessionLocal()

    try:

        analytics = get_analytics(
            db
        )

        state["result"] = {

            "type": "analytics",

            "result": analytics
        }

    finally:

        db.close()

    return state