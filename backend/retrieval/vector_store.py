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
            ids=[
                chunk["chunk_id"]
                for chunk in chunks
            ],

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

    def search(
        self,
        query_embedding: list[float],
        k: int = 5,
        sources: list[str] | None = None,
    ) -> list[dict]:

        query_parameters = {
            "query_embeddings": [query_embedding],
            "n_results": k,
        }

        if sources:

            query_parameters["where"] = {
                "source": {
                    "$in": sources
                }
            }

        results = self.collection.query(
            **query_parameters
        )

        retrieved = []

        for document, metadata in zip(
            results["documents"][0],
            results["metadatas"][0],
        ):

            retrieved.append(
                {
                    "text": document,
                    "page_number": metadata["page_number"],
                    "source": metadata["source"],
                }
            )

        return retrieved

    def count(self) -> int:
        return self.collection.count()

    def reset(self):

        self.client.delete_collection("documents")

        self.collection = self.client.get_or_create_collection(
            name="documents"
        )

    def delete_by_source(
        self,
        source: str,
    ) -> None:

        self.collection.delete(
            where={
                "source": source,
            }
        )

    def delete_all(self) -> None:
        """
        Delete all indexed documents.
        """

        self.client.delete_collection(
            "documents"
        )

        self.collection = self.client.get_or_create_collection(
            name="documents"
        )

    def get_sources(self) -> list[str]:

        data = self.collection.get(
            include=["metadatas"]
        )

        return sorted(
            {
                metadata["source"]
                for metadata in data["metadatas"]
            }
        )