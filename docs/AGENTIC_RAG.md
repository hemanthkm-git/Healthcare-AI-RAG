
# Agentic Clinical RAG

## 1. Overview

Agentic RAG extends traditional retrieval-augmented generation with stateful orchestration, evidence assessment and conditional workflow decisions.

The objective is controlled clinical question answering rather than unrestricted autonomous medical reasoning.

## 2. Traditional RAG Limitations

A linear RAG pipeline may generate an answer even when:

- Retrieved evidence is irrelevant.
- Evidence is incomplete.
- Clinical values conflict.
- Required medication attributes are missing.
- Source citations are unavailable.

Agentic orchestration introduces explicit decision points before and after generation.

## 3. Core Files

| File | Responsibility |
|---|---|
| state.py | Defines shared state |
| nodes.py | Implements workflow operations |
| graph.py | Builds the LangGraph workflow |
| evidence_grader.py | Assesses evidence sufficiency |
| routing.py | Selects the next action |
| query_rewriter.py | Expands retrieval queries |
| retry_controller.py | Controls retrieval attempts |

Additional generation, groundedness and review modules extend this foundation.

## 4. Workflow Nodes

### Initialize

Creates the initial workflow state and default values.

### Classify

Identifies the question type.

### Select Strategy

Chooses an appropriate retrieval configuration.

### Retrieve

Obtains evidence from the selected provider.

### Grade Evidence

Determines whether the retrieved information is sufficient, partial, insufficient or potentially contradictory.

### Routing Decision

Selects generation, rewriting, review or abstention.

### Rewrite Query

Expands the retrieval query while preserving the original clinical question.

### Generate Answer

Produces a provisional evidence-based response.

### Validate Groundedness

Determines whether generated claims are supported.

### Human Review

Escalates uncertain or conflicting cases.

### Abstain

Terminates the workflow without an unsupported clinical answer.

## 5. Workflow State

Important state categories include:

- Input and configuration
- Retrieval information
- Evidence assessment
- Query rewriting
- Retry control
- Generation output
- Groundedness
- Human review
- Operational metrics

See DATA_DICTIONARY.md for field definitions.

## 6. Evidence Grading

| Grade | Score convention | Meaning |
|---|---:|---|
| Sufficient | 1.0 | Required information available |
| Partial | 0.5 | Some information missing |
| Insufficient | 0.0 | Required information unavailable |
| Contradictory | 0.0 | Potential conflict detected |
| Not evaluated | 0.0 | No assessment performed |

These scores are rule-based indicators.

They are not calibrated probabilities of clinical correctness.

## 7. Query Rewriting

Example:

Original question:

What is the HbA1c value?

Possible expansion:

What is the HbA1c value? | hemoglobin A1c | glycated hemoglobin

The original question remains unchanged.

The rewritten query is used only to improve retrieval.

## 8. Retry Policy

- Default maximum retries: 2
- Maximum retrieval calls: 3
- Duplicate queries should be rejected.
- Invalid retry counters should block execution.
- Contradictory evidence should trigger review.
- Exhausted retries should terminate safely.

The graph recursion limit provides an additional execution safeguard.

## 9. Groundedness Validation

The extended design evaluates:

- Supported clinical claims
- Numerical consistency
- Medication dosage consistency
- Measurement units
- Negation
- Citation support
- Unsupported additions

Extractive validation is a conservative starting point.

Semantic entailment and claim-level validation are future improvements.

## 10. Human Review

The target review workflow supports:

- Pending
- Approved
- Corrected, where implemented
- Rejected

Review records should include:

- Case identifier
- Original question
- Supporting evidence
- Provisional answer
- Review reason
- Reviewer decision
- Timestamp

A review queue is not automatically equivalent to a paused and resumable LangGraph execution.

Durable checkpointing is required for supported graph-resume patterns.

## 11. Example Workflow Outcomes

| Scenario | Expected outcome |
|---|---|
| Documented laboratory value | Answer after validation |
| Missing medication dose | Rewrite and retry |
| Evidence remains unavailable | Abstain |
| Conflicting medication instructions | Human review |
| Unsupported generated value | Block answer |
| Retrieval provider failure | Controlled failure |

## 12. Safety Constraints

- Do not invent missing clinical information.
- Do not treat retrieval scores as clinical confidence.
- Do not expose provisional answers as validated output.
- Do not automatically resolve clinical contradictions.
- Do not allow unlimited retries.
- Do not expose credentials in execution traces.
- Do not mix evidence across unauthorized patients.

## 13. Known Limitations

The initial evidence grader is rule-based and supports a limited clinical vocabulary.

Different values may reflect legitimate changes over time.

The initial retry controller may discard previous retrieval evidence.

Future improvements should introduce provenance-aware evidence accumulation, patient isolation and temporal reasoning.

## 14. Validation Requirement

Each workflow node and conditional route must be tested independently.

The complete graph must also be tested using deterministic mocked providers before expensive cloud experiments.