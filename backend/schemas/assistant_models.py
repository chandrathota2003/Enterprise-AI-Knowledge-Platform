from pydantic import BaseModel


class AssistantRequest(BaseModel):

    question: str

    session_id: int | None = None

    history: list[dict] | None = None