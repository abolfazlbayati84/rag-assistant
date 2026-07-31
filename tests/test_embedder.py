from backend.config import config
from backend.ingestion.loader import load_document
from backend.ingestion.chunker import chunk_pages
from backend.ingestion.embedder import embed_chunks

pages = load_document(
    str(config.UPLOAD_DIR / "sample.txt")
)

chunks = chunk_pages(pages)

embedded = embed_chunks(chunks)

print("Chunks:", len(embedded))

print()

print("Embedding dimension:")

print(len(embedded[0]["embedding"]))