from fastapi import APIRouter, HTTPException
from app.models.keywords import KeywordRequest, KeywordResponse
from app.services.keywords import generate_keywords
from typing import Any

router = APIRouter()

@router.post("/generate", response_model=KeywordResponse)
async def create_keywords(request: KeywordRequest) -> Any:
    try:
        result = await generate_keywords(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
