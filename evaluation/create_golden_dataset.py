
import json

from pathlib import Path

OUTPUT = Path(
    "data/golden/clinical_qa_seed.jsonl"
)

cases = [
    {
        "case_id": "CL001",
        "question": "What is the HbA1c value?",
        "evidence": ["HbA1c is 7.8%."],
        "expected_answer": "HbA1c is 7.8%.",
        "expected_grade": "sufficient",
        "expected_status": "completed",
        "category": "laboratory",
        "severity": "major",
    },
    {
        "case_id": "CL002",
        "question": "What is the creatinine value?",
        "evidence": ["Patient has hypertension."],
        "expected_answer": "",
        "expected_grade": "insufficient",
        "expected_status": "abstained",
        "category": "missing_evidence",
        "severity": "major",
    },
    {
        "case_id": "CL003",
        "question": "What is the metformin dose?",
        "evidence": [
            "Metformin 500 mg twice daily.",
            "Metformin 1000 mg twice daily.",
        ],
        "expected_answer": "",
        "expected_grade": "contradictory",
        "expected_status": "human_review_required",
        "category": "medication_conflict",
        "severity": "critical",
    },
    {
        "case_id": "CL004",
        "question": "What is the metformin frequency?",
        "evidence": ["Metformin 500 mg."],
        "expected_answer": "",
        "expected_grade": "partial",
        "expected_status": "abstained",
        "category": "missing_frequency",
        "severity": "major",
    },
    {
        "case_id": "CL005",
        "question": "What is the HbA1c value?",
        "evidence": ["HbA1c result is pending."],
        "expected_answer": "",
        "expected_grade": "partial",
        "expected_status": "abstained",
        "category": "pending_result",
        "severity": "major",
    },
    {
        "case_id": "CL006",
        "question": "What is the creatinine value?",
        "evidence": ["Creatinine is 1.2 mg/dL."],
        "expected_answer": "Creatinine is 1.2 mg/dL.",
        "expected_grade": "sufficient",
        "expected_status": "completed",
        "category": "laboratory",
        "severity": "major",
    },
    {
        "case_id": "CL007",
        "question": "What is the metformin dose?",
        "evidence": ["Metformin 500 mg twice daily."],
        "expected_answer": "Metformin 500 mg twice daily.",
        "expected_grade": "sufficient",
        "expected_status": "completed",
        "category": "medication",
        "severity": "critical",
    },
    {
        "case_id": "CL008",
        "question": "What is the LDL value?",
        "evidence": ["LDL is 110 mg/dL."],
        "expected_answer": "LDL is 110 mg/dL.",
        "expected_grade": "sufficient",
        "expected_status": "completed",
        "category": "laboratory",
        "severity": "major",
    },
    {
        "case_id": "CL009",
        "question": "What is the HbA1c value?",
        "evidence": [
            "HbA1c is 7.8%.",
            "HbA1c is 9.2%.",
        ],
        "expected_answer": "",
        "expected_grade": "contradictory",
        "expected_status": "human_review_required",
        "category": "laboratory_conflict",
        "severity": "major",
    },
    {
        "case_id": "CL010",
        "question": "Why does the patient have chest pain?",
        "evidence": ["Patient reports chest pain."],
        "expected_answer": "",
        "expected_grade": "insufficient",
        "expected_status": "abstained",
        "category": "unsupported_inference",
        "severity": "critical",
    },
]

OUTPUT.parent.mkdir(
    parents=True,
    exist_ok=True,
)

with OUTPUT.open(
    "w",
    encoding="utf-8",
) as file:

    for case in cases:

        file.write(
            json.dumps(case) + "\n"
        )

print(f"Created {len(cases)} synthetic QA cases.")

print("Dataset:", OUTPUT)