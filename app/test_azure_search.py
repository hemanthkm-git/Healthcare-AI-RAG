
import time

from app.azure_retriever import AzureRetriever


def main():

    retriever = AzureRetriever()

    query = "fractured leg"

    search_modes = [
        "vector",
        "keyword",
        "hybrid",
    ]

    print("=" * 60)
    print("AZURE AI SEARCH RETRIEVAL TEST")
    print("=" * 60)

    print("Clinical query:", query)

    for mode in search_modes:

        print("\n" + "=" * 60)
        print("SEARCH MODE:", mode.upper())
        print("=" * 60)

        start_time = time.perf_counter()

        results = retriever.retrieve(
            query=query,
            top_k=3,
            search_mode=mode,
        )

        latency = time.perf_counter() - start_time

        print("Results retrieved:", len(results))
        print("Latency:", round(latency, 3), "seconds")

        if not results:

            print("No matching clinical chunks found.")
            continue

        for rank, result in enumerate(results, start=1):

            print("\nRank:", rank)
            print("Document:", result["document"])
            print("Page:", result["page_number"])
            print("Chunk ID:", result["chunk_id"])

            score = result.get("score")

            print(
                "Search score:",
                round(score, 4)
                if score is not None else "N/A",
            )

            print("Clinical text:")
            print(result["text"])

            print("-" * 50)


if __name__ == "__main__":

    main()
