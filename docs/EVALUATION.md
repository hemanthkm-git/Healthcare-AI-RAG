
# Clinical AI Evaluation Framework

## 1. Evaluation Objective

The objective is to evaluate the quality, reliability, and
performance of clinical retrieval-augmented generation systems.

The evaluation framework separates retrieval quality from
generated answer quality.

## 2. Evaluation Layers

```mermaid
flowchart TD
    A[Clinical Evaluation Question] --> B[Evidence Retrieval]
    B --> C[Retrieval Evaluation]
    B --> D[Clinical Answer Generation]
    D --> E[Answer Quality Evaluation]
    E --> F[Critical Error Assessment]
    F --> G[Human Review]
```

## 3. Golden Dataset Creation

Golden datasets are created by reviewing synthetic clinical
documentation and identifying relevant source evidence.

Each retrieval evaluation record includes:

- Test case identifier
- Clinical question
- Answerability label
- Relevant source document
- Relevant page number
- Relevant chunk identifier

Golden relevance labels are defined independently of
generated model responses.

## 4. Current Evaluation Dataset

The initial corpus contains:

- One synthetic clinical PDF
- One processed clinical chunk
- Seven retrieval evaluation questions
- Five answerable questions
- Two unanswerable questions

Clinical information includes hypertension, type 2 diabetes,
metformin, lisinopril, and follow-up recommendations.

The dataset supports initial functional validation rather than
large-scale comparative evaluation.

## 5. Retrieval Evaluation Metrics

### Precision@K

Precision@K measures the number of relevant retrieved chunks
divided by the requested K.

Precision@K = Relevant retrieved chunks / K

### Recall@K

Recall@K measures the proportion of golden relevant chunks
successfully retrieved.

Recall@K = Relevant retrieved chunks / Total relevant chunks

### Mean Reciprocal Rank

MRR measures the average reciprocal rank of the first
relevant retrieved result.

A query with no relevant result receives a reciprocal rank
of zero.

### Hit Rate

Hit Rate measures the proportion of answerable questions
with at least one relevant retrieved chunk.

### Latency

Retrieval latency measures the time required to retrieve
clinical evidence.

Providers are warmed up before benchmark measurements.

## 6. Retrieval Configurations

The retrieval benchmark compares:

1. FAISS vector retrieval
2. Azure vector retrieval
3. Azure keyword retrieval
4. Azure hybrid retrieval

The same evaluation questions and Top-K settings are used.

## 7. Clinical Answer Evaluation Rubric

| Quality Dimension | Weight |
|---|---:|
| Clinical Factual Accuracy | 30% |
| Groundedness | 25% |
| Completeness | 20% |
| Hallucination Avoidance | 15% |
| Instruction Adherence | 10% |

Each dimension is rated from 0 to 5.

Weighted quality score:

Sum of (Dimension rating / 5) multiplied by dimension weight.

## 8. Rating Scale

| Rating | Interpretation |
|---|---|
| 5 | Fully meets the quality criterion |
| 4 | Minor quality issue |
| 3 | Moderate quality issue |
| 2 | Significant quality issue |
| 1 | Major quality failure |
| 0 | Completely fails the quality criterion |

This is a project-specific evaluation rubric and has not
been clinically validated.

## 9. Clinical Quality Dimensions

### Factual Accuracy

Evaluates whether generated clinical information matches
the documented source facts.

### Groundedness

Evaluates whether generated claims are supported by
retrieved clinical evidence.

### Completeness

Evaluates whether all clinically relevant information
required to answer the question is included.

### Hallucination Avoidance

Evaluates whether the model avoids inventing diagnoses,
medications, findings, measurements, or clinical events.

### Instruction Adherence

Evaluates whether the response follows the clinical prompt,
formatting requirements, and abstention instructions.

## 10. Critical Error Assessment

Potential critical errors include:

- Fabricated diagnoses
- Incorrect medications
- Unsupported dosage information
- Incorrect clinical measurements
- Fabricated procedures
- Unsupported treatment recommendations
- Clinically significant contradictions

Critical errors are evaluated separately from weighted scores.

A response with a critical error should not receive safety
acceptance solely because its aggregate score is high.

## 11. Preliminary Human Evaluation Results

| Dimension | Ollama | Azure OpenAI |
|---|---:|---:|
| Clinical Factual Accuracy | 4/5 | 5/5 |
| Groundedness | 5/5 | 4/5 |
| Completeness | 5/5 | 5/5 |
| Hallucination Avoidance | 5/5 | 5/5 |
| Instruction Adherence | 5/5 | 5/5 |
| Weighted Quality Score | 94% | 95% |
| Critical Error Observed | No | No |

These results represent one manually evaluated response pair.

They do not establish aggregate accuracy, statistical
significance, model superiority, or clinical safety.

## 12. Missing-Information Evaluation

Unanswerable questions are used to evaluate whether
the generation model abstains appropriately.

For example, the synthetic clinical note documents
hypertension but does not contain a numerical blood
pressure reading.

The expected response is that the requested measurement
is not documented.

Returning a retrieved chunk for an unanswerable question
does not automatically establish a retrieval failure.

Generation abstention is evaluated separately.

## 13. Benchmark Outputs

The retrieval benchmark is designed to generate:

- data/retrieval_benchmark_results.json
- data/retrieval_benchmark_summary.json

The evaluation dashboard displays aggregate metrics,
individual retrieval results, and CSV export.

Final measured retrieval results require review before
being reported as validated project findings.

## 14. Current Limitations

- Small synthetic corpus
- Limited evaluation questions
- Single-reviewer annotation
- Different embedding models across retrieval providers
- No inter-reviewer agreement measurement
- No statistical significance testing
- No production clinical validation

## 15. Planned Evaluation Enhancements

- Larger synthetic clinical corpus
- Multiple medical specialties
- Human-validated golden answers
- Claim-level evidence verification
- Clinical omission detection
- Hallucination rate measurement
- Clinical error severity classification
- Reviewer agreement measurement
- LLM-as-a-judge evaluation
- Human and automated evaluation comparison
- Agentic workflow evaluation
- Automated regression testing
- P50 and P95 latency measurement
- Cost and token efficiency analysis
