from pydantic import BaseModel, Field
from typing import List, Optional

class TwitterContent(BaseModel):
    post: str = Field(..., description="Twitter post content, max 280 characters", max_length=280)
    hashtags: List[str] = Field(..., description="List of relevant hashtags")

class LinkedInContent(BaseModel):
    post: str = Field(..., description="Professional styled summary for LinkedIn")
    hashtags: List[str] = Field(..., description="List of relevant hashtags")

class InstagramContent(BaseModel):
    caption: str = Field(..., description="Engaging caption suitable for an Instagram post")
    hashtags: List[str] = Field(..., description="List of relevant hashtags")

class FacebookContent(BaseModel):
    post: str = Field(..., description="Conversational summary suitable for Facebook")
    hashtags: List[str] = Field(..., description="List of relevant hashtags")

class SocialRequest(BaseModel):
    article_title: str = Field(..., description="Original article title")
    article_content: str = Field(..., description="Content or summary of the article")
    target_platforms: List[str] = Field(..., description="Platforms to generate content for (e.g., ['twitter', 'linkedin'])")

class SocialResponse(BaseModel):
    twitter: Optional[TwitterContent] = None
    linkedin: Optional[LinkedInContent] = None
    instagram: Optional[InstagramContent] = None
    facebook: Optional[FacebookContent] = None
