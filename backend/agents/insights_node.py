from backend.services.document_extractor_service import (
    extract_document_names
)

from backend.services.document_insight_service import (
    generate_document_insights
)


def insights_node(
    state
):

    docs = extract_document_names(
        state["question"]
    )

    if len(docs) < 1:

        state["result"] = {

            "error":
            "Document name required."
        }

        return state

    insights = generate_document_insights(
        docs[0]
    )

    state["result"] = {

        "type": "insights",

        "document": docs[0],

        "result": insights
    }

    return state