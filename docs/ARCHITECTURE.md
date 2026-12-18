
# System Architecture

## 1. Architecture Overview

The Healthcare AI RAG application follows a modular architecture
that separates document processing, embedding generation, retrieval,
language model inference, application interfaces, and evaluation.

The architecture supports local, hybrid, and cloud-enabled
execution configurations.

## 2. Document Ingestion Pipeline

```mermaid
flowchart LR
    A[Clinical PDF] --> B[pypdf Extraction]
    B --> C[Text Cleaning]
    C --> D[Overlapping Chunking]
    D --> E[Structured JSON]
    E --> F[Embedding Generation]
    F --> G[Vector Index]
```

The ingestion pipeline extracts clinical text from PDF documents,
cleans the extracted text, and divides it into overlapping chunks.

Each chunk retains:

- Source document name
- Page number
- Chunk identifier
- Clinical text

The initial implementation uses a chunk size of 100 words
with an overlap of 20 words.

## 3. Local Retrieval Architecture

The local retrieval pipeline uses the all-MiniLM-L6-v2
sentence-transformer model to generate 384-dimensional embeddings.

FAISS IndexFlatL2 provides exact vector similarity retrieval.

The local retriever loads the processed clinical chunks and
constructs the vector index during initialization.

Persistent FAISS index storage is a future enhancement.

## 4. Cloud Retrieval Architecture

The cloud retrieval pipeline uses Azure OpenAI embeddings
and Azure AI Search.

The Azure embedding dimensions are configured through
environment variables and validated during embedding generation.

Azure AI Search supports:

- HNSW vector retrieval
- BM25 keyword retrieval
- Hybrid retrieval using Reciprocal Rank Fusion

Clinical text, vectors, and source metadata are stored
within the Azure Search index.

Deterministic document identifiers support repeatable ingestion.

Batch processing reduces embedding request overhead.

## 5. Retrieval Provider Abstraction

The RetrievalProvider class provides a common interface
for local and cloud retrieval.

```mermaid
flowchart TD
    A[Clinical Question] --> B[Retrieval Provider Router]
    B --> C[FAISS Retriever]
    B --> D[Azure Retriever]
    D --> E[Vector Search]
    D --> F[Keyword Search]
    D --> G[Hybrid Search]
    C --> H[Retrieved Evidence]
    E --> H
    F --> H
    G --> H
```

Retrievers are initialized lazily and reused during application
execution.

## 6. Generation Architecture

The LLM provider abstraction supports:

- Ollama with Llama 3.2 3B
- Azure OpenAI

Both providers receive a clinical system prompt and retrieved
clinical context.

The generation layer instructs models to preserve documented
clinical facts, avoid unsupported information, and abstain
when relevant evidence is unavailable.

## 7. API Architecture

FastAPI exposes the clinical question-answering functionality
through REST endpoints.

The API supports:

- Request validation
- Retrieval provider selection
- Search mode selection
- LLM provider selection
- Source metadata
- Retrieved clinical text
- Latency measurements
- Generation token usage

## 8. Frontend Architecture

Streamlit provides an interactive clinical information
retrieval interface.

A separate evaluation dashboard presents retrieval benchmark
metrics, test case details, and CSV export.

## 9. Agentic Architecture

The initial LangGraph workflow is under development.

```mermaid
flowchart TD
    A[START] --> B[Initialize State]
    B --> C[Classify Clinical Question]
    C --> D[Select Retrieval Strategy]
    D --> E[Retrieve Clinical Evidence]
    E --> F[END]
```

The initial implementation focuses on state management,
clinical classification, retrieval routing, and execution tracing.

## 10. Planned Agentic Workflow

```mermaid
flowchart TD
    A[Clinical Question] --> B[Classify Question]
    B --> C[Select Retrieval Strategy]
    C --> D[Retrieve Evidence]
    D --> E{Evidence Sufficient?}

    E -->|Yes| F[Generate Clinical Answer]
    E -->|No| G{Retry Available?}

    G -->|Yes| H[Rewrite Query]
    H --> D

    G -->|No| I[Abstain]

    F --> J{Answer Grounded?}
    J -->|Yes| K[Return Answer]
    J -->|No| L[Human Review]

    I --> M[END]
    K --> M
    L --> M
```

Evidence grading, conditional routing, query rewriting,
groundedness verification, and human review are planned
extensions rather than completed production capabilities.

## 11. Design Principles

- Modular software architecture
- Separation of concerns
- Configuration-driven provider selection
- Reusable retrieval and generation components
- Evidence preservation
- Human-centered clinical quality evaluation
- Bounded agentic execution
- Cost-conscious cloud integration
- Responsible AI development

## 12. Scalability Considerations

Future scalability improvements include:

- Incremental document indexing
- Persistent local vector storage
- Metadata-based patient and document filtering
- Asynchronous processing
- Embedding caching
- Concurrent request management
- Container deployment
- Centralized monitoring
- Secure identity and secret management
