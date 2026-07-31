from backend.config import config
from backend.ingestion.indexer import Indexer
from backend.retrieval.vector_store import VectorStore

store = VectorStore()
store.reset()

indexer = Indexer()

count = indexer.index_document(
    config.UPLOAD_DIR / "company_handbook.txt"
)

print(f"Indexed {count} chunks")

print("Database contains:", store.count())