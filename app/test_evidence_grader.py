
"""
Healthcare-AI-RAG
Phase 10 - Stage 2 - Step 18

Clinical Evidence Grader Unit Tests

All clinical examples are synthetic.
No Azure or Ollama calls.
"""

import unittest

from app.agentic.evidence_grader import grade_evidence


class TestClinicalEvidenceGrader(unittest.TestCase):

    def check_grade(
        self,
        question,
        chunks,
        expected,
    ):

        result = grade_evidence(
            question=question,
            retrieved_chunks=chunks,
        )

        self.assertEqual(
            result["evidence_grade"],
            expected,
            msg=result["evidence_reason"],
        )

        self.assertEqual(
            result["evidence_sufficient"],
            expected == "sufficient",
        )

        return result

    def test_01_sufficient_hba1c(self):

        self.check_grade(
            "What is the documented HbA1c?",
            ["The patient's HbA1c is 7.8%."],
            "sufficient",
        )

    def test_02_hba1c_synonym(self):

        self.check_grade(
            "What is the HbA1c value?",
            ["Hemoglobin A1c is 6.9%."],
            "sufficient",
        )

    def test_03_missing_creatinine(self):

        self.check_grade(
            "What is the serum creatinine level?",
            ["The patient has hypertension."],
            "insufficient",
        )

    def test_04_partial_lab_evidence(self):

        self.check_grade(
            "What is the HbA1c level?",
            ["HbA1c testing is pending."],
            "partial",
        )

    def test_05_creatinine_value(self):

        self.check_grade(
            "What is the serum creatinine level?",
            ["Serum creatinine is 1.2 mg/dL."],
            "sufficient",
        )

    def test_06_complete_medication_regimen(self):

        self.check_grade(
            "What is the metformin dose and frequency?",
            ["Metformin 500 mg twice daily."],
            "sufficient",
        )

    def test_07_missing_medication_frequency(self):

        result = self.check_grade(
            "What is the metformin dose and frequency?",
            ["Metformin 500 mg."],
            "partial",
        )

        self.assertIn(
            "metformin frequency",
            result["missing_information"],
        )

    def test_08_medication_dose_conflict(self):

        result = self.check_grade(
            "What is the metformin dosage?",
            [
                "Metformin 500 mg twice daily.",
                "Metformin 1000 mg twice daily.",
            ],
            "contradictory",
        )

        self.assertTrue(
            result["requires_human_review"]
        )

        self.assertEqual(
            result["review_status"],
            "pending",
        )

    def test_09_equivalent_medication_units(self):

        self.check_grade(
            "What is the metformin dosage?",
            [
                "Metformin 500 mg twice daily.",
                "Metformin 0.5 g twice daily.",
            ],
            "sufficient",
        )

    def test_10_empty_retrieval(self):

        self.check_grade(
            "What is the HbA1c value?",
            [],
            "insufficient",
        )

    def test_11_dictionary_chunk(self):

        self.check_grade(
            "What is the HbA1c value?",
            [
                {
                    "content": "HbA1c is 7.1%.",
                    "source": "synthetic_note.pdf",
                }
            ],
            "sufficient",
        )

    def test_12_context_fallback(self):

        result = grade_evidence(
            question="What is the HbA1c value?",
            retrieved_chunks=[],
            context="HbA1c is 8.1%.",
        )

        self.assertEqual(
            result["evidence_grade"],
            "sufficient",
        )

    def test_13_unsupported_question(self):

        self.check_grade(
            "Why does the patient have chest pain?",
            ["The patient reports chest pain."],
            "insufficient",
        )

    def test_14_conflicting_lab_values(self):

        self.check_grade(
            "What is the HbA1c value?",
            [
                "HbA1c is 7.8%.",
                "HbA1c is 9.1%.",
            ],
            "contradictory",
        )

    def test_15_duplicate_evidence(self):

        result = self.check_grade(
            "What is the HbA1c value?",
            [
                "HbA1c is 7.8%.",
                "HbA1c is 7.8%.",
            ],
            "sufficient",
        )

        self.assertEqual(
            result["relevant_chunk_count"],
            1,
        )

    def test_16_discontinued_medication(self):

        self.check_grade(
            "What is the metformin dosage?",
            ["Metformin 500 mg was discontinued."],
            "partial",
        )

    def test_17_frequency_synonym(self):

        self.check_grade(
            "What is the metformin dose and frequency?",
            ["Metformin 500 mg BID."],
            "sufficient",
        )

    def test_18_missing_lab_unit(self):

        self.check_grade(
            "What is the creatinine value?",
            ["Creatinine is 1.2."],
            "partial",
        )

    def test_19_multiple_clinical_concepts(self):

        self.check_grade(
            "What are the HbA1c and creatinine values?",
            [
                "HbA1c is 7.8%.",
                "Creatinine is 1.2 mg/dL.",
            ],
            "insufficient",
        )

    def test_20_medication_frequency_conflict(self):

        self.check_grade(
            "What is the metformin frequency?",
            [
                "Metformin 500 mg once daily.",
                "Metformin 500 mg twice daily.",
            ],
            "contradictory",
        )

    def test_21_target_not_measured_value(self):

        self.check_grade(
            "What is the HbA1c value?",
            ["HbA1c goal is 7.0%."],
            "partial",
        )

    def test_22_multiple_medications_same_sentence(self):

        self.check_grade(
            "What is the metformin dose and frequency?",
            [
                "Metformin 500 mg and "
                "lisinopril 10 mg once daily."
            ],
            "partial",
        )

    def test_23_temporal_question(self):

        self.check_grade(
            "What is the latest HbA1c value?",
            [
                "HbA1c is 7.8%.",
                "HbA1c is 6.9%.",
            ],
            "insufficient",
        )

    def test_24_empty_question(self):

        self.check_grade(
            "",
            ["HbA1c is 7.8%."],
            "insufficient",
        )


if __name__ == "__main__":

    print("=" * 60)
    print("Healthcare-AI-RAG")
    print("Phase 10 - Stage 2 - Step 18")
    print("Clinical Evidence Grading Tests")
    print("=" * 60)

    unittest.main(verbosity=2)
