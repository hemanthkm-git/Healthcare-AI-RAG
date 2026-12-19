
# Healthcare-AI-RAG Testing Strategy

## 1. Purpose

Verify application correctness, workflow reliability and evidence-based clinical behavior.

## 2. Testing Levels

### Unit Testing

Tests individual functions and modules.

### Integration Testing

Tests interactions between multiple components.

### End-to-End Testing

Tests the complete application from input to final output.

### Regression Testing

Verifies that previously working behavior remains functional.

### Clinical Evaluation

Assesses clinical correctness, groundedness and error severity.

## 3. Agentic Test Modules

| Test file | Original planned test count |
|---|---:|
| test_agentic_state.py | 9 |
| test_evidence_grader.py | 24 |
| test_agentic_routing.py | 24 |
| test_query_rewriter.py | 30 |
| test_retry_controller.py | 30 |
| Total | 117 |

The counts represent the original test design.

Actual executed and passing counts must be obtained from the current test suite.

## 4. Run Individual Tests

```powershell
python -m app.test_agentic_state
python -m app.test_evidence_grader
python -m app.test_agentic_routing
python -m app.test_query_rewriter
python -m app.test_retry_controller
```

## 5. Run Combined Tests

```powershell
python -m unittest app.test_agentic_state app.test_evidence_grader app.test_agentic_routing app.test_query_rewriter app.test_retry_controller -v
```

## 6. Graph Smoke Test

```powershell
python -m app.test_langgraph
```

Confirm provider configuration before running.

A smoke test may invoke external services depending on its implementation.

## 7. Evidence Grading Test Scenarios

- Documented laboratory value
- Missing laboratory value
- Documented medication dose
- Missing medication frequency
- Unsupported clinical concept
- Contradictory evidence
- Empty retrieval result
- Ambiguous clinical information

## 8. Retry Test Scenarios

- Initial retrieval success
- Success after first retry
- Success after second retry
- Retry exhaustion
- Duplicate query rejection
- Invalid retry counters
- Retrieval provider failure
- Conflict detected during retry
- Stale evidence reset
- Original question preservation

## 9. Groundedness Test Scenarios

- Supported numerical answer
- Incorrect laboratory value
- Incorrect medication dose
- Unsupported diagnosis
- Incorrect measurement unit
- Invalid citation
- Negation reversal
- Correct paraphrase

## 10. Human Review Test Scenarios

- Review creation
- Pending review
- Approved review
- Rejected review
- Invalid review identifier
- Duplicate decision
- Unauthorized reviewer

## 11. Security Test Scenarios

- Prompt injection
- Cross-patient retrieval
- Invalid input
- Oversized request
- Credential exposure
- Unsafe logging
- Unauthorized review operation

## 12. Mocking

External providers should be mocked for deterministic unit tests.

Benefits:

- No cloud charges
- Repeatable responses
- Controlled failures
- Faster execution
- Independent testing

## 13. Test Result Interpretation

A passing unit test does not establish clinical validation.

Clinical reliability requires representative evaluation data, reviewed reference labels and appropriate independent assessment.

## 14. Quality Gate

Before publishing a release:

- Required unit tests pass.
- Required integration tests pass.
- Critical regressions are resolved.
- Known limitations are documented.
- Secrets are excluded.
- Benchmark results are reproducible.