
# Changelog

All significant project changes are documented in this file.

The project follows incremental development milestones.

Version numbers below are suggested documentation milestones rather than verified Git release tags.

## [Unreleased]

### Planned and In Progress

- Complete Agentic RAG workflow integration.
- Validate bounded retrieval retries.
- Add structured answer generation.
- Add groundedness and citation validation.
- Implement persistent human review.
- Expand clinical golden datasets.
- Introduce advanced evaluation metrics.
- Implement retrieval reranking.
- Extend API and Streamlit integration.
- Add observability.
- Add Docker configuration.
- Add continuous integration.
- Complete final repository documentation.

## [0.9.0] — Advanced Retrieval

### Added

- Azure AI Search integration.
- Keyword retrieval.
- Vector retrieval.
- Hybrid retrieval.
- Retrieval benchmarking.
- Streamlit application interface.

### Evaluation

- Expanded provider comparison experiments.
- Improved retrieval evaluation methodology.

## [0.8.0] — Azure OpenAI Integration

### Added

- Azure OpenAI generation integration.
- Cloud embedding experimentation.
- Provider configuration.

### Evaluation

- Initial Azure benchmark approximately 60%.
- Optimized Azure benchmark approximately 95%.

### Notes

Results are preliminary prototype benchmark outcomes.

## [0.7.0] — API Integration

### Added

- FastAPI backend.
- Interactive Swagger documentation.
- Structured API request handling.

## [0.6.0] — Clinical Evaluation

### Added

- Initial synthetic clinical QA cases.
- Automated evidence checks.
- Answer evaluation.
- Initial regression scenarios.

## [0.5.0] — Local RAG

### Added

- Ollama integration.
- Prompt construction.
- Local evidence-based generation.

### Evaluation

- Earlier Ollama benchmark approximately 94%.

## [0.4.0] — Vector Retrieval

### Added

- FAISS vector indexing.
- Similarity retrieval.
- Local index artifacts.

## [0.3.0] — Embeddings and Chunking

### Added

- Clinical text chunking.
- Embedding generation.
- Chunk inspection.

## [0.2.0] — Document Processing

### Added

- Synthetic clinical PDF loading.
- Text extraction.
- Clinical document preprocessing.

## [0.1.0] — Project Foundation

### Added

- Python project setup.
- Virtual environment.
- Dependency configuration.
- Repository organization.
- Initial project documentation.

## Development Notes

### Agentic RAG

Initial LangGraph orchestration was introduced after the traditional RAG implementation.

Extended components include:

- Clinical workflow state
- Evidence grading
- Conditional routing
- Query rewriting
- Bounded retrieval retries

Record their verified completion in the next release entry.

### Security

A GitHub push protection incident identified an Azure OpenAI credential in Git history.

Credential rotation and history remediation must be verified before public repository publication.

## Release Policy

Create a release only after:

- Required implementation is complete.
- Tests pass.
- Benchmark results are recorded.
- Security checks pass.
- Documentation matches the implementation.
- Known limitations are documented.