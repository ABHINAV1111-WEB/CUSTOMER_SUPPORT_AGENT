from pydantic import BaseModel


class FAQResponse(BaseModel):
    """Schema for FAQ tool responses."""
    question: str
    answer: str
    category: str


__all__ = ["FAQResponse"]