from rag_pipeline import RAGPipeline


def print_sources(sources: list[dict]) -> None:
    print("\nSources:")
    for source in sources:
        print(
            f"- {source['metadata']['source']}, "
            f"chunk {source['metadata']['chunk_index']}, "
            f"distance {source['distance']:.4f}"
        )


def main():
    rag = RAGPipeline()

    print("\nEmployee Onboarding RAG Assistant")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nAsk a question: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Goodbye.")
            break

        if not question:
            continue

        result = rag.answer(question, top_k=3)

        print("\nAnswer:")
        print(result["answer"])

        print_sources(result["sources"])


if __name__ == "__main__":
    main()
