from backend.client import get_client
from backend.config import config
from backend.retrieval.vector_store import VectorStore


class Retriever:

    def __init__(self):

        self.client = get_client()

        self.vector_store = VectorStore()

    def retrieve(
        self,
        question: str,
        k: int | None = None,
        sources: list[str] | None = None,
    ) -> list[dict]:

        if self.vector_store.count() == 0:
            raise ValueError(
                "Vector database is empty."
            )

        if k is None:
            k = config.TOP_K

        response = self.client.embeddings.create(
            model=config.EMBEDDING_MODEL,
            input=question,
        )

        query_embedding = response.data[0].embedding

        return self.vector_store.search(
            query_embedding=query_embedding,
            k=k,
            sources=sources,
        )