from fastapi import APIRouter, HTTPException
from app.models.social import SocialRequest, SocialResponse
from app.services.social import generate_social_summaries
from typing import Any

router = APIRouter()

@router.post("/summaries", response_model=SocialResponse)
async def create_social_summaries(request: SocialRequest) -> Any:
    try:
        result = await generate_social_summaries(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
