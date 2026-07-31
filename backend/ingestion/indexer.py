from pathlib import Path

from backend.ingestion.loader import load_document
from backend.ingestion.chunker import chunk_pages
from backend.ingestion.embedder import embed_chunks
from backend.retrieval.vector_store import VectorStore


class Indexer:
    """
    Responsible for indexing uploaded documents.
    """

    def __init__(self):
        self.vector_store = VectorStore()

    def index_document(self, file_path: str | Path) -> int:
        """
        Load, chunk, embed and store a document.

        Returns:
            Number of indexed chunks.
        """

        source_name = Path(file_path).name

        # Remove previous version if it exists
        self.vector_store.delete_by_source(source_name)

        pages = load_document(str(file_path))

        chunks = chunk_pages(pages)

        embedded_chunks = embed_chunks(chunks)

        self.vector_store.add_chunks(embedded_chunks)

        return len(embedded_chunks)