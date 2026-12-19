
# Healthcare-AI-RAG User Guide

## 1. Purpose

This guide explains how to demonstrate the application using synthetic clinical information.

The application is not intended for medical advice or real patient care.

## 2. Start the Application

1. Activate the Python virtual environment.
2. Verify the required local models.
3. Confirm the FAISS index is available.
4. Start the FastAPI backend.
5. Start the Streamlit frontend.
6. Select the configured retrieval and generation providers.

See SETUP_GUIDE.md.

## 3. Local Demonstration

Use local embeddings, FAISS and Ollama where supported.

This configuration minimizes cloud usage.

## 4. Demonstration Scenario A — Documented Information

Question:

What is the documented HbA1c value?

Expected behavior:

Return the value only if supported by the selected synthetic source document.

Example:

HbA1c is 7.8%.

The actual answer depends on the indexed document.

## 5. Demonstration Scenario B — Follow-Up

Question:

When is the follow-up appointment?

If the synthetic note documents follow-up in three months, the expected answer is:

The follow-up is documented for three months.

The application should not invent an exact appointment date.

## 6. Demonstration Scenario C — Missing Information

Question:

What is the documented blood pressure?

If the synthetic note does not contain a blood pressure value, the expected outcome is an appropriate abstention or a statement that the information is not documented.

## 7. Demonstration Scenario D — Contradictory Evidence

Question:

What is the current metformin dose?

If retrieved documents contain conflicting dosage instructions without sufficient temporal context, the extended agentic workflow should request review.

## 8. Demonstration Scenario E — Retrieval Retry

Submit a question whose terminology differs from the source document.

Example:

What is the glycated hemoglobin result?

The query rewriting component may expand the retrieval query using HbA1c-related terminology.

The workflow must preserve the original question.

## 9. Understanding Results

| Field | Meaning |
|---|---|
| Answer | Generated or validated response |
| Evidence | Retrieved clinical text |
| Evidence grade | Sufficiency assessment |
| Citation | Supporting source identifier |
| Groundedness | Evidence support assessment |
| Retry count | Additional retrieval attempts |
| Review status | Human review requirement |
| Latency | Workflow execution time |

## 10. Human Review

Where implemented:

1. Open the pending review case.
2. Read the original question.
3. Inspect retrieved evidence.
4. Review the provisional answer.
5. Evaluate the identified issue.
6. Approve, correct or reject according to the review contract.
7. Record the rationale.

## 11. Interview Demonstration Sequence

Recommended demonstration:

1. Show the GitHub README.
2. Explain the architecture.
3. Open the synthetic source document.
4. Run a supported clinical question.
5. Display retrieved evidence.
6. Run an unanswerable question.
7. Demonstrate agentic routing if implemented.
8. Show benchmark results.
9. Run selected automated tests.
10. Discuss limitations and future enhancements.

## 12. Responsible Use

Do not upload confidential documents, real patient records or employer-owned clinical datasets.

The system is a research prototype.