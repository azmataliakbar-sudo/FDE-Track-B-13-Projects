from pydantic import BaseModel


class ExtractedDocument(BaseModel):
    document_type: str
    document_type_detail: str | None = None
    document_number: str | None = None
    date: str | None = None
    total_amount: float | None = None
    currency: str | None = None
    summary: str | None = None


class ExtractedDocuments(BaseModel):
    documents: list[ExtractedDocument]