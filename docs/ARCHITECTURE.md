
# Healthcare-AI-RAG — Technical Architecture

## 1. Purpose

This document describes the architecture, components, data flow, design decisions and limitations of the Healthcare-AI-RAG research prototype.

The architecture supports local and cloud-based retrieval and generation, with an extended agentic workflow for clinical evidence assessment.

## 2. Architectural Principles

- Modularity
- Separation of concerns
- Provider-independent interfaces
- Evidence-based generation
- Reproducible evaluation
- Controlled workflow execution
- Privacy-oriented development
- Local-first experimentation
- Safe failure handling

## 3. Logical Architecture

```mermaid
flowchart TB

    subgraph Presentation
        UI[Streamlit]
        SW[Swagger UI]
    end

    subgraph Application
        API[FastAPI]
        VAL[Request Validation]
    end

    subgraph Orchestration
        GRAPH[LangGraph]
        STATE[Clinical Workflow State]
        ROUTE[Conditional Routing]
    end

    subgraph Retrieval
        FAISS[FAISS]
        AZSEARCH[Azure AI Search]
        REWRITE[Query Rewriting]
    end

    subgraph Generation
        OLLAMA[Ollama]
        AZURE[Azure OpenAI]
    end

    subgraph ClinicalValidation
        GRADE[Evidence Grading]
        GROUND[Groundedness]
        CITE[Citation Validation]
        REVIEW[Human Review]
    end

    subgraph Data
        DOCS[Synthetic Clinical Documents]
        GOLD[Golden Evaluation Data]
        META[Chunk Metadata]
    end

    subgraph Operations
        LOG[Logging]
        METRIC[Metrics]
        TRACE[Execution Traces]
        TEST[Regression Tests]
    end

    UI --> API
    SW --> API
    API --> VAL --> GRAPH

    GRAPH --> STATE
    GRAPH --> ROUTE

    GRAPH --> FAISS
    GRAPH --> AZSEARCH
    GRAPH --> REWRITE

    GRAPH --> OLLAMA
    GRAPH --> AZURE

    GRAPH --> GRADE
    GRAPH --> GROUND
    GRAPH --> CITE
    GRAPH --> REVIEW

    DOCS --> FAISS
    DOCS --> AZSEARCH
    META --> FAISS
    META --> AZSEARCH

    GOLD --> TEST

    GRAPH -.-> LOG
    GRAPH -.-> METRIC
    GRAPH -.-> TRACE
```

This diagram describes the target architecture, including extended components that require implementation and validation.

## 4. Data Ingestion Layer

Responsibilities:

- Load synthetic clinical documents.
- Extract PDF text.
- Preserve clinical terminology.
- Identify document boundaries.
- Attach source metadata.
- Prepare text for chunking.

Input:

Synthetic clinical PDF documents.

Output:

Extracted clinical text and metadata.

## 5. Chunking Layer

Chunking divides documents into smaller segments.

Important parameters:

- Chunk size
- Chunk overlap
- Document section
- Source page
- Chunk identifier

Clinical information such as medication names, dosage, frequency, units and negation should remain associated wherever possible.

## 6. Embedding Layer

The embedding layer converts text into numerical vectors.

Document and query embeddings must use compatible embedding models.

Changing the embedding model generally requires rebuilding the corresponding index.

## 7. Retrieval Layer

### Local retrieval

FAISS provides vector similarity search.

Associated metadata connects vector results to source documents.

### Cloud retrieval

Azure AI Search supports keyword, vector and hybrid retrieval.

### Retrieval strategy

The selected strategy depends on question characteristics and available provider capabilities.

Exact clinical terms may benefit from lexical retrieval.

Semantic questions may benefit from vector retrieval.

Hybrid retrieval can combine both approaches.

## 8. Generation Layer

The generation layer receives:

- Original clinical question
- Retrieved evidence
- Source identifiers
- Prompt instructions
- Model configuration

It produces a provisional answer.

Ollama and Azure OpenAI are configurable alternative providers.

## 9. Agentic Orchestration Layer

LangGraph coordinates the clinical workflow.

Core components:

- Shared state
- Workflow nodes
- Directed edges
- Conditional transitions
- Controlled cycles
- Terminal outcomes

## 10. Clinical Workflow Sequence

```mermaid
sequenceDiagram

    participant U as User
    participant A as API
    participant G as LangGraph
    participant R as Retriever
    participant E as Evidence Grader
    participant L as LLM
    participant V as Validator

    U->>A: Clinical question
    A->>G: Validated request
    G->>R: Retrieve evidence
    R-->>G: Clinical chunks
    G->>E: Grade evidence
    E-->>G: Evidence decision

    alt Sufficient evidence
        G->>L: Question and evidence
        L-->>G: Provisional answer
        G->>V: Validate answer
        V-->>G: Validation outcome
    else Insufficient evidence
        G->>G: Rewrite query
        G->>R: Bounded retrieval retry
    else Contradictory evidence
        G->>G: Human review route
    end

    G-->>A: Final workflow state
    A-->>U: Answer or safe status
```

## 11. State Management

The state records:

- Original question
- Current retrieval query
- Question classification
- Retrieval provider
- Search mode
- LLM provider
- Retrieved chunks
- Evidence grade
- Retry counters
- Query history
- Provisional answer
- Groundedness outcome
- Review status
- Execution trace

Nodes should return explicit state updates.

State initialization should occur once per workflow invocation.

Retry operations should not reset the entire workflow.

## 12. Failure Handling

| Failure | Expected behavior |
|---|---|
| Missing evidence | Rewrite or abstain |
| Contradictory evidence | Human review |
| Retrieval failure | Controlled failure or abstention |
| Invalid model response | Reject or bounded correction |
| Unsupported claim | Block final answer |
| Invalid citation | Reject unsupported response |
| Retry limit exceeded | Stop execution |
| Invalid state | Fail closed |

## 13. Design Decisions

| Decision | Rationale | Trade-off |
|---|---|---|
| FAISS for local retrieval | Low infrastructure cost | Limited database capabilities |
| Ollama for local inference | Reduced cloud dependency | Local hardware constraints |
| Azure integration | Enterprise-oriented experimentation | Cloud cost and connectivity |
| Deterministic evidence grading | Reproducibility | Limited semantic reasoning |
| LangGraph orchestration | Explicit workflow control | Additional implementation complexity |
| Bounded retries | Predictable execution | May miss recoverable evidence |
| Synthetic data | Privacy protection | Limited clinical realism |
| Human review | Escalation of uncertainty | Additional review workload |

## 14. Scalability Strategy

Future scaling may involve:

- Asynchronous ingestion
- Distributed document processing
- Managed search infrastructure
- Stateless API services
- Durable workflow state
- Background evaluation workers
- Model request concurrency controls
- Authenticated tenant isolation
- Centralized monitoring

## 15. Architecture Limitations

The prototype does not establish production-grade clinical safety.

The initial retrieval retry design may replace previous evidence rather than accumulate it.

Future implementations should preserve relevant evidence across attempts while maintaining patient scope, provenance and context limits.

Clinical temporal reasoning, access control and semantic validation require further development.