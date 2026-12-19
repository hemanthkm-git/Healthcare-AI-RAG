
# Healthcare-AI-RAG Data Dictionary

## 1. Purpose

Defines the meaning of important data fields used in clinical document processing, retrieval, workflow orchestration and evaluation.

The schemas below include current design fields and proposed extensions.

## 2. Clinical Document Metadata

| Field | Type | Definition |
|---|---|---|
| document_id | string | Unique source document identifier |
| patient_id | string | Synthetic patient identifier |
| source | string | Source filename or reference |
| page | integer | Source page number |
| section | string | Clinical document section |
| encounter_date | string | Encounter date, when available |
| document_version | string | Source document version |
| content | string | Extracted clinical text |

## 3. Chunk Metadata

| Field | Type | Definition |
|---|---|---|
| chunk_id | string | Unique chunk identifier |
| document_id | string | Parent document identifier |
| patient_id | string | Synthetic patient scope |
| chunk_index | integer | Position within the document |
| text | string | Clinical chunk content |
| page | integer | Source page |
| embedding | array | Numerical vector representation |
| score | number | Provider-specific retrieval score |

Retrieval scores are not calibrated clinical confidence probabilities.

## 4. Workflow Input and Configuration

| Field | Type | Definition |
|---|---|---|
| question | string | Original clinical question |
| retrieval_query | string | Current query sent to retrieval |
| question_type | string | Clinical question classification |
| retrieval_provider | string | Selected retrieval provider |
| search_mode | string | Keyword, vector or hybrid mode |
| llm_provider | string | Selected generation provider |
| top_k | integer | Number of requested retrieval results |

## 5. Retrieval State

| Field | Type | Definition |
|---|---|---|
| retrieved_chunks | list | Retrieved evidence |
| context | string | Prepared evidence text |
| retrieval_call_count | integer | Total retrieval attempts |
| retry_count | integer | Additional retrieval attempts |
| max_retries | integer | Allowed additional attempts |

## 6. Evidence Assessment State

| Field | Type | Definition |
|---|---|---|
| evidence_grade | string | Evidence sufficiency category |
| evidence_score | float | Rule-based assessment score |
| evidence_sufficient | boolean | Whether evidence is considered sufficient |
| evidence_reason | string | Explanation of the evidence assessment |
| relevant_chunk_count | integer | Number of relevant chunks |
| evidence_conflicts | list | Identified potential conflicts |
| missing_information | list | Required information not found |

Evidence grade values:

- not_evaluated
- sufficient
- partial
- insufficient
- contradictory

## 7. Query Rewriting State

| Field | Type | Definition |
|---|---|---|
| rewritten_query | string | Proposed expanded retrieval query |
| query_history | list | Previously attempted retrieval queries |
| rewrite_reason | string | Explanation of the query modification |

The original question must remain unchanged.

## 8. Routing State

| Field | Type | Definition |
|---|---|---|
| next_action | string | Selected workflow action |
| routing_reason | string | Explanation of the selected action |
| workflow_status | string | Current workflow execution status |

Initial next_action values:

- not_selected
- generate_answer
- rewrite_query
- human_review
- abstain

## 9. Generation and Groundedness State

| Field | Type | Definition |
|---|---|---|
| answer | string | Generated or validated answer |
| provisional_answer | string | Proposed answer before validation |
| grounded | boolean | Whether required grounding checks passed |
| groundedness_score | float | Grounding assessment score |
| groundedness_reason | string | Explanation of the assessment |
| unsupported_claims | list | Claims not supported by evidence |
| citations | list | Supporting source references |

The provisional_answer field is an extended design field and must be added consistently if implemented.

## 10. Human Review State

| Field | Type | Definition |
|---|---|---|
| requires_human_review | boolean | Whether review is required |
| review_reason | string | Reason for escalation |
| review_status | string | Current review state |
| review_id | string | Persistent review identifier |
| reviewer_id | string | Authorized reviewer identifier |
| reviewer_comment | string | Reviewer rationale |

Initial review_status values:

- not_required
- pending
- approved
- rejected

A corrected status or correction field may be added in the extended review implementation.

## 11. Operational State

| Field | Type | Definition |
|---|---|---|
| execution_trace | list | Workflow execution history |
| error_message | string | Sanitized error description |
| total_latency_seconds | float | Total execution duration |
| llm_call_count | integer | Number of generation calls |
| retrieval_call_count | integer | Number of retrieval calls |
| input_tokens | integer | Input token consumption |
| output_tokens | integer | Output token consumption |
| request_id | string | Request correlation identifier |

Token and request fields require implementation if not already available.

## 12. Golden Dataset Fields

| Field | Type | Definition |
|---|---|---|
| case_id | string | Unique evaluation case identifier |
| question | string | Evaluation input |
| reference_answer | string or null | Expected answer |
| relevant_chunk_ids | list | Expected evidence identifiers |
| reference_evidence | string | Supporting reference text |
| expected_outcome | string | Answer, abstention or review |
| category | string | Evaluation scenario type |
| severity | string | Potential clinical impact |
| dataset_version | string | Dataset release identifier |

## 13. Preference Dataset Fields

| Field | Type | Definition |
|---|---|---|
| prompt | string | Shared input |
| chosen | string | Preferred response |
| rejected | string | Nonpreferred response |
| reason | string | Preference rationale |
| error_category | string | Identified error type |

## 14. Benchmark Report Fields

| Field | Definition |
|---|---|
| experiment_id | Unique benchmark run |
| model_name | Generation model |
| embedding_model | Embedding configuration |
| retrieval_provider | Retrieval implementation |
| search_mode | Retrieval strategy |
| top_k | Retrieval result limit |
| precision_at_k | Retrieval precision |
| recall_at_k | Retrieval recall |
| mrr | Mean reciprocal rank |
| answer_accuracy | Answer evaluation result |
| groundedness | Evidence support result |
| critical_error_count | Number of critical errors |
| abstention_rate | Proportion of abstained cases |
| average_latency | Mean execution time |
| p95_latency | 95th percentile latency |
| dataset_version | Evaluation dataset identifier |
| git_commit | Source code version |

## 15. Data Governance

- Use synthetic identifiers.
- Preserve source provenance.
- Do not include real patient identifiers.
- Version evaluation datasets.
- Validate reference labels.
- Document schema changes.
- Keep sensitive configuration outside datasets.