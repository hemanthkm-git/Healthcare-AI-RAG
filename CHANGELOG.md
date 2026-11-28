
# Changelog

All significant development changes to the Healthcare AI RAG
project are documented in this file.

## Unreleased - Agentic AI Development

### Added or In Development

- LangGraph workflow orchestration
- Shared clinical workflow state
- Clinical question classification
- Dynamic retrieval strategy selection
- Workflow execution tracing
- Mermaid workflow visualization

### Planned

- Evidence sufficiency evaluation
- Conditional routing
- Query rewriting
- Bounded retrieval retries
- Clinical groundedness verification
- Human-in-the-loop review

## Development Milestone 0.9 - Azure AI Search

### Added

- Azure OpenAI embedding integration
- Azure AI Search index configuration
- HNSW vector indexing
- Batch clinical document ingestion
- Keyword search
- Vector search
- Hybrid search
- Retrieval provider abstraction
- Multi-provider API configuration
- Retrieval evaluation framework
- Golden relevance dataset
- Evaluation dashboard implementation

### Improved

- Clinical source metadata preservation
- Retrieval latency tracking
- Generation token usage tracking
- Configurable retrieval and generation providers

### Validation

Final retrieval benchmark review is pending.

## Development Milestone 0.8 - Azure OpenAI Integration

### Added

- Azure OpenAI generation
- Ollama and Azure provider abstraction
- Model comparison framework
- Generation latency measurement
- Token usage measurement
- Structured clinical quality evaluation rubric

### Evaluation

Preliminary human evaluation of one response pair:

- Ollama: 94% weighted quality score
- Azure OpenAI: 95% weighted quality score
- No critical errors observed in the evaluated pair

These results are preliminary and do not establish
aggregate model accuracy.

## Development Milestone 0.7 - Application Interfaces

### Added

- FastAPI backend
- Swagger documentation
- Clinical question-answering endpoint
- Streamlit frontend
- Clinical evidence visualization

## Development Milestone 0.5 - Clinical Evaluation

### Added

- Initial clinical evaluation questions
- Expected-answer checks
- Retrieval evidence checks
- Missing-information abstention testing
- Manual clinical quality review

## Development Milestone 0.4 - Local RAG

### Added

- Ollama integration
- Llama 3.2 3B
- Clinical context construction
- Evidence-grounded clinical prompting

## Development Milestone 0.3 - Local Vector Retrieval

### Added

- Sentence-transformer embeddings
- FAISS vector index
- Similarity-based clinical retrieval
- Reusable retriever implementation

## Development Milestone 0.2 - Clinical Document Processing

### Added

- PDF extraction using pypdf
- Clinical text cleaning
- Overlapping chunking
- Source metadata
- Structured JSON processing

## Development Milestone 0.1 - Project Initialization

### Added

- Python development environment
- Git repository
- Project directory structure
- Dependency management
- Environment configuration
