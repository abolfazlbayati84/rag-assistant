import chromadb

from backend.config import config


class VectorStore:
    """
    Wrapper around ChromaDB.
    """

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=str(config.CHROMA_DB_DIR)
        )

        self.collection = self.client.get_or_create_collection(
            name="documents"
        )

    def add_chunks(
        self,
        chunks: list[dict],
    ) -> None:

        self.collection.add(
            ids=[chunk["chunk_id"] for chunk in chunks],

            embeddings=[
                chunk["embedding"]
                for chunk in chunks
            ],

            documents=[
                chunk["text"]
                for chunk in chunks
            ],

            metadatas=[
                {
                    "page_number": chunk["page_number"],
                    "source": chunk["source"],
                }
                for chunk in chunks
            ],
        )

    def count(self) -> int:
        return self.collection.count()

    def reset(self):
        self.client.delete_collection("documents")

        self.collection = self.client.get_or_create_collection(
            name="documents"
        )