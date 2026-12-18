
import unittest

from app.agentic.groundedness import (
    validate_groundedness,
)

def make_state(answer):

    source = {
        "source_id": "S1",
        "text": "HbA1c is 7.8%.",
        "metadata": {},
    }

    return {
        "generation_status": "completed",
        "provisional_answer": answer,
        "citations": [source.copy()],
        "evidence_sources": [source.copy()],
    }

class TestGroundedness(unittest.TestCase):

    def test_exact_supported_answer(self):

        result = validate_groundedness(
            make_state("HbA1c is 7.8%.")
        )

        self.assertTrue(result["grounded"])

        self.assertEqual(
            result["workflow_status"],
            "completed",
        )

    def test_wrong_value(self):

        result = validate_groundedness(
            make_state("HbA1c is 9.2%.")
        )

        self.assertFalse(result["grounded"])

        self.assertTrue(
            result["requires_human_review"]
        )

    def test_missing_citations(self):

        state = make_state("HbA1c is 7.8%.")

        state["citations"] = []

        result = validate_groundedness(state)

        self.assertFalse(result["grounded"])

    def test_fabricated_citation(self):

        state = make_state("HbA1c is 7.8%.")

        state["citations"][0]["source_id"] = "S99"

        result = validate_groundedness(state)

        self.assertFalse(result["grounded"])

    def test_unsupported_addition(self):

        result = validate_groundedness(
            make_state(
                "HbA1c is 7.8%. Increase medication."
            )
        )

        self.assertFalse(result["grounded"])

    def test_paraphrase_requires_review(self):

        result = validate_groundedness(
            make_state(
                "The documented HbA1c value is 7.8%."
            )
        )

        self.assertFalse(result["grounded"])

    def test_modified_citation_text(self):

        state = make_state("HbA1c is 9.2%.")

        state["citations"][0]["text"] = (
            "HbA1c is 9.2%."
        )

        result = validate_groundedness(state)

        self.assertFalse(result["grounded"])

if __name__ == "__main__":
    unittest.main(verbosity=2)