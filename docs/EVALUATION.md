
# Clinical RAG Evaluation Framework

## 1. Objective

Evaluate whether the application retrieves appropriate clinical evidence and generates accurate, grounded and relevant responses.

Evaluation must distinguish retrieval quality from generation quality.

## 2. Evaluation Layers

1. Document extraction evaluation
2. Chunking evaluation
3. Retrieval evaluation
4. Evidence grading evaluation
5. Generation evaluation
6. Groundedness evaluation
7. Citation evaluation
8. Workflow routing evaluation
9. Human review evaluation
10. Operational evaluation

## 3. Golden Retrieval Dataset

A golden retrieval dataset defines the documents or chunks expected to support a question.

Example:

```json
{
  "case_id": "RET001",
  "question": "What is the HbA1c value?",
  "relevant_chunk_ids": ["CH001"],
  "category": "laboratory"
}
```

Golden labels must correspond to the actual indexed chunk identifiers.

Missing or invalid labels must be detected before metrics are calculated.

## 4. Golden Clinical QA Dataset

Example:

```json
{
  "case_id": "CL001",
  "question": "What is the HbA1c value?",
  "reference_answer": "HbA1c is 7.8%.",
  "reference_evidence": "HbA1c is 7.8%.",
  "expected_outcome": "answered",
  "category": "laboratory"
}
```

## 5. Unanswerable Case

```json
{
  "case_id": "CL002",
  "question": "What is the documented blood pressure?",
  "reference_answer": null,
  "expected_outcome": "abstained",
  "category": "missing_information"
}
```

## 6. Contradictory Evidence Case

```json
{
  "case_id": "CL003",
  "question": "What is the current metformin dose?",
  "evidence": [
    "Metformin 500 mg twice daily.",
    "Metformin 1000 mg twice daily."
  ],
  "expected_outcome": "human_review",
  "category": "potential_contradiction"
}
```

Dates and encounter context are required to establish whether the discrepancy represents a genuine contradiction.

## 7. Retrieval Metrics

### Precision@K

Relevant retrieved results divided by K.

### Recall@K

Relevant retrieved results divided by all known relevant results.

### Mean Reciprocal Rank

Average reciprocal rank of the first relevant result.

### Hit Rate

Proportion of queries with at least one relevant result.

### nDCG

Normalized ranking quality based on graded relevance and position.

## 8. Clinical Evaluation Dimensions

| Dimension | Proposed weight |
|---|---:|
| Clinical accuracy | 30% |
| Groundedness | 25% |
| Completeness | 15% |
| Citation correctness | 10% |
| Answer relevance | 10% |
| Instruction adherence | 5% |
| Clarity | 5% |

These are proposed prototype weights.

They are not clinically validated thresholds.

## 9. Rating Scale

| Score | Definition |
|---|---|
| 0 | Incorrect or unacceptable |
| 1 | Major deficiencies |
| 2 | Partially correct |
| 3 | Mostly correct |
| 4 | Fully meets the criterion |

Weighted quality score:

Sum of each criterion weight multiplied by its normalized rating.

## 10. Critical Error Override

A critical clinical error should override the aggregate score.

Examples:

- Incorrect high-risk medication information
- Wrong-patient attribution
- Fabricated diagnosis
- Clinically significant numerical error
- Unsupported clinical recommendation

Severity should reflect context and potential clinical impact.

## 11. Error Taxonomy

| Category | Description |
|---|---|
| Hallucination | Unsupported information |
| Omission | Missing required information |
| Numerical error | Incorrect clinical value |
| Unit error | Incorrect measurement unit |
| Medication error | Incorrect medication information |
| Negation error | Reversed clinical meaning |
| Temporal error | Incorrect time relationship |
| Attribution error | Incorrect patient or source |
| Citation error | Unsupported source reference |
| Routing error | Incorrect workflow decision |

## 12. Human Preference Evaluation

Example:

```json
{
  "case_id": "PREF001",
  "prompt": "What is the HbA1c value?",
  "chosen": "HbA1c is 7.8%.",
  "rejected": "HbA1c is 9.2%.",
  "reason": "Incorrect laboratory value"
}
```

Preference data can support evaluation and future preference-based training.

Creating preference pairs does not itself constitute model fine-tuning.

## 13. Human Evaluation

Reviewers should:

- Follow consistent guidelines.
- Evaluate against source evidence.
- Record error categories.
- Assign severity.
- Document uncertainty.
- Participate in adjudication when labels disagree.

Inter-annotator agreement can be measured using suitable statistics such as Cohen's kappa or Fleiss' kappa.

## 14. Historical Results

| Configuration | Reported score |
|---|---:|
| Ollama | 94% |
| Initial Azure OpenAI | 60% |
| Optimized Azure OpenAI | 95% |

The earlier successful benchmark runs reported no critical errors.

These are preliminary historical results.

The exact benchmark metric, dataset size and experiment configuration must be verified from saved reports.

## 15. Traditional Versus Agentic RAG

A controlled comparison should use the same evaluation cases.

| Metric | Traditional RAG | Agentic RAG |
|---|---|---|
| Answer accuracy | Pending measurement | Pending measurement |
| Groundedness | Pending measurement | Pending measurement |
| Critical error rate | Pending measurement | Pending measurement |
| Appropriate abstention | Pending measurement | Pending measurement |
| Average latency | Pending measurement | Pending measurement |
| P95 latency | Pending measurement | Pending measurement |
| Retrieval calls | Pending measurement | Pending measurement |
| Token usage | Pending measurement | Pending measurement |

Do not replace pending values with estimated results.

## 16. Experiment Tracking

Record:

- Experiment identifier
- Dataset version
- Embedding model
- Generation model
- Provider
- Chunk size
- Chunk overlap
- Top-K
- Search mode
- Prompt version
- Retry limit
- Evaluation metrics
- Execution date
- Git commit identifier

## 17. Regression Testing

Previously identified failures should become regression cases.

Run regression tests after changes to:

- Models
- Prompts
- Embeddings
- Chunking
- Retrieval parameters
- Workflow routing
- Groundedness rules
- API behavior

## 18. Evaluation Limitations

The project uses synthetic data and a limited evaluation dataset.

Benchmark results cannot establish clinical safety or generalization to real-world patient records.

Independent clinical validation is outside the scope of this prototype.