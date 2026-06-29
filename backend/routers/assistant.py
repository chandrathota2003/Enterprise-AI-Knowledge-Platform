from fastapi import APIRouter

from backend.schemas.assistant_models import (
    AssistantRequest
)

from backend.agents.graph import (
    agent_graph
)

from backend.services.chat_service import (
    add_message,
    create_session,
    get_session_messages,
    get_sessions,
    get_recent_messages
)


router = APIRouter()


@router.get("/assistant/sessions")
def list_assistant_sessions():

    return {
        "sessions": get_sessions()
    }


@router.get("/assistant/sessions/{session_id}")
def get_assistant_session(
    session_id: int
):

    return {
        "session_id": session_id,
        "messages": get_session_messages(
            session_id
        )
    }


def _messages_to_history(messages):

    return [
        {
            "role": message.role,
            "content": message.message
        }
        for message in messages
    ]


def _extract_assistant_text(result: dict):

    if "answer" in result:

        return str(result["answer"])

    response = result.get("result")

    if isinstance(response, dict):

        if "summary" in response:

            return str(response["summary"])

        if "executive_summary" in response:

            return str(response["executive_summary"])

    if "error" in result:

        return str(result["error"])

    return str(result)


@router.post("/assistant")
def assistant(
    request: AssistantRequest
):

    if request.session_id is None:

        session_id = create_session()

    else:

        session_id = request.session_id

    stored_messages = get_recent_messages(
        session_id=session_id,
        limit=8
    )

    history = _messages_to_history(
        stored_messages
    )

    if not history and request.history:

        history = request.history

    add_message(
        session_id=session_id,
        role="user",
        message=request.question
    )

    result = agent_graph.invoke(
        {
            "question":
            request.question,

            "history":
            history
        }
    )

    response = result["result"]

    add_message(
        session_id=session_id,
        role="assistant",
        message=_extract_assistant_text(
            response
        )
    )

    response["session_id"] = session_id

    return response
