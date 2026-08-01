from pathlib import Path

from fastapi import APIRouter, HTTPException

from backend.api.dependencies import vector_store
from backend.api.schemas import (
    DocumentsResponse,
    DeleteResponse,
)
from backend.config import config


router = APIRouter()


@router.get(
    "/documents",
    response_model=DocumentsResponse,
)
async def documents():

    return DocumentsResponse(
        documents=vector_store.get_sources()
    )


@router.delete(
    "/documents/{filename}",
    response_model=DeleteResponse,
)
async def delete_document(
    filename: str,
):

    file_path = config.UPLOAD_DIR / filename


    # Remove vectors
    vector_store.delete_by_source(
        filename
    )


    # Remove original file
    if file_path.exists():

        file_path.unlink()


    return DeleteResponse(
        message=f"{filename} deleted successfully."
    )


@router.delete(
    "/documents",
    response_model=DeleteResponse,
)
async def delete_all_documents():

    # Remove all vectors
    vector_store.delete_all()


    # Remove uploaded files
    if config.UPLOAD_DIR.exists():

        for file in config.UPLOAD_DIR.iterdir():

            if file.is_file():
                file.unlink()


    return DeleteResponse(
        message="All documents deleted successfully."
    )