from pydantic import BaseModel, Field
from typing import List

class KeywordRequest(BaseModel):
    topic: str = Field(..., description="Main topic or keyword seed")
    industry: str = Field(..., description="Industry or niche")
    language: str = Field("es", description="Language for generated keywords")

class KeywordResponse(BaseModel):
    seed_keywords: List[str] = Field(..., description="List of primary seed keywords")
    long_tail_keywords: List[str] = Field(..., description="List of related long-tail keywords")
    questions: List[str] = Field(..., description="Questions people ask related to the main topic")
    intent_classification: str = Field(..., description="Intent of the seed keywords (e.g., informational, transactional, navigational)")
