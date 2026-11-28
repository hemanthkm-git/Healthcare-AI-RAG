
import json
from pathlib import Path

from app.retriever import Retriever
from app.rag import (
    build_context,
    generate_answer_with_metrics,
)


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_FILE = (
    PROJECT_ROOT / "data" / "evaluation_questions.json"
)

CHUNKS_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "sample_clinical_note.json"
)

OUTPUT_FILE = (
    PROJECT_ROOT / "data" / "benchmark_results.json"
)

PROVIDERS = ["ollama", "azure"]


def evaluate_answer(answer: str, test_case: dict) -> bool:

    answer_lower = answer.lower()

    if test_case["should_abstain"]:

        phrases = [
            "not documented",
            "not provided",
            "not found",
            "could not find",
            "not enough information",
            "unable to determine",
            "does not contain",
        ]

        return any(
            phrase in answer_lower
            for phrase in phrases
        )

    return all(
        term.lower() in answer_lower
        for term in test_case["expected_answer_terms"]
    )


def main():

    with open(DATASET_FILE, encoding="utf-8") as file:
        dataset = json.load(file)

    retriever = Retriever(str(CHUNKS_FILE))

    benchmark_results = []

    for test_case in dataset:

        question = test_case["question"]

        retrieved = retriever.retrieve(
            question,
            top_k=3,
        )

        context = build_context(retrieved)

        for provider in PROVIDERS:

            print("\n" + "=" * 60)
            print("Test:", test_case["id"])
            print("Provider:", provider)
            print("Question:", question)

            try:

                result = generate_answer_with_metrics(
                    question,
                    context,
                    provider=provider,
                )

                result["test_id"] = test_case["id"]
                result["question"] = question
                result["retrieved_context"] = context

                result["heuristic_pass"] = evaluate_answer(
                    result["answer"],
                    test_case,
                )

                result["manual_review"] = "Pending"
                result["status"] = "success"

                benchmark_results.append(result)

                print("Answer:", result["answer"])
                print("Latency:", result["latency_seconds"])
                print("Input tokens:", result["input_tokens"])
                print("Output tokens:", result["output_tokens"])
                print("Heuristic pass:", result["heuristic_pass"])

            except Exception as error:

                print("Request failed:", type(error).__name__)

                benchmark_results.append({
                    "test_id": test_case["id"],
                    "provider": provider,
                    "status": "error",
                    "error_type": type(error).__name__,
                })

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            benchmark_results,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print("\n" + "=" * 60)
    print("MODEL BENCHMARK SUMMARY")
    print("=" * 60)

    for provider in PROVIDERS:

        successful = [
            result
            for result in benchmark_results
            if result["provider"] == provider
            and result["status"] == "success"
        ]

        if not successful:
            print(provider, ": No successful responses")
            continue

        passed = sum(
            result["heuristic_pass"]
            for result in successful
        )

        average_latency = sum(
            result["latency_seconds"]
            for result in successful
        ) / len(successful)

        print("\nProvider:", provider)
        print("Total tests:", len(dataset))
        print("Successful requests:", len(successful))
        print("Failed requests:", len(dataset) - len(successful))
        print("Heuristic passes:", passed)
        print(
            "Average latency:",
            round(average_latency, 2),
            "seconds",
        )

    print("\nResults saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
