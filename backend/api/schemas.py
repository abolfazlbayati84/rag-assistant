from pydantic import BaseModel


class ChatRequest(BaseModel):
    question: str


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