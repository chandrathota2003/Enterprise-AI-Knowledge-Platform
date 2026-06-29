from pydantic import BaseModel


class Citation(BaseModel):

    source: str

    page: int

    section: str | None = None


class QueryResponse(BaseModel):

    session_id: int

    question: str

    answer: str

    citations: list[Citation]