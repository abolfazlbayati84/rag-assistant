from fastapi import FastAPI

from backend.api.routes.chat import router as chat_router
from backend.api.routes.documents import router as documents_router
from backend.api.routes.upload import router as upload_router

app = FastAPI(
    title="RAG Project",
    version="1.0.0",
)

app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(documents_router)


@app.get("/")
async def root():
    return {
        "message": "RAG API is running."
    }