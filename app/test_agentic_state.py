
"""
Healthcare-AI-RAG
Phase 10 - Stage 2
Step 17: Agent state validation

Uses synthetic clinical data only.
No retrieval or LLM API calls.
"""

import json
import unittest

from app.agentic.state import (
    ClinicalRAGState,
    create_stage2_defaults,
)


class TestClinicalRAGState(unittest.TestCase):

    def test_existing_state_fields(self):
        existing_fields = [
            "question",
            "retrieval_query",
            "question_type",
            "retrieval_provider",
            "search_mode",
            "llm_provider",
            "top_k",
            "retrieved_chunks",
            "context",
            "evidence_sufficient",
            "retry_count",
            "max_retries",
            "answer",
            "grounded",
            "requires_human_review",
            "workflow_status",
            "execution_trace",
        ]

        schema = ClinicalRAGState.__annotations__

        for field in existing_fields:
            with self.subTest(field=field):
                self.assertIn(field, schema)

    def test_stage2_schema(self):
        new_fields = [
            "evidence_grade",
            "evidence_score",
            "relevant_chunk_count",
            "evidence_conflicts",
            "missing_information",
            "rewritten_query",
            "query_history",
            "rewrite_reason",
            "groundedness_score",
            "unsupported_claims",
            "citations",
            "review_reason",
            "review_status",
            "error_message",
            "total_latency_seconds",
            "llm_call_count",
            "retrieval_call_count",
        ]

        schema = ClinicalRAGState.__annotations__

        for field in new_fields:
            with self.subTest(field=field):
                self.assertIn(field, schema)

    def test_default_values(self):
        state = create_stage2_defaults()

        self.assertEqual(
            state["evidence_grade"],
            "not_evaluated",
        )

        self.assertEqual(state["evidence_score"], 0.0)
        self.assertFalse(state["evidence_sufficient"])
        self.assertEqual(state["retry_count"], 0)
        self.assertEqual(state["max_retries"], 2)
        self.assertEqual(state["llm_call_count"], 0)
        self.assertEqual(state["retrieval_call_count"], 0)
        self.assertFalse(state["grounded"])
        self.assertFalse(state["requires_human_review"])

    def test_defaults_match_schema(self):
        state = create_stage2_defaults()

        schema = ClinicalRAGState.__annotations__

        for field in state:
            with self.subTest(field=field):
                self.assertIn(field, schema)

    def test_sufficient_evidence_state(self):
        state = create_stage2_defaults()

        state.update({
            "question": (
                "What is the patient's documented HbA1c?"
            ),
            "retrieval_query": "HbA1c laboratory result",
            "context": (
                "Synthetic clinical note: "
                "HbA1c is documented as 7.8%."
            ),
            "evidence_grade": "sufficient",
            "evidence_score": 0.95,
            "evidence_sufficient": True,
            "relevant_chunk_count": 1,
            "evidence_reason": (
                "The requested laboratory value "
                "is explicitly documented."
            ),
        })

        self.assertTrue(state["evidence_sufficient"])
        self.assertEqual(
            state["evidence_grade"],
            "sufficient",
        )
        self.assertGreaterEqual(
            state["evidence_score"],
            0.80,
        )

    def test_insufficient_evidence_state(self):
        state = create_stage2_defaults()

        state.update({
            "question": (
                "What is the serum creatinine level?"
            ),
            "context": (
                "Synthetic note: "
                "Patient has hypertension."
            ),
            "evidence_grade": "insufficient",
            "evidence_score": 0.10,
            "evidence_sufficient": False,
            "missing_information": [
                "Serum creatinine value"
            ],
        })

        self.assertFalse(state["evidence_sufficient"])
        self.assertEqual(
            state["evidence_grade"],
            "insufficient",
        )
        self.assertIn(
            "Serum creatinine value",
            state["missing_information"],
        )

    def test_contradictory_evidence_state(self):
        state = create_stage2_defaults()

        state.update({
            "question": (
                "What is the current metformin dosage?"
            ),
            "evidence_grade": "contradictory",
            "evidence_sufficient": False,
            "evidence_conflicts": [
                "Note A: metformin 500 mg twice daily",
                "Note B: metformin 1000 mg twice daily",
            ],
            "requires_human_review": True,
            "review_status": "pending",
            "review_reason": (
                "Unresolved medication dosage conflict"
            ),
        })

        self.assertTrue(
            state["requires_human_review"]
        )
        self.assertEqual(
            state["review_status"],
            "pending",
        )
        self.assertEqual(
            len(state["evidence_conflicts"]),
            2,
        )

    def test_state_isolation(self):
        state_one = create_stage2_defaults()
        state_two = create_stage2_defaults()

        state_one["query_history"].append(
            "Synthetic patient A query"
        )

        state_one["evidence_conflicts"].append(
            "Synthetic medication conflict"
        )

        self.assertEqual(
            state_two["query_history"],
            [],
        )

        self.assertEqual(
            state_two["evidence_conflicts"],
            [],
        )

    def test_json_serialization(self):
        state = create_stage2_defaults()

        state["question"] = "Synthetic clinical query"

        serialized = json.dumps(state)
        restored = json.loads(serialized)

        self.assertEqual(restored, state)


if __name__ == "__main__":

    print("=" * 60)
    print("Healthcare-AI-RAG")
    print("Phase 10 - Stage 2 - Step 17")
    print("Clinical Agent State Validation")
    print("=" * 60)

    unittest.main(verbosity=2)
