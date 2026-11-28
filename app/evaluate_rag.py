
import json
from pathlib import Path

from rag import build_context, generate_answer
from app.retriever import Retriever


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_FILE = PROJECT_ROOT / "data" / "evaluation_questions.json"
CHUNKS_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "sample_clinical_note.json"
)

TOP_K = 3


def load_dataset(file_path: Path) -> list[dict]:
    """Load evaluation questions from JSON."""

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def evaluate_retrieval(
    results: list[dict],
    expected_evidence: list[str],
) -> bool:
    """
    Check whether expected evidence appears
    in the retrieved chunks.
    """

    retrieved_text = " ".join(
        result["text"] for result in results
    ).lower()

    if not expected_evidence:
        # No expected evidence means the question
        # should not have a documented answer.
        return True

    return all(
        term.lower() in retrieved_text
        for term in expected_evidence
    )


def evaluate_answer(
    answer: str,
    expected_terms: list[str],
    should_abstain: bool,
) -> bool:
    """
    Apply simple checks to the generated answer.

    These checks are useful for initial testing,
    but they do not prove clinical correctness.
    """

    answer_lower = answer.lower()

    if should_abstain:
        abstention_phrases = [
            "could not find",
            "not found",
            "not provided",
            "not documented",
            "not enough information",
            "does not contain",
            "unable to determine",
        ]

        return any(
            phrase in answer_lower
            for phrase in abstention_phrases
        )

    return all(
        term.lower() in answer_lower
        for term in expected_terms
    )


def main():
    print("Loading evaluation dataset...")

    dataset = load_dataset(DATASET_FILE)

    print("Loading retriever...")
    retriever = Retriever(str(CHUNKS_FILE))

    retrieval_passes = 0
    answer_check_passes = 0
    manual_reviews = 0

    print("\nStarting RAG evaluation...\n")

    for test_case in dataset:
        question = test_case["question"]

        results = retriever.retrieve(
            question,
            top_k=TOP_K,
        )

        context = build_context(results)

        answer = generate_answer(
            question,
            context,
        )

        retrieval_pass = evaluate_retrieval(
            results,
            test_case["expected_evidence"],
        )

        answer_pass = evaluate_answer(
            answer,
            test_case["expected_answer_terms"],
            test_case["should_abstain"],
        )

        retrieval_passes += int(retrieval_pass)
        answer_check_passes += int(answer_pass)
        manual_reviews += 1

        print("=" * 60)
        print(f"Test ID: {test_case['id']}")
        print(f"Question: {question}")

        print("\nRetrieved evidence:")
        for result in results:
            print(
                f"- {result['document']}, "
                f"page {result['page_number']}, "
                f"chunk {result['chunk_id']}"
            )
            print(result["text"])

        print("\nGenerated answer:")
        print(answer)

        print("\nAutomated checks:")
        print(
            "Retrieval evidence:",
            "PASS" if retrieval_pass else "FAIL",
        )
        print(
            "Answer heuristic:",
            "PASS" if answer_pass else "FAIL",
        )
        print("Clinical correctness: MANUAL REVIEW REQUIRED")

    total = len(dataset)

    print("\n" + "=" * 60)
    print("EVALUATION SUMMARY")
    print("=" * 60)
    print(f"Total test cases: {total}")
    print(
        f"Retrieval evidence pass rate: "
        f"{retrieval_passes}/{total} "
        f"({retrieval_passes / total:.1%})"
    )
    print(
        f"Answer heuristic pass rate: "
        f"{answer_check_passes}/{total} "
        f"({answer_check_passes / total:.1%})"
    )
    print(f"Answers requiring manual review: {manual_reviews}")


if __name__ == "__main__":
    main()