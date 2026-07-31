from backend.generation.llm import LLM
from backend.generation.prompt import (
    SYSTEM_PROMPT,
    build_user_prompt,
)
from backend.retrieval.retriever import Retriever


class RAGChain:

    def __init__(self):

        self.retriever = Retriever()

        self.llm = LLM()

    def ask(
        self,
        question: str,
    ) -> dict:

        chunks = self.retriever.retrieve(question)

        user_prompt = build_user_prompt(
            question,
            chunks,
        )

        answer = self.llm.generate(
            SYSTEM_PROMPT,
            user_prompt,
        )

        return {
            "answer": answer,
            "sources": chunks,
        }