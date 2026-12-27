import logging
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from app.dependencies.llm import get_llm_provider
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.llm.base import LLMError, LLMProvider

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest, provider: Annotated[LLMProvider, Depends(get_llm_provider)]
):
    try:
        return await provider.generate(request.message)
    except LLMError:
        logger.exception("LLM request failed")
        raise HTTPException(status_code=502, detail="AI provider request failed.")
