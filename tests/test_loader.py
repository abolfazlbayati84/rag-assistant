from pathlib import Path

from backend.config import config
from backend.ingestion.loader import load_document

sample_file = config.UPLOAD_DIR / "RAG_Project_Documentation.pdf"

pages = load_document(str(sample_file))

print(len(pages))

print(pages[0]["text"][:500])