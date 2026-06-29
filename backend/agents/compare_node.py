from backend.services.document_extractor_service import (
    extract_document_names
)

from backend.services.document_comparison_service import (
    compare_documents
)


def compare_node(
    state
):

    docs = extract_document_names(
        state["question"]
    )

    if len(docs) < 2:

        state["result"] = {

            "error":
            "Two document names required."
        }

        return state

    result = compare_documents(
        docs[0],
        docs[1]
    )

    state["result"] = {

        "type": "comparison",

        "documents": docs,

        "result": result
    }

    return state