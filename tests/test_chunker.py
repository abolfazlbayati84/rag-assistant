from backend.config import config
from backend.ingestion.loader import load_document
from backend.ingestion.chunker import chunk_pages

pages = load_document(str(config.UPLOAD_DIR / "RAG_Project_Documentation.pdf"))

chunks = chunk_pages(pages)

print(f"Pages : {len(pages)}")
print(f"Chunks: {len(chunks)}")

print()

for chunk in chunks:
    print("=" * 80)
    print(chunk["chunk_id"])
    print(chunk["text"])