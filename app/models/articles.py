from pydantic import BaseModel, Field
from typing import List, Dict

class ArticleSection(BaseModel):
    heading_level: str = Field(..., description="H2 or H3")
    heading_text: str = Field(..., description="Text for the heading")
    content: str = Field(..., description="Content of the section with natural keyword density")

class ArticleRequest(BaseModel):
    main_keyword: str = Field(..., description="The primary keyword to target")
    secondary_keywords: List[str] = Field(..., description="Secondary keywords to include")
    word_count: int = Field(800, description="Target word count for the article")
    tone: str = Field("professional", description="The tone of the article (e.g., professional, casual, persuasive)")

class ArticleResponse(BaseModel):
    title: str = Field(..., description="The H1 title of the article")
    sections: List[ArticleSection] = Field(..., description="The structured sections of the article")
    keyword_density: Dict[str, str] = Field(..., description="A dictionary mapping expected keywords to their approximate density percentage")
    call_to_actions: List[str] = Field(..., description="List of clear call-to-actions included in the text")
