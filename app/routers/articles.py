from fastapi import APIRouter, HTTPException
from app.models.articles import ArticleRequest, ArticleResponse
from app.services.articles import generate_article
from typing import Any

router = APIRouter()

@router.post("/generate", response_model=ArticleResponse)
async def create_article(request: ArticleRequest) -> Any:
    try:
        result = await generate_article(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
