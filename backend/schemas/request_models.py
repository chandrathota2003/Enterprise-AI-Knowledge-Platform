from pydantic import BaseModel


class QueryRequest(BaseModel):

    question: str

    session_id: int | None = None

    document_name: str | None = None