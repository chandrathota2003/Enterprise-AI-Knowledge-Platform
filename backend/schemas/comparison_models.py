from pydantic import BaseModel


class CompareRequest(BaseModel):

    document_1: str

    document_2: str