from pydantic import BaseModel, Field
from typing import List

class MetaTitle(BaseModel):
    text: str = Field(..., description="Meta title text", max_length=60)

class MetaDescription(BaseModel):
    text: str = Field(..., description="Meta description text", max_length=160)

class MetadataRequest(BaseModel):
    article_title: str = Field(..., description="The main H1 title of the article")
    main_keyword: str = Field(..., description="The target keyword to optimize for")
    article_excerpt: str = Field(..., description="A brief summary or first paragraph of the article")

class MetadataResponse(BaseModel):
    meta_titles: List[MetaTitle] = Field(..., description="List of optimized 3-5 meta titles")
    meta_descriptions: List[MetaDescription] = Field(..., description="List of optimized 3-5 meta descriptions")
