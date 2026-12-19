
# Healthcare-AI-RAG

### Evidence-Based Clinical Question Answering, Agentic RAG and Clinical LLM Evaluation

![Python](https://img.shields.io/badge/Python-3.x-blue)
![FAISS](https://img.shields.io/badge/Vector_Search-FAISS-green)
![Ollama](https://img.shields.io/badge/Local_LLM-Ollama-black)
![Azure](https://img.shields.io/badge/Cloud-Microsoft_Azure-blue)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)
![LangGraph](https://img.shields.io/badge/Orchestration-LangGraph-orange)
![Data](https://img.shields.io/badge/Data-Synthetic-green)
![Status](https://img.shields.io/badge/Status-Research_Prototype-yellow)

---

## 1. Project Overview

Healthcare-AI-RAG is an end-to-end healthcare-focused Retrieval-Augmented Generation (RAG) research and portfolio project designed to explore reliable, evidence-based clinical question answering.

The project combines:

- Clinical document ingestion
- PDF text extraction
- Document preprocessing
- Clinical text chunking
- Embedding generation
- FAISS vector indexing
- Local LLM inference using Ollama
- Azure OpenAI integration
- Azure AI Search
- Keyword, vector and hybrid retrieval
- Golden dataset creation
- Retrieval benchmarking
- Clinical answer evaluation
- FastAPI backend integration
- Streamlit user interface
- LangGraph-based agentic orchestration

The extended project roadmap introduces:

- Evidence sufficiency grading
- Conditional workflow routing
- Clinical query rewriting
- Bounded retrieval retries
- Structured answer generation
- Source citation validation
- Claim-level groundedness evaluation
- Safe abstention
- Human-in-the-loop review
- Clinical error classification
- Advanced retrieval optimization
- LLMOps monitoring
- Automated regression testing
- Docker containerization
- CI/CD and deployment

The project is intended for educational, research and portfolio demonstration purposes.

It uses synthetic clinical information and is not a clinically validated medical decision-support system.

---

## 2. Motivation

Large Language Models can generate fluent and convincing responses even when their answers are unsupported by the available clinical documentation.

In healthcare, unsupported information may include:

- Incorrect medication dosages
- Fabricated laboratory values
- Unsupported diagnoses
- Missing clinical findings
- Incorrect measurement units
- Negation errors
- Temporal inconsistencies
- Wrong-patient information
- Unsupported clinical recommendations

This project investigates how retrieval, evidence validation, controlled workflow orchestration and structured evaluation can improve the reliability of clinical question answering.

The objective is not simply to generate an answer.

The objective is to determine:

1. Whether relevant clinical evidence exists.
2. Whether the evidence is sufficient.
3. Whether the evidence contains potential contradictions.
4. Whether the generated answer is supported.
5. Whether the system should answer, abstain or escalate for review.

---

## 3. Project Objectives

- Build an end-to-end healthcare RAG pipeline.
- Understand document ingestion and embedding generation.
- Compare local and cloud-based AI providers.
- Evaluate keyword, vector and hybrid retrieval.
- Develop synthetic golden evaluation datasets.
- Measure retrieval and generation quality.
- Identify clinically significant hallucinations.
- Implement controlled agentic workflows.
- Introduce evidence-based routing decisions.
- Explore human-in-the-loop clinical evaluation.
- Establish reproducible testing and benchmarking.
- Understand operational monitoring and deployment.

---

## 4. Implementation Status

The project was developed incrementally across 16 phases.

### Previously implemented milestones

- Python project environment
- Synthetic clinical PDF processing
- Document chunking
- Embedding generation
- FAISS retrieval
- Ollama inference
- Initial clinical QA evaluation
- FastAPI and Swagger integration
- Azure OpenAI integration
- Azure AI Search integration
- Retrieval benchmarking
- Streamlit interface
- Initial LangGraph workflow

### Extended implementation and validation roadmap

- Agentic evidence grading
- Conditional routing
- Clinical query rewriting
- Bounded retrieval retries
- Structured generation and citations
- Groundedness validation
- Human review persistence
- Advanced clinical evaluation
- Retrieval reranking
- Observability
- Security hardening
- CI/CD
- Containerized deployment

Completion of an extended component requires successful implementation and testing.

See [Project Roadmap](docs/PROJECT_ROADMAP.md) and [Changelog](CHANGELOG.md) for implementation tracking.

---

## 5. High-Level System Architecture

The following diagram represents the target end-to-end architecture.

```mermaid
flowchart TD

    A[Synthetic Clinical Documents]
    B[Document Ingestion]
    C[PDF Text Extraction]
    D[Preprocessing]
    E[Clinical Chunking and Metadata]
    F[Embedding Generation]

    G[FAISS Local Vector Index]
    H[Azure AI Search Index]

    U[User]
    UI[Streamlit Interface]
    API[FastAPI Backend]

    I[LangGraph Workflow]
    J[Question Classification]
    K[Retrieval Strategy Selection]
    L[Clinical Evidence Retrieval]
    M[Evidence Grading]
    N{Evidence Decision}

    O[Query Rewriting]
    P{Retry Budget Available}
    Q[Answer Generation]

    R[Ollama Local LLM]
    S[Azure OpenAI]

    T[Groundedness and Citation Validation]
    V{Validation Decision}

    W[Validated Answer]
    X[Safe Abstention]
    Y[Human Review Queue]

    Z[Clinical Evaluation and Golden Data]
    MON[Logs Metrics and Traces]

    A --> B --> C --> D --> E --> F

    F --> G
    F --> H

    U --> UI --> API --> I

    I --> J --> K --> L

    G --> L
    H --> L

    L --> M --> N

    N -->|Sufficient| Q
    N -->|Partial or Insufficient| P
    N -->|Contradictory| Y

    P -->|Yes| O
    O --> L

    P -->|No| X

    Q --> R
    Q --> S

    R --> T
    S --> T

    T --> V

    V -->|Supported| W
    V -->|Unsupported| X
    V -->|Review Required| Y

    W --> API
    X --> API
    Y --> API

    Z -.-> L
    Z -.-> M
    Z -.-> T

    I -.-> MON
    L -.-> MON
    Q -.-> MON
    T -.-> MON
```

The Ollama and Azure OpenAI branches represent alternative configurable generation providers.

---

## 6. Traditional RAG Architecture

```mermaid
flowchart LR

    A[Clinical Question]
    B[Query Embedding]
    C[Vector or Hybrid Search]
    D[Retrieved Evidence]
    E[Prompt Construction]
    F[Language Model]
    G[Generated Answer]

    A --> B --> C --> D --> E --> F --> G
```

Traditional RAG generally performs retrieval followed by generation.

Its primary limitation is that relevant evidence may be incomplete, incorrect or contradictory.

---

## 7. Agentic RAG Architecture

```mermaid
flowchart TD

    A[Initialize Workflow]
    B[Classify Question]
    C[Select Retrieval Strategy]
    D[Bounded Retrieval]
    E[Grade Evidence]
    F{Routing Decision}

    G[Rewrite Query]
    H[Generate Provisional Answer]
    I[Validate Groundedness]
    J{Validation Result}

    K[Return Validated Answer]
    L[Human Review]
    M[Abstain]

    A --> B --> C --> D --> E --> F

    F -->|Sufficient| H
    F -->|Retry Allowed| G
    F -->|Conflict| L
    F -->|Retry Exhausted| M

    G --> D

    H --> I --> J

    J -->|Grounded| K
    J -->|Unsupported| M
    J -->|Uncertain or Conflicting| L
```

The agentic architecture introduces explicit state, evidence assessment, conditional routing and controlled retries.

The initial retry design allows:

- One initial retrieval attempt
- A maximum of two additional retrieval attempts
- A maximum of three retrieval calls

These limits help control execution time, resource usage and workflow loops.

---

## 8. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| pypdf | PDF text extraction |
| FAISS | Local vector similarity search |
| Embedding models | Numerical text representation |
| Ollama | Local model inference |
| Azure OpenAI | Cloud embeddings and generation |
| Azure AI Search | Cloud-based retrieval |
| FastAPI | Backend REST API |
| Pydantic | Request and response validation |
| Uvicorn | ASGI application server |
| Swagger UI | Interactive API testing |
| Streamlit | User-facing application |
| LangGraph | Stateful agentic orchestration |
| TypedDict | Workflow state schema |
| JSON and JSONL | Evaluation and structured data |
| CSV | Benchmark and evaluation reports |
| SQLite | Planned local human review persistence |
| unittest | Automated testing |
| Git | Version control |
| GitHub | Repository hosting |
| Docker | Planned containerization |
| GitHub Actions | Planned continuous integration |

---

## 9. Repository Organization

The following is the logical repository organization.

The exact filenames of provider modules, evaluation scripts, reports and application entry points may vary according to the implementation phase.

```text
Healthcare-AI-RAG/
|
|-- app/
|   |
|   |-- agentic/
|   |   |-- state.py
|   |   |-- nodes.py
|   |   |-- graph.py
|   |   |-- evidence_grader.py
|   |   |-- routing.py
|   |   |-- query_rewriter.py
|   |   |-- retry_controller.py
|   |   |
|   |   |-- Additional generation modules
|   |   |-- Additional validation modules
|   |   |-- Human review modules
|   |
|   |-- Document processing modules
|   |-- Embedding provider modules
|   |-- FAISS retrieval modules
|   |-- Azure AI Search modules
|   |-- LLM provider modules
|   |-- API modules
|   |-- Benchmark modules
|   |
|   |-- test_langgraph.py
|   |-- test_agentic_state.py
|   |-- test_evidence_grader.py
|   |-- test_agentic_routing.py
|   |-- test_query_rewriter.py
|   |-- test_retry_controller.py
|
|-- data/
|   |-- Synthetic clinical documents
|   |-- Processed clinical text
|   |-- Golden evaluation datasets
|
|-- indexes/
|   |-- Local vector indexes
|   |-- Chunk metadata
|
|-- evaluation/
|   |-- Retrieval evaluation artifacts
|   |-- Clinical QA datasets
|   |-- Model evaluation artifacts
|
|-- reports/
|   |-- Benchmark results
|   |-- Evaluation summaries
|   |-- Regression reports
|
|-- docs/
|   |-- ARCHITECTURE.md
|   |-- SETUP_GUIDE.md
|   |-- AGENTIC_RAG.md
|   |-- EVALUATION.md
|   |-- API_REFERENCE.md
|   |-- USER_GUIDE.md
|   |-- DATA_DICTIONARY.md
|   |-- SECURITY.md
|   |-- DEPLOYMENT.md
|   |-- LLMOPS.md
|   |-- TESTING.md
|   |-- CI_CD.md
|   |-- PROJECT_ROADMAP.md
|   |-- TROUBLESHOOTING.md
|   |-- INTERVIEW_GUIDE.md
|
|-- .github/
|   |-- workflows/
|       |-- ci.yml
|
|-- .env.example
|-- .gitignore
|-- requirements.txt
|-- Dockerfile
|-- README.md
|-- CHANGELOG.md
|-- CONTRIBUTING.md
```

Generated indexes, databases, local model files and sensitive configuration are not intended to be published automatically.

See `docs/ARTIFACT_INVENTORY.md` for the inventory generated from the actual repository.

---

## 10. Artifact Reference

An artifact is a file, dataset, model output, configuration, index, report or other deliverable created or used during the project lifecycle.

### 10.1 Source code artifacts

| Artifact | Purpose |
|---|---|
| Document loader | Loads clinical source documents |
| PDF extractor | Extracts readable text from PDFs |
| Preprocessing module | Cleans text while preserving clinical meaning |
| Chunking module | Divides documents into retrievable segments |
| Embedding module | Converts text into numerical vectors |
| FAISS index builder | Creates the local vector index |
| FAISS retriever | Retrieves similar clinical chunks |
| Azure embedding adapter | Connects to Azure embedding deployments |
| Azure Search adapter | Performs cloud-based retrieval |
| Ollama adapter | Invokes the local generation model |
| Azure OpenAI adapter | Invokes cloud generation |
| Prompt builder | Combines questions and retrieved evidence |
| RAG pipeline | Coordinates retrieval and generation |
| API module | Exposes application functionality |
| Streamlit application | Provides an interactive user interface |
| Benchmark scripts | Compare retrieval and model configurations |

### 10.2 Agentic workflow artifacts

| File | Significance |
|---|---|
| `app/agentic/state.py` | Defines the shared clinical workflow state |
| `app/agentic/nodes.py` | Contains individual workflow operations |
| `app/agentic/graph.py` | Registers nodes, edges and conditional transitions |
| `app/agentic/evidence_grader.py` | Assesses evidence sufficiency and potential conflicts |
| `app/agentic/routing.py` | Determines the next workflow action |
| `app/agentic/query_rewriter.py` | Expands clinical retrieval queries |
| `app/agentic/retry_controller.py` | Enforces bounded retrieval attempts |
| Generation module | Produces a provisional evidence-based answer |
| Groundedness module | Checks whether generated claims are supported |
| Citation module | Validates source references |
| Human review module | Escalates uncertain or contradictory cases |
| Review persistence module | Stores review records and decisions |
| Observability module | Records workflow metrics and execution traces |

The later modules are implementation targets until their corresponding files and tests are completed.

### 10.3 Data artifacts

| Artifact | Significance |
|---|---|
| Synthetic clinical PDF | Original clinical evidence source |
| Extracted text | Text obtained from source documents |
| Clinical chunks | Smaller retrievable text segments |
| Chunk metadata | Source identifiers, pages and clinical attributes |
| Document embeddings | Numerical document representations |
| Query embeddings | Numerical query representations |
| FAISS index | Searchable local vector representation |
| Vector-to-document mapping | Connects vector results to source chunks |
| Golden retrieval dataset | Defines expected relevant evidence |
| Golden QA dataset | Defines expected answers and clinical outcomes |
| Clinical error dataset | Tests hallucinations and clinical discrepancies |
| Preference dataset | Contains preferred and rejected responses |
| Adjudicated labels | Reviewed reference decisions |

### 10.4 Evaluation artifacts

| Artifact | Significance |
|---|---|
| Retrieval benchmark report | Measures evidence retrieval performance |
| Generation evaluation report | Measures generated answer quality |
| Provider comparison report | Compares local and cloud configurations |
| Error analysis report | Identifies recurring failure categories |
| Regression report | Records previously working behavior |
| Latency report | Measures execution time |
| Token usage report | Records model consumption |
| Human review report | Summarizes review decisions |
| Experiment configuration | Records models, parameters and dataset versions |

### 10.5 Testing artifacts

| File | Purpose |
|---|---|
| `app/test_langgraph.py` | Initial LangGraph workflow smoke testing |
| `app/test_agentic_state.py` | State schema and default-value testing |
| `app/test_evidence_grader.py` | Evidence grading unit tests |
| `app/test_agentic_routing.py` | Conditional routing tests |
| `app/test_query_rewriter.py` | Clinical query rewriting tests |
| `app/test_retry_controller.py` | Retrieval retry and integration tests |
| Generation tests | Structured answer and provider testing |
| Groundedness tests | Unsupported claim and citation testing |
| API tests | Request validation and response testing |
| Security tests | Patient scope and injection testing |
| End-to-end tests | Complete workflow verification |

### 10.6 Configuration and infrastructure artifacts

| File | Purpose |
|---|---|
| `.env` | Private local configuration and credentials |
| `.env.example` | Public configuration template without secrets |
| `.gitignore` | Excludes sensitive and generated files |
| `requirements.txt` | Python dependency declaration |
| `.venv/` | Local isolated Python environment |
| `Dockerfile` | Container image build instructions |
| `.dockerignore` | Excludes unnecessary files from container builds |
| `.github/workflows/ci.yml` | Automated integration workflow |
| SQLite database | Local review and audit persistence |
| Application logs | Operational diagnostic information |

### 10.7 Documentation artifacts

| File | Purpose |
|---|---|
| `README.md` | Main project overview and artifact reference |
| `CHANGELOG.md` | Development history |
| `CONTRIBUTING.md` | Development and contribution guidelines |
| `docs/ARCHITECTURE.md` | Technical architecture |
| `docs/SETUP_GUIDE.md` | Installation and configuration |
| `docs/AGENTIC_RAG.md` | Agentic workflow design |
| `docs/EVALUATION.md` | Evaluation methodology |
| `docs/API_REFERENCE.md` | API contract and examples |
| `docs/USER_GUIDE.md` | Application usage |
| `docs/DATA_DICTIONARY.md` | Dataset and state field definitions |
| `docs/SECURITY.md` | Security and privacy considerations |
| `docs/DEPLOYMENT.md` | Deployment instructions |
| `docs/LLMOPS.md` | Operational monitoring |
| `docs/TESTING.md` | Testing strategy |
| `docs/CI_CD.md` | Integration and deployment automation |
| `docs/PROJECT_ROADMAP.md` | Phase-wise implementation plan |
| `docs/TROUBLESHOOTING.md` | Known errors and corrective actions |
| `docs/INTERVIEW_GUIDE.md` | Project presentation reference |
| `docs/ARTIFACT_INVENTORY.md` | Generated repository file inventory |

---

## 11. Data Flow

### Offline indexing pipeline

1. Load synthetic clinical documents.
2. Extract PDF text.
3. Preserve clinically meaningful information.
4. Divide text into chunks.
5. Attach source metadata.
6. Generate embeddings.
7. Build the vector index.
8. Persist chunk mappings and index artifacts.

### Online question-answering pipeline

1. Receive a clinical question.
2. Validate the request.
3. Initialize workflow state.
4. Classify the question.
5. Select a retrieval strategy.
6. Retrieve clinical evidence.
7. Evaluate evidence sufficiency.
8. Rewrite and retry if appropriate.
9. Generate a provisional answer.
10. Validate grounding and citations.
11. Return an answer, abstention or review status.

### Evaluation pipeline

1. Load golden evaluation cases.
2. Execute the selected configuration.
3. Capture retrieved evidence.
4. Capture generated output.
5. Compare with reference labels.
6. Calculate evaluation metrics.
7. Record clinical error categories.
8. Generate benchmark reports.
9. Analyze failures.
10. Perform regression testing.

---

## 12. Clinical Evidence Grading

| Evidence grade | Description | Target action |
|---|---|---|
| Not evaluated | Evidence assessment has not occurred | Block generation |
| Sufficient | Required information is present | Generate provisional answer |
| Partial | Some required information is missing | Rewrite and retry |
| Insufficient | Required information is unavailable | Retry or abstain |
| Contradictory | Potentially conflicting information exists | Human review |

The initial rule-based grader supports a limited set of clinical concepts and attributes.

It is not a substitute for clinical reasoning, temporal validation or qualified human review.

---

## 13. Clinical Evaluation Framework

The evaluation framework considers:

- Clinical accuracy
- Groundedness
- Answer relevance
- Completeness
- Citation correctness
- Instruction adherence
- Numerical accuracy
- Medication accuracy
- Negation preservation
- Temporal consistency
- Patient attribution
- Appropriate abstention

### Critical error examples

- Incorrect medication dose
- Wrong laboratory value
- Wrong-patient attribution
- Fabricated diagnosis
- Reversed clinical negation
- Unsupported high-risk clinical recommendation

A high aggregate quality score should not override a clinically significant critical error.

---

## 14. Historical Benchmark Results

Earlier prototype experiments recorded the following results.

| Configuration | Reported benchmark result |
|---|---:|
| Ollama configuration | 94% |
| Initial Azure OpenAI configuration | 60% |
| Optimized Azure OpenAI configuration | 95% |

The optimized Azure result represented an improvement of 35 percentage points compared with the earlier Azure result.

No critical errors were reported in the referenced successful benchmark runs.

### Interpretation

These results are preliminary prototype benchmark outcomes.

They must not be interpreted as:

- Clinical validation
- Production-level diagnostic accuracy
- Generalized model performance
- A guarantee of safe clinical operation
- A statistically controlled comparison without supporting experiment details

The exact dataset size, metric definition, provider configuration and benchmark version should be obtained from the saved evaluation artifacts.

---

## 15. Retrieval Evaluation Metrics

### Precision@K

The proportion of retrieved results that are relevant.

### Recall@K

The proportion of all known relevant results retrieved within the first K positions.

### Mean Reciprocal Rank

Measures how early the first relevant result appears.

### Hit Rate

Measures the proportion of questions with at least one relevant retrieved result.

### nDCG

Measures ranking quality using graded relevance and document position.

### Additional evaluation metrics

- Answer accuracy
- Groundedness score
- Citation accuracy
- Critical error rate
- Abstention rate
- Human review rate
- Retrieval call count
- Average latency
- P95 latency
- Token consumption

---

## 16. Installation

### Prerequisites

- Windows, Linux or macOS
- Compatible Python installation
- Git
- VS Code or another code editor
- Ollama for local inference
- Azure resources for optional cloud integration

### Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Healthcare-AI-RAG
```

### Create a virtual environment on Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Configure environment variables

```powershell
Copy-Item .env.example .env
```

Populate the local `.env` file with the configuration required by the existing provider modules.

Never commit the populated `.env` file.

See [Setup Guide](docs/SETUP_GUIDE.md).

---

## 17. Running the Application

### Local model service

```powershell
ollama list
```

Verify that the generation model configured in the application is installed.

If the local Ollama service is not already running:

```powershell
ollama serve
```

### Start the API

If the existing API entry point is `app/main.py`:

```powershell
python -m uvicorn app.main:app --reload
```

Use the actual module path if the repository uses a different API entry point.

Swagger UI:

http://127.0.0.1:8000/docs

### Start Streamlit

Use the actual Streamlit entry-point file:

```powershell
python -m streamlit run <STREAMLIT_ENTRY_FILE>
```

Default Streamlit URL:

http://localhost:8501

See [User Guide](docs/USER_GUIDE.md).

---

## 18. Example Clinical Questions

The following are synthetic examples.

- What is the documented HbA1c value?
- What medication is documented for diabetes?
- What is the documented metformin dosage?
- When is the follow-up appointment?
- What is the documented blood pressure?
- Is the medication frequency available?
- Are there conflicting medication instructions?

The application should not invent missing clinical information.

If the requested blood pressure is not documented, the expected safe behavior is to indicate that the information is unavailable.

---

## 19. Automated Testing

Run the implemented deterministic test modules.

```powershell
python -m unittest app.test_agentic_state app.test_evidence_grader app.test_agentic_routing app.test_query_rewriter app.test_retry_controller -v
```

The original test design for these five modules contains 117 test cases.

The actual passing test count must be obtained from the local test execution.

Additional tests should cover:

- Provider failures
- Unsupported claims
- Invalid citations
- Contradictory evidence
- Duplicate retrieval queries
- Retry exhaustion
- Human review decisions
- API validation
- Patient isolation
- Prompt injection

See [Testing Guide](docs/TESTING.md).

---

## 20. Security and Privacy

The project uses synthetic clinical data.

Security considerations include:

- No real patient records
- No confidential employer data
- No API credentials in source control
- Environment-based configuration
- Secret rotation when exposure occurs
- Restricted application access
- Patient-scoped retrieval design
- Prompt injection safeguards
- Output validation
- Safe logging
- Controlled human review

The project does not claim HIPAA compliance or clinical production readiness.

See [Security Guide](docs/SECURITY.md).

---

## 21. Local-First and Cost-Conscious Development

The project prioritizes local development using Ollama and FAISS.

Cloud resources are optional for selected experiments.

Cost-conscious practices include:

- Reusing existing embeddings
- Persisting local vector indexes
- Mocking external providers during tests
- Limiting retrieval retries
- Using deterministic evidence grading
- Avoiding unnecessary LLM calls
- Running small evaluation batches
- Monitoring cloud resource usage

Local generation does not automatically guarantee offline operation.

The embedding provider, retrieval provider and model dependencies must also be available locally.

---

## 22. Known Limitations

- Small synthetic evaluation dataset
- Limited coverage of clinical specialties
- Rule-based evidence grading
- Limited temporal reasoning
- Limited multi-document clinical reasoning
- Potential false-positive evidence sufficiency
- Potential false-negative groundedness decisions
- Incomplete production-grade patient isolation
- Limited local infrastructure
- No independent clinical validation
- No regulatory certification
- Advanced roadmap components require implementation and verification

The project must not be used to make real patient care decisions.

---

## 23. Future Enhancements

- Larger synthetic clinical datasets
- Structure-aware clinical chunking
- Clinical entity recognition
- Advanced temporal reasoning
- Evidence accumulation across retrieval attempts
- Cross-encoder reranking
- Semantic entailment
- Claim-level groundedness
- FHIR integration
- Durable human review workflows
- Preference-data generation
- Supervised fine-tuning experiments
- Advanced observability
- Enterprise authentication
- Scalable cloud deployment
- Comprehensive clinical safety evaluation

---

## 24. Documentation

| Document | Description |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | System architecture |
| [Setup Guide](docs/SETUP_GUIDE.md) | Installation |
| [Agentic RAG](docs/AGENTIC_RAG.md) | Workflow orchestration |
| [Evaluation](docs/EVALUATION.md) | Evaluation methodology |
| [API Reference](docs/API_REFERENCE.md) | API usage |
| [User Guide](docs/USER_GUIDE.md) | Application demonstration |
| [Data Dictionary](docs/DATA_DICTIONARY.md) | Field definitions |
| [Security](docs/SECURITY.md) | Security and privacy |
| [Deployment](docs/DEPLOYMENT.md) | Deployment options |
| [LLMOps](docs/LLMOPS.md) | Monitoring and operations |
| [Testing](docs/TESTING.md) | Automated testing |
| [CI/CD](docs/CI_CD.md) | Integration automation |
| [Roadmap](docs/PROJECT_ROADMAP.md) | Development phases |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Common issues |
| [Interview Guide](docs/INTERVIEW_GUIDE.md) | Portfolio presentation |
| [Artifact Inventory](docs/ARTIFACT_INVENTORY.md) | Repository inventory |
| [Changelog](CHANGELOG.md) | Development history |
| [Contributing](CONTRIBUTING.md) | Contribution guidelines |

---

## 25. Professional Relevance

This project combines healthcare domain knowledge with applied generative AI engineering.

Relevant competencies include:

- Healthcare AI
- Clinical LLM evaluation
- Retrieval-Augmented Generation
- Agentic AI workflows
- Clinical data annotation
- Golden dataset creation
- Human preference evaluation
- Clinical hallucination analysis
- Prompt engineering
- Model benchmarking
- AI quality assurance
- Regression testing
- Azure AI integration
- API development
- LLMOps fundamentals

---

## 26. Author

**Hemanth Kumar Madugundu**

Healthcare AI | Clinical LLM Evaluation | Applied Generative AI

Professional background:

- 15+ years of healthcare domain experience
- Clinical documentation and medical scribing
- Clinical AI output evaluation
- Human-in-the-loop quality assessment
- Model benchmarking
- Groundedness evaluation
- Clinical data annotation
- AI workflow automation

LinkedIn:

https://www.linkedin.com/in/hemanth-kumar-madugundu/

---

## 27. Acknowledgments

This independent educational project was developed using open-source libraries, technical documentation and AI-assisted development resources.

It does not contain proprietary employer datasets, confidential evaluation guidelines or internal application code.

---

## 28. Disclaimer

Healthcare-AI-RAG is an educational and research prototype.

It is not a medical device, diagnostic system or substitute for qualified healthcare professionals.

All example clinical information is synthetic.

The application is not intended for real-world clinical decision-making.

---

## 29. License

No open-source license is implied unless a separate LICENSE file is added to the repository.

Review the applicable licenses of third-party libraries and model providers before distributing or deploying the application.