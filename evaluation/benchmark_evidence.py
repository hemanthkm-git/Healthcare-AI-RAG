
import csv
import json
import time

from pathlib import Path

from app.agentic.evidence_grader import (
    grade_evidence,
)

DATASET = Path(
    "data/golden/clinical_qa_seed.jsonl"
)

OUTPUT = Path(
    "reports/evidence_benchmark.csv"
)

def main():

    cases = [
        json.loads(line)
        for line in DATASET.read_text(
            encoding="utf-8"
        ).splitlines()
        if line.strip()
    ]

    results = []

    for case in cases:

        start = time.perf_counter()

        result = grade_evidence(
            question=case["question"],
            retrieved_chunks=case["evidence"],
        )

        latency = time.perf_counter() - start

        actual = result["evidence_grade"]

        passed = actual == case["expected_grade"]

        results.append({
            "case_id": case["case_id"],
            "category": case["category"],
            "expected_grade": case["expected_grade"],
            "actual_grade": actual,
            "passed": passed,
            "latency_seconds": latency,
        })

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with OUTPUT.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0]),
        )

        writer.writeheader()
        writer.writerows(results)

    passed = sum(
        row["passed"]
        for row in results
    )

    print("Total cases:", len(results))

    print("Passed:", passed)

    print(
        "Evidence grading accuracy:",
        round(passed / len(results) * 100, 2),
        "%",
    )

    print("Report:", OUTPUT)

if __name__ == "__main__":
    main()