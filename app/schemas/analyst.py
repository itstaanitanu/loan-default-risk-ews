from pydantic import BaseModel


class AnalystQuery(BaseModel):
    borrower_id: str
    question: str