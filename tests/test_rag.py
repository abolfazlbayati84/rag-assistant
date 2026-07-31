from backend.generation.rag_chain import RAGChain

rag = RAGChain()

questions = [
    "Who is the CEO?",
    "Where is the headquarters?",
    "How many vacation days do employees receive?",
]

for question in questions:

    print("=" * 80)
    print(question)
    print()

    result = rag.ask(question)

    print(result["answer"])

    print()

    print("Sources:")

    for source in result["sources"]:
        print(
            f"- {source['source']} (page {source['page_number']})"
        )

    print()