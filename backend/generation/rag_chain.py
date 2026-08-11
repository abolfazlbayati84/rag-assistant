from backend.generation.llm import LLM
from backend.generation.prompt import (
    SYSTEM_PROMPT,
    build_user_prompt,
)
from backend.generation.question_rewriter import (
    QuestionRewriter,
)
from backend.retrieval.retriever import Retriever


class RAGChain:

    def __init__(self):

        self.retriever = Retriever()

        self.llm = LLM()

        self.rewriter = QuestionRewriter()

    def ask(
        self,
        question: str,
        history: list[dict],
        sources: list[str] | None = None,
    ) -> dict:

        standalone_question = self.rewriter.rewrite(
            question,
            history,
        )

        print(
            f"Standalone question: "
            f"{standalone_question}"
        )

        chunks = self.retriever.retrieve(
            question=standalone_question,
            sources=sources,
        )

        user_prompt = build_user_prompt(
            question=question,
            chunks=chunks,
            history=history,
        )

        answer = self.llm.generate(
            SYSTEM_PROMPT,
            user_prompt,
        )

        return {
            "answer": answer,
            "sources": chunks,
        }