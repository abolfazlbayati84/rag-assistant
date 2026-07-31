from backend.client import get_client
from backend.config import config


def embed_chunks(chunks: list[dict]) -> list[dict]:
    """
    Generate embeddings for document chunks.

    Returns the same chunks enriched with an
    'embedding' field.
    """

    if not chunks:
        return []

    client = get_client()

    texts = [chunk["text"] for chunk in chunks]

    response = client.embeddings.create(
        model=config.EMBEDDING_MODEL,
        input=texts,
    )

    embedded_chunks = []

    for chunk, embedding in zip(chunks, response.data):

        new_chunk = chunk.copy()

        new_chunk["embedding"] = embedding.embedding

        embedded_chunks.append(new_chunk)

    return embedded_chunks