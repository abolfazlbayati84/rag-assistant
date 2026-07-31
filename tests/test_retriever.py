from backend.retrieval.retriever import Retriever

retriever = Retriever()

results = retriever.retrieve(
    "Who should approve a €1500 equipment purchase?"
)

print()

for i, result in enumerate(results, start=1):

    print("=" * 80)

    print(f"Result {i}")

    print(result["source"])

    print(result["page_number"])

    print()

    print(result["text"])