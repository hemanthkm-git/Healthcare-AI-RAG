
# Phase 8 - Clinical LLM Model Evaluation

## Objective

Compare local and cloud-hosted LLMs for clinical
documentation question answering using a RAG pipeline.

## Models

- Local: Ollama (Llama 3.2 3B)
- Cloud: Azure OpenAI

## Evaluation Methodology

- Human-in-the-loop evaluation
- Common clinical context
- Common evaluation prompt
- Weighted clinical quality rubric
- Critical clinical error assessment

## Initial Human Evaluation Results

| Metric | Weight | Ollama | Azure |
|---|---:|---:|---:|
| Clinical factual accuracy | 30% | 4/5 | 5/5 |
| Groundedness | 25% | 5/5 | 4/5 |
| Completeness | 20% | 5/5 | 5/5 |
| Hallucination avoidance | 15% | 5/5 | 5/5 |
| Instruction adherence | 10% | 5/5 | 5/5 |
| Overall score | 100% | 94% | 95% |

## Critical Clinical Errors

- Ollama: None identified
- Azure OpenAI: None identified

## Findings

Azure OpenAI achieved a marginally higher weighted
quality score in the initial evaluated response pair.

Ollama demonstrated stronger groundedness, while
Azure demonstrated stronger clinical factual accuracy.

Both models received maximum reviewer scores for
completeness, hallucination avoidance and instruction
adherence.

## Limitations

- Small evaluation dataset
- Initial human evaluation
- Subjective reviewer scoring
- No statistical significance established
- Latency and token usage not included in this report

## Future Improvements

- Expand the clinical golden dataset
- Include multiple medical specialties
- Implement automated claim-level evaluation
- Classify clinical errors by severity
- Measure hallucination and omission rates
- Compare latency, token usage and inference costs
- Conduct regression testing
