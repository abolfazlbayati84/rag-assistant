from backend.config import config
from backend.ingestion.loader import load_document
from backend.ingestion.chunker import chunk_pages
from backend.ingestion.embedder import embed_chunks
from backend.retrieval.vector_store import VectorStore

pages = load_document(
    str(config.UPLOAD_DIR / "company_handbook.txt")
)

chunks = chunk_pages(pages)

embedded = embed_chunks(chunks)

store = VectorStore()

store.reset()

store.add_chunks(embedded)

print(store.count())