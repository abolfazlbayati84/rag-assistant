from fastapi import APIRouter

from backend.api.dependencies import rag
from backend.api.schemas import (
    ChatRequest,
    ChatResponse,
    SourceChunk,
)

router = APIRouter()


@router.post(
    "/chat",
    response_model=ChatResponse,
)
async def chat(
    request: ChatRequest,
):

    result = rag.ask(request.question)

    return ChatResponse(
        answer=result["answer"],
        sources=[
            SourceChunk(**chunk)
            for chunk in result["sources"]
        ],
    )