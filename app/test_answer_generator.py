
import json
import unittest

from app.agentic.answer_generator import (
    create_answer_generation_node,
    parse_model_output,
    build_sources,
)

def make_state(**overrides):

    state = {
        "question": "What is the HbA1c value?",
        "retrieved_chunks": [
            "HbA1c is 7.8%."
        ],
        "evidence_grade": "sufficient",
        "evidence_sufficient": True,
        "requires_human_review": False,
        "llm_provider": "ollama",
        "llm_call_count": 0,
    }

    state.update(overrides)

    return state

def mock_generate(prompt, provider):

    return json.dumps({
        "status": "answered",
        "answer": "The HbA1c value is 7.8%.",
        "source_ids": ["S1"],
    })

class TestAnswerGenerator(unittest.TestCase):

    def test_success(self):

        node = create_answer_generation_node(
            mock_generate
        )

        result = node(make_state())

        self.assertEqual(
            result["generation_status"],
            "completed",
        )

        self.assertIn(
            "7.8%",
            result["provisional_answer"],
        )

        self.assertEqual(result["answer"], "")

        self.assertFalse(result["grounded"])

        self.assertEqual(result["llm_call_count"], 1)

    def test_insufficient_evidence(self):

        node = create_answer_generation_node(
            mock_generate
        )

        result = node(make_state(
            evidence_grade="insufficient",
            evidence_sufficient=False,
        ))

        self.assertEqual(
            result["generation_status"],
            "failed",
        )

        self.assertEqual(result["llm_call_count"], 0)

    def test_unknown_citation(self):

        sources = build_sources([
            "HbA1c is 7.8%."
        ])

        with self.assertRaises(ValueError):

            parse_model_output(
                json.dumps({
                    "status": "answered",
                    "answer": "HbA1c is 7.8%.",
                    "source_ids": ["S99"],
                }),
                sources,
            )

    def test_provider_failure(self):

        def broken_provider(prompt, provider):
            raise RuntimeError("Synthetic failure")

        node = create_answer_generation_node(
            broken_provider
        )

        result = node(make_state())

        self.assertEqual(
            result["generation_status"],
            "failed",
        )

        self.assertEqual(result["llm_call_count"], 1)

    def test_conflict_blocks_generation(self):

        node = create_answer_generation_node(
            mock_generate
        )

        result = node(make_state(
            evidence_conflicts=["Conflicting values"],
        ))

        self.assertEqual(
            result["generation_status"],
            "failed",
        )

    def test_no_sources(self):

        node = create_answer_generation_node(
            mock_generate
        )

        result = node(make_state(
            retrieved_chunks=[],
        ))

        self.assertEqual(
            result["generation_status"],
            "failed",
        )

if __name__ == "__main__":
    unittest.main(verbosity=2)