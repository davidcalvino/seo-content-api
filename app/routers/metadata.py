from fastapi import APIRouter, HTTPException
from app.models.metadata import MetadataRequest, MetadataResponse
from app.services.metadata import generate_metadata
from typing import Any

router = APIRouter()

@router.post("/generate", response_model=MetadataResponse)
async def create_metadata(request: MetadataRequest) -> Any:
    try:
        result = await generate_metadata(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
