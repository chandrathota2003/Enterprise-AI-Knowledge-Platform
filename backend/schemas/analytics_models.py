from pydantic import BaseModel


class AnalyticsResponse(BaseModel):

    total_documents: int

    total_chunks: int

    total_sessions: int

    total_messages: int

    total_queries: int