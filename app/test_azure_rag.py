
from app.azure_retriever import AzureRetriever

from app.rag import (
    build_context,
    generate_answer_with_metrics,
)


def main():

    retriever = AzureRetriever()

    question = "What medications are documented?"

    results = retriever.retrieve(
        query=question,
        top_k=3,
        search_mode="hybrid",
    )

    context = build_context(results)

    print("=" * 60)
    print("AZURE CLOUD RAG TEST")
    print("=" * 60)

    print("Retrieval provider: Azure AI Search")
    print("Search mode: Hybrid")
    print("Generation provider: Azure OpenAI")

    print("\nQuestion:", question)
    print("\nRetrieved context:")
    print(context)

    response = generate_answer_with_metrics(
        question=question,
        context=context,
        provider="azure",
    )

    print("\n" + "=" * 60)
    print("GENERATED CLINICAL ANSWER")
    print("=" * 60)

    print("Model:", response["model"])
    print("Answer:", response["answer"])

    print(
        "Generation latency:",
        response["latency_seconds"],
        "seconds",
    )

    print("Input tokens:", response["input_tokens"])
    print("Output tokens:", response["output_tokens"])

    print("\nRetrieved source references:")

    for result in results:

        print(
            f"- {result['document']} | "
            f"Page {result['page_number']} | "
            f"Chunk {result['chunk_id']}"
        )


if __name__ == "__main__":

    main()
