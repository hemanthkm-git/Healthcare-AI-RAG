
import time

from app.retrieval_provider import RetrievalProvider


def main():

    router = RetrievalProvider()

    question = "What medications are documented?"

    configurations = [
        ("faiss", "vector"),
        ("azure", "vector"),
        ("azure", "keyword"),
        ("azure", "hybrid"),
    ]

    print("=" * 60)
    print("RETRIEVAL PROVIDER ROUTER TEST")
    print("=" * 60)

    for provider, mode in configurations:

        print("\nProvider:", provider)
        print("Search mode:", mode)

        start = time.perf_counter()

        results = router.retrieve(
            query=question,
            top_k=3,
            provider=provider,
            search_mode=mode,
        )

        latency = time.perf_counter() - start

        print("Results:", len(results))
        print("Latency:", round(latency, 3), "seconds")

        for rank, result in enumerate(results, start=1):

            print(f"\nRank: {rank}")
            print("Document:", result["document"])
            print("Page:", result["page_number"])
            print("Chunk:", result["chunk_id"])
            print("Text:", result["text"])

        print("-" * 60)


if __name__ == "__main__":

    main()
