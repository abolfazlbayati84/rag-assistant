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

    history = [
        message.model_dump()
        for message in request.history
    ]

    result = rag.ask(
        question=request.question,
        history=history,
        sources=request.sources,
    )

    return ChatResponse(
        answer=result["answer"],
        sources=[
            SourceChunk(**chunk)
            for chunk in result["sources"]
        ],
    )