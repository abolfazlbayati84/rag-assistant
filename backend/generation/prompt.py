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

6. Use the conversation history only to understand references
like "he", "she", "it", or "that". Never use history as a
source of factual information. The retrieved context is the
only source of truth.
"""


def build_user_prompt(
    question: str,
    chunks: list[dict],
    history: list[dict],
) -> str:

    context = "\n\n".join(
        chunk["text"]
        for chunk in chunks
    )

    if history:

        conversation = "\n".join(
            f"{message['role'].capitalize()}: {message['content']}"
            for message in history
        )

    else:

        conversation = "No previous conversation."

    return f"""
Conversation History:

{conversation}

Retrieved Context:

{context}

Current User Question:

{question}
"""