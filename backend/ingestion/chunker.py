from langchain_text_splitters import RecursiveCharacterTextSplitter

from backend.config import config

import uuid


def chunk_pages(pages: list[dict]) -> list[dict]:
    """
    Split document pages into overlapping chunks while
    preserving metadata.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
    )

    chunks = []

    for page in pages:

        splits = splitter.split_text(page["text"])

        for i, chunk in enumerate(splits):

            chunks.append(
                {
                    "text": chunk,
                    "page_number": page["page_number"],
                    "source": page["source"],
                    "chunk_id": str(uuid.uuid4()),
                }
            )

    return chunks