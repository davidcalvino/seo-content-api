from pydantic import BaseModel, Field
from typing import List, Any, Dict

class FAQ(BaseModel):
    question: str = Field(..., description="A highly relevant extracted or generated question")
    answer: str = Field(..., description="A concise answer to the question (50-150 words)")

class FAQRequest(BaseModel):
    article_content: str = Field(..., description="The full or partial text of the article")
    max_questions: int = Field(5, description="Maximum number of FAQs to generate", ge=1, le=10)

class FAQResponse(BaseModel):
    faqs: List[FAQ] = Field(..., description="List of questions and answers")
    json_ld_schema: Dict[str, Any] = Field(..., description="Generated JSON-LD schema for FAQPage rich snippet representation")
