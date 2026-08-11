from backend.generation.llm import LLM


REWRITE_SYSTEM_PROMPT = """
You rewrite follow-up questions into standalone questions.

Rules:

1. Use the conversation history to resolve references like:
   - he
   - she
   - they
   - it
   - this
   - that

2. Preserve the original meaning.

3. If the question is already standalone,
return it unchanged.

Return ONLY the rewritten question.
""".strip()


class QuestionRewriter:

    def __init__(self):

        self.llm = LLM()

    def rewrite(
        self,
        question: str,
        history: list[dict],
    ) -> str:

        if not history:
            return question

        conversation = "\n".join(
            f"{m['role'].capitalize()}: {m['content']}"
            for m in history
        )

        prompt = f"""
Conversation:

{conversation}

Current Question:

{question}

Standalone Question:
"""

        rewritten = self.llm.generate(
            REWRITE_SYSTEM_PROMPT,
            prompt,
        )

        return rewritten.strip()