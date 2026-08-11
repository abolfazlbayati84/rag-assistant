from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    question: str
    history: list[ChatMessage] = Field(
        default_factory=list
    )
    sources: list[str] = Field(
        default_factory=list
    )


class SourceChunk(BaseModel):
    source: str
    page_number: int
    text: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[SourceChunk]


class UploadResponse(BaseModel):
    message: str
    chunks: int


class DocumentsResponse(BaseModel):
    documents: list[str]


class DeleteResponse(BaseModel):
    message: str