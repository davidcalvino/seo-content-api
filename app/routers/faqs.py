from fastapi import APIRouter, HTTPException
from app.models.faqs import FAQRequest, FAQResponse
from app.services.faqs import extract_faqs
from typing import Any

router = APIRouter()

@router.post("/extract", response_model=FAQResponse)
async def get_faqs(request: FAQRequest) -> Any:
    try:
        result = await extract_faqs(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
