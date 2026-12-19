
# Healthcare-AI-RAG Portfolio and Interview Guide

## 1. Project Summary

Healthcare-AI-RAG is a personal research prototype exploring evidence-based clinical question answering using retrieval-augmented generation, local and cloud model providers, structured evaluation and agentic workflow orchestration.

## 2. Problem Statement

Language models may generate fluent clinical information that is unsupported by the available source documentation.

The project investigates how retrieval, evidence assessment, validation and controlled workflow decisions can improve reliability.

## 3. Technical Stack

- Python
- FAISS
- Ollama
- Azure OpenAI
- Azure AI Search
- FastAPI
- Streamlit
- LangGraph
- Automated testing

## 4. Project Explanation

The project begins with synthetic clinical PDF documents.

Documents are extracted, preprocessed, chunked and converted into embeddings.

FAISS provides local vector retrieval, while Azure AI Search supports cloud-based retrieval experimentation.

Ollama and Azure OpenAI provide configurable generation capabilities.

Golden datasets and benchmark scripts evaluate retrieval and generated answers.

The agentic extension introduces shared workflow state, evidence grading, conditional routing, query rewriting, bounded retries, groundedness validation and human review.

Extended features should be described as completed only after implementation and testing.

## 5. Key Design Decisions

### Why RAG?

External clinical evidence can be retrieved at inference time without retraining the language model.

### Why FAISS?

Efficient local vector search with minimal infrastructure requirements.

### Why Ollama?

Local experimentation with reduced cloud dependency.

### Why Azure?

Experience with cloud-based model and search integration.

### Why LangGraph?

Explicit state management, conditional routing and controlled workflow cycles.

### Why deterministic evidence grading?

Reproducibility, low cost and predictable initial behavior.

## 6. Historical Benchmark Results

- Ollama configuration: approximately 94%.
- Initial Azure configuration: approximately 60%.
- Optimized Azure configuration: approximately 95%.

These are preliminary prototype benchmark results.

They must not be described as clinically validated accuracy.

## 7. Important Technical Challenges

- Embedding configuration
- Retrieval quality
- Golden label integrity
- FastAPI execution
- LangGraph integration
- Module import errors
- GitHub secret protection

## 8. Clinical Evaluation Considerations

- Groundedness
- Clinical accuracy
- Completeness
- Citation correctness
- Medication accuracy
- Numerical consistency
- Negation preservation
- Temporal reasoning
- Appropriate abstention
- Human review

## 9. Demonstration Plan

1. Explain the problem.
2. Present the architecture.
3. Show the synthetic source document.
4. Demonstrate a supported question.
5. Demonstrate missing information.
6. Explain agentic routing.
7. Show benchmark artifacts.
8. Run selected tests.
9. Discuss limitations.
10. Describe future enhancements.

## 10. Core Interview Questions

### What is RAG?

Retrieval-Augmented Generation combines external information retrieval with language model generation.

### Does RAG eliminate hallucinations?

No. It reduces selected risks but requires retrieval evaluation and output validation.

### What is groundedness?

Whether generated claims are supported by the supplied evidence.

### What is evidence sufficiency?

Whether available information is adequate to answer the question.

### What is hybrid retrieval?

A combination of lexical and vector retrieval.

### What is Agentic RAG?

A RAG architecture with conditional decisions, stateful orchestration and controlled iterative operations.

### What is human-in-the-loop?

Incorporating human judgment into an automated AI workflow.

### How is the project evaluated?

Using synthetic golden datasets, retrieval metrics, answer evaluation, clinical error analysis and regression testing.

## 11. Professional Relevance

The project connects healthcare domain experience with:

- Clinical AI evaluation
- Human feedback
- Golden dataset development
- Model benchmarking
- Applied generative AI
- AI quality engineering
- Retrieval systems
- Agentic workflows

## 12. Limitations

The project is a synthetic-data research prototype.

It is not a production healthcare application.

The dataset is limited, and advanced clinical reasoning, security and validation require further development.

## 13. Development Transparency

The project was implemented incrementally using technical documentation, open-source libraries and AI-assisted development.

Claims about implementation, benchmarks and testing should be supported by actual repository artifacts.