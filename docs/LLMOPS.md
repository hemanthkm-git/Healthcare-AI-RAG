
# LLMOps and Observability

## 1. Objective

Establish operational visibility into retrieval, generation, clinical validation and agentic workflow behavior.

## 2. Observability Components

### Logs

Record individual application events.

### Metrics

Measure aggregate operational and quality behavior.

### Traces

Track the execution path of individual requests.

## 3. Workflow Trace

A request trace may contain:

- Request identifier
- Workflow start
- Question classification
- Retrieval strategy
- Retrieval duration
- Evidence grade
- Routing decision
- Query rewrite event
- Generation duration
- Groundedness result
- Final workflow outcome

Avoid recording sensitive clinical content unnecessarily.

## 4. Operational Metrics

| Metric | Purpose |
|---|---|
| Request count | Application usage |
| Success rate | Operational reliability |
| Error rate | Failure monitoring |
| Average latency | Mean execution time |
| P95 latency | Slow-request behavior |
| Retrieval call count | Retry overhead |
| LLM call count | Generation usage |
| Input tokens | Prompt consumption |
| Output tokens | Generation consumption |
| Provider failure rate | External dependency reliability |

## 5. Clinical Quality Metrics

| Metric | Purpose |
|---|---|
| Retrieval recall | Evidence coverage |
| Answer accuracy | Reference agreement |
| Groundedness | Evidence support |
| Citation accuracy | Source correctness |
| Critical error rate | High-risk failures |
| Abstention rate | Answer coverage |
| Human review rate | Escalation volume |
| Reviewer disagreement | Evaluation consistency |

## 6. Experiment Tracking

Each experiment should record:

- Dataset version
- Code version
- Model configuration
- Embedding configuration
- Retrieval parameters
- Prompt version
- Evaluation results
- Execution timestamp

## 7. Model and Retrieval Drift

Performance may change because of:

- Model updates
- New document content
- Changes in user questions
- Embedding model changes
- Index configuration changes
- Prompt changes

Use stable regression datasets to detect degradation.

## 8. Cost Monitoring

Track:

- Model requests
- Embedding requests
- Input and output tokens
- Search infrastructure
- Hosting resources
- Retry overhead

Do not estimate cloud charges without the applicable service pricing and actual usage.

## 9. Alerting Strategy

Potential alert conditions include:

- Increased provider failures
- Elevated latency
- Increased unsupported answer rate
- Critical clinical regression failures
- Unexpected token consumption
- Unusual human review volume

Thresholds should be based on measured baselines.

## 10. Dashboard Design

A future monitoring dashboard may display:

- Total requests
- Validated answers
- Abstentions
- Human review cases
- Evidence grade distribution
- Retrieval retries
- Model provider comparison
- Latency trends
- Clinical error categories

## 11. Quality Gates

Changes should not be promoted solely because they improve average accuracy.

Quality gates should consider:

- Critical errors
- Groundedness
- Citation correctness
- Regression failures
- Operational reliability

## 12. Implementation Status

Operational monitoring features require implementation and validation.

Do not publish estimated dashboard values as actual project results.