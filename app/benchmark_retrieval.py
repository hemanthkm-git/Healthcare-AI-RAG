
import json
import time

from pathlib import Path
from statistics import mean

from app.retrieval_provider import RetrievalProvider


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_FILE = (
    PROJECT_ROOT
    / "data"
    / "retrieval_golden_dataset.json"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "retrieval_benchmark_results.json"
)

SUMMARY_FILE = (
    PROJECT_ROOT
    / "data"
    / "retrieval_benchmark_summary.json"
)

TOP_K = 3

CONFIGURATIONS = [
    ("faiss", "vector"),
    ("azure", "vector"),
    ("azure", "keyword"),
    ("azure", "hybrid"),
]


def chunk_key(chunk):

    return (
        str(chunk["document"]),
        int(chunk["page_number"]),
        str(chunk["chunk_id"]),
    )


def validate_dataset(dataset):

    for case in dataset:

        if (
            case["answerable"]
            and not case["relevant_chunks"]
        ):

            raise ValueError(
                f"{case['id']} has no golden relevance labels. "
                f"Complete manual annotation first."
            )

        if (
            not case["answerable"]
            and case["relevant_chunks"]
        ):

            raise ValueError(
                f"{case['id']} is unanswerable "
                f"but contains relevant chunk labels."
            )


def calculate_metrics(
    retrieved,
    relevant_chunks,
    top_k,
):

    relevant = {
        chunk_key(chunk)
        for chunk in relevant_chunks
    }

    retrieved_keys = [
        chunk_key(chunk)
        for chunk in retrieved[:top_k]
    ]

    matched = (
        set(retrieved_keys) & relevant
    )

    true_positives = len(matched)

    precision = true_positives / top_k

    recall = (
        true_positives / len(relevant)
        if relevant else None
    )

    reciprocal_rank = 0.0

    for rank, key in enumerate(
        retrieved_keys,
        start=1,
    ):

        if key in relevant:

            reciprocal_rank = 1 / rank
            break

    hit = int(true_positives > 0)

    return {
        "precision_at_k": precision,
        "recall_at_k": recall,
        "reciprocal_rank": reciprocal_rank,
        "hit": hit,
        "relevant_retrieved": true_positives,
    }


def main():

    with open(
        DATASET_FILE,
        encoding="utf-8",
    ) as file:

        dataset = json.load(file)

    validate_dataset(dataset)

    router = RetrievalProvider()

    results = []
    summaries = []

    print("=" * 60)
    print("CLINICAL RETRIEVAL BENCHMARK")
    print("=" * 60)

    print("Evaluation questions:", len(dataset))
    print("Top K:", TOP_K)

    for provider, mode in CONFIGURATIONS:

        configuration = f"{provider}_{mode}"

        print("\n" + "=" * 60)
        print("CONFIGURATION:", configuration)
        print("=" * 60)

        # Warm up the retrieval provider before timing.
        router.retrieve(
            query="clinical documentation",
            top_k=TOP_K,
            provider=provider,
            search_mode=mode,
        )

        configuration_results = []

        for case in dataset:

            question = case["question"]

            start = time.perf_counter()

            retrieved = router.retrieve(
                query=question,
                top_k=TOP_K,
                provider=provider,
                search_mode=mode,
            )

            latency = time.perf_counter() - start

            result = {
                "test_id": case["id"],
                "question": question,
                "configuration": configuration,
                "answerable": case["answerable"],
                "retrieved_count": len(retrieved),
                "latency_seconds": round(latency, 4),
                "retrieved_chunks": retrieved,
            }

            if case["answerable"]:

                metrics = calculate_metrics(
                    retrieved,
                    case["relevant_chunks"],
                    TOP_K,
                )

                result.update(metrics)

            else:

                # Standard recall and ranking metrics
                # are not meaningful without relevant items.
                result.update({
                    "precision_at_k": None,
                    "recall_at_k": None,
                    "reciprocal_rank": None,
                    "hit": None,
                    "returned_chunks_for_unanswerable": (
                        len(retrieved) > 0
                    ),
                })

            configuration_results.append(result)
            results.append(result)

            print("\nTest:", case["id"])
            print("Question:", question)
            print("Retrieved:", len(retrieved))
            print("Latency:", round(latency, 4))

            if case["answerable"]:

                print(
                    "Precision:",
                    round(result["precision_at_k"], 4),
                )

                print(
                    "Recall:",
                    round(result["recall_at_k"], 4),
                )

                print(
                    "Reciprocal Rank:",
                    round(result["reciprocal_rank"], 4),
                )

            else:

                print(
                    "Unanswerable question - "
                    "generation abstention tested separately."
                )

        answerable_results = [
            result
            for result in configuration_results
            if result["answerable"]
        ]

        unanswerable_results = [
            result
            for result in configuration_results
            if not result["answerable"]
        ]

        summary = {
            "configuration": configuration,
            "top_k": TOP_K,
            "answerable_questions": len(
                answerable_results
            ),
            "unanswerable_questions": len(
                unanswerable_results
            ),
            "precision_at_k": round(
                mean(
                    r["precision_at_k"]
                    for r in answerable_results
                ), 4
            ),
            "recall_at_k": round(
                mean(
                    r["recall_at_k"]
                    for r in answerable_results
                ), 4
            ),
            "mrr": round(
                mean(
                    r["reciprocal_rank"]
                    for r in answerable_results
                ), 4
            ),
            "hit_rate": round(
                mean(
                    r["hit"]
                    for r in answerable_results
                ), 4
            ),
            "average_latency_seconds": round(
                mean(
                    r["latency_seconds"]
                    for r in configuration_results
                ), 4
            ),
            "unanswerable_queries_with_results": sum(
                r["returned_chunks_for_unanswerable"]
                for r in unanswerable_results
            ),
        }

        summaries.append(summary)

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False,
        )

    with open(
        SUMMARY_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            summaries,
            file,
            indent=4,
        )

    print("\n" + "=" * 60)
    print("RETRIEVAL BENCHMARK SUMMARY")
    print("=" * 60)

    for summary in summaries:

        print("\n", summary["configuration"])

        print(
            "Precision@K:",
            summary["precision_at_k"],
        )

        print(
            "Recall@K:",
            summary["recall_at_k"],
        )

        print("MRR:", summary["mrr"])

        print("Hit Rate:", summary["hit_rate"])

        print(
            "Average Latency:",
            summary["average_latency_seconds"],
            "seconds",
        )

        print(
            "Unanswerable Queries With Results:",
            summary["unanswerable_queries_with_results"],
        )

    print("\nDetailed results:", OUTPUT_FILE)
    print("Summary:", SUMMARY_FILE)


if __name__ == "__main__":

    main()
