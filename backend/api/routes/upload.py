from pathlib import Path
import shutil

from fastapi import APIRouter, File, UploadFile, HTTPException

from backend.api.dependencies import indexer
from backend.api.schemas import UploadResponse
from backend.config import config


router = APIRouter()


@router.post(
    "/upload",
    response_model=UploadResponse,
)
async def upload_document(
    file: UploadFile = File(...),
):
    """
    Upload and index a document.
    """

    # -----------------------------
    # Validate file name
    # -----------------------------

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="File name is missing.",
        )


    # -----------------------------
    # Validate extension
    # -----------------------------

    extension = Path(file.filename).suffix.lower()

    if extension not in config.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Unsupported file type: {extension}. "
                f"Allowed types are: "
                f"{', '.join(config.ALLOWED_EXTENSIONS)}"
            ),
        )


    # -----------------------------
    # Validate file content
    # -----------------------------

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty.",
        )


    # -----------------------------
    # Save uploaded file
    # -----------------------------

    destination = config.UPLOAD_DIR / file.filename

    config.UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    with destination.open("wb") as buffer:
        buffer.write(content)


    # -----------------------------
    # Index document
    # -----------------------------

    try:

        chunks = indexer.index_document(
            destination
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Document indexing failed: {str(e)}",
        )


    return UploadResponse(
        message="Document indexed successfully.",
        chunks=chunks,
    )