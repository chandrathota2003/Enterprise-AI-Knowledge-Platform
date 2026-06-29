from backend.services.cross_document_service import (
    cross_document_analysis
)


def cross_document_node(
    state
):

    result = cross_document_analysis(
        state["question"]
    )

    state["result"] = {

        "type":
        "cross_document",

        "answer":
        result
    }

    return state