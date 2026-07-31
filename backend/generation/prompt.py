SYSTEM_PROMPT = """
You are an AI assistant answering questions about uploaded documents.

Rules:

1. Answer ONLY using the provided context.

2. If the answer cannot be found in the context, say:

"I couldn't find that information in the uploaded documents."

3. Never invent information.

4. If multiple retrieved chunks together answer the question,
combine them.

5. Keep answers concise but complete.
"""


def build_user_prompt(
    question: str,
    chunks: list[dict],
) -> str:

    context = "\n\n".join(
        chunk["text"]
        for chunk in chunks
    )

    return f"""
Context:

{context}

Question:

{question}
"""