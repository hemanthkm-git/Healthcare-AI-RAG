
# Healthcare AI RAG & Clinical Documentation Assistant

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Azure](https://img.shields.io/badge/Microsoft-Azure-0078D4)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_AI-green)
![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-orange)
![Status](https://img.shields.io/badge/Status-In_Development-yellow)

## Overview

Healthcare AI RAG is an end-to-end clinical document intelligence
and Retrieval-Augmented Generation (RAG) application designed to
retrieve, analyze, and generate evidence-grounded responses from
clinical documentation.

The project combines healthcare domain expertise with generative AI,
clinical natural language processing, vector retrieval, cloud AI
services, model evaluation, and agentic workflow orchestration.

It supports both local and cloud-based AI configurations, enabling
comparative evaluation of retrieval strategies, language models,
clinical factual accuracy, groundedness, completeness, hallucination
avoidance, and application performance.

The project is developed as a healthcare AI engineering portfolio
using exclusively synthetic clinical documentation.

## Problem Statement

Clinical documentation contains valuable information about diagnoses,
medications, medical history, treatment plans, and follow-up care.

Traditional keyword-based search may struggle to identify relevant
clinical information when terminology varies.

Large language models can also generate unsupported clinical claims
when adequate source evidence is unavailable.

This project explores how retrieval-augmented generation, clinical
quality evaluation, and controlled agentic workflows can improve
evidence-grounded clinical information retrieval while reducing
unsupported responses.

## Project Objectives

- Develop an end-to-end clinical RAG pipeline.
- Extract and process clinical information from PDF documents.
- Implement local and cloud-based embedding generation.
- Compare vector, keyword, and hybrid retrieval strategies.
- Integrate local and cloud-based language models.
- Preserve clinical evidence and source metadata.
- Evaluate clinical answer quality and groundedness.
- Measure retrieval quality, latency, and token usage.
- Implement controlled agentic workflows using LangGraph.
- Establish a scalable foundation for future cloud deployment.

## Key Features

### Clinical Document Processing

- PDF text extraction using pypdf.
- Clinical text cleaning and normalization.
- Overlapping text chunking.
- Source document, page, and chunk metadata preservation.
- Structured JSON-based document processing.

### Retrieval-Augmented Generation

- Local sentence-transformer embeddings.
- FAISS exact vector similarity search.
- Azure OpenAI embedding generation.
- Azure AI Search vector indexing.
- BM25 keyword search.
- HNSW approximate nearest-neighbor search.
- Hybrid retrieval using Reciprocal Rank Fusion.
- Configurable Top-K retrieval.
- Evidence-grounded clinical answer generation.

### Multi-Provider AI Architecture

Retrieval providers:

- Local FAISS
- Azure AI Search

Generation providers:

- Ollama with Llama 3.2 3B
- Azure OpenAI

Azure AI Search supports vector, keyword, and hybrid retrieval.

### Clinical AI Evaluation

- Human-annotated golden retrieval datasets.
- Clinical factual accuracy evaluation.
- Groundedness assessment.
- Clinical completeness evaluation.
- Hallucination avoidance assessment.
- Instruction adherence evaluation.
- Critical clinical error identification.
- Missing-information abstention testing.
- Precision@K, Recall@K, Hit Rate, and MRR.
- Retrieval and generation latency tracking.
- Generation token usage monitoring.

### Application Interfaces

- FastAPI REST API.
- Interactive Swagger API documentation.
- Streamlit clinical question-answering interface.
- Configurable retrieval and generation providers.
- Retrieved clinical evidence inspection.
- Retrieval evaluation dashboard.
- Benchmark summary CSV export.

### Agentic AI — In Development

- LangGraph StateGraph orchestration.
- Shared clinical workflow state.
- Rule-based clinical question classification.
- Dynamic retrieval strategy selection.
- Workflow execution tracing.

Planned agentic capabilities include evidence sufficiency grading,
query rewriting, bounded retrieval retries, groundedness verification,
conditional abstention, and human-in-the-loop review.

## System Architecture

```mermaid
flowchart TD
    A[Clinical PDF Documents] --> B[PDF Text Extraction]
    B --> C[Clinical Text Cleaning]
    C --> D[Text Chunking and Metadata]

    D --> E[Local Embeddings]
    D --> F[Azure OpenAI Embeddings]

    E --> G[FAISS Vector Index]
    F --> H[Azure AI Search Index]

    I[Streamlit User Interface] --> J[FastAPI REST API]
    J --> K[Retrieval Provider Router]

    K --> G
    K --> H

    G --> L[Clinical Context Builder]
    H --> L

    L --> M[LLM Provider Router]

    M --> N[Ollama]
    M --> O[Azure OpenAI]

    N --> P[Clinical Answer and Evidence]
    O --> P

    P --> Q[Quality Evaluation and Performance Metrics]
```

## Technology Stack

| Layer | Technologies |
|---|---|
| Programming | Python 3.12 |
| Document Processing | pypdf |
| Embeddings | Sentence Transformers, Azure OpenAI |
| Local Vector Search | FAISS |
| Cloud Search | Azure AI Search |
| Local LLM | Ollama, Llama 3.2 3B |
| Cloud LLM | Azure OpenAI |
| Agentic Orchestration | LangGraph |
| Backend | FastAPI, Pydantic, Uvicorn |
| Frontend | Streamlit |
| Data Analysis | Pandas, NumPy |
| Evaluation | Custom clinical evaluation framework |
| Version Control | Git, GitHub |
| Development Environment | VS Code, Windows PowerShell |

## Supported RAG Configurations

| Retrieval Provider | Search Mode | Generation Provider |
|---|---|---|
| FAISS | Vector | Ollama |
| FAISS | Vector | Azure OpenAI |
| Azure AI Search | Vector | Ollama |
| Azure AI Search | Vector | Azure OpenAI |
| Azure AI Search | Keyword | Ollama |
| Azure AI Search | Keyword | Azure OpenAI |
| Azure AI Search | Hybrid | Ollama |
| Azure AI Search | Hybrid | Azure OpenAI |

## Clinical Evaluation Framework

The project uses a combination of automated retrieval metrics,
heuristic answer checks, and structured human clinical evaluation.

### Human Clinical Evaluation Rubric

| Quality Dimension | Weight |
|---|---:|
| Clinical Factual Accuracy | 30% |
| Groundedness | 25% |
| Completeness | 20% |
| Hallucination Avoidance | 15% |
| Instruction Adherence | 10% |

Each quality dimension is rated on a scale of 0 to 5.

Critical clinical errors are recorded separately and override
the aggregate quality score when determining safety acceptance.

### Preliminary Model Evaluation

| Model Provider | Weighted Quality Score | Critical Error |
|---|---:|---|
| Ollama | 94% | No |
| Azure OpenAI | 95% | No |

These preliminary scores represent a single manually evaluated
response pair and are not aggregate model accuracy measurements.

The results do not establish statistical significance, clinical
safety, or superiority of one model over another.

### Retrieval Evaluation Metrics

- Precision@K
- Recall@K
- Mean Reciprocal Rank (MRR)
- Hit Rate@K
- Average retrieval latency

The initial retrieval benchmark uses seven clinical questions:
five answerable questions and two unanswerable questions.

The current synthetic corpus contains one clinical document
and one processed chunk. This benchmark is intended primarily
for functional validation.

## Project Structure

```text
Healthcare-AI-RAG/
├── app/
│   ├── agentic/
│   ├── api.py
│   ├── document_processor.py
│   ├── text_cleaner.py
│   ├── chunker.py
│   ├── ingestion.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── rag.py
│   ├── llm_provider.py
│   ├── azure_embeddings.py
│   ├── azure_search_index.py
│   ├── azure_ingestion.py
│   ├── azure_retriever.py
│   ├── retrieval_provider.py
│   ├── evaluate_rag.py
│   ├── benchmark_models.py
│   └── benchmark_retrieval.py
├── data/
│   ├── raw/
│   ├── processed/
│   ├── evaluation_questions.json
│   └── retrieval_golden_dataset.json
├── frontend/
│   ├── streamlit_app.py
│   └── evaluation_dashboard.py
├── docs/
├── reports/
├── tests/
├── notebooks/
├── .env.example
├── .gitignore
├── CHANGELOG.md
├── README.md
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.12
- Git
- Ollama for local generation
- Azure subscription for cloud-based configurations
- Azure OpenAI and Azure AI Search resources

### Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Environment Configuration

Copy the example configuration file:

```powershell
Copy-Item .env.example .env
```

Configure the required local and Azure environment variables.

Never commit API keys or the actual `.env` file.

### Start the Backend

```powershell
python -m uvicorn app.api:app --reload
```

Swagger API documentation:

http://127.0.0.1:8000/docs

### Start the Frontend

```powershell
python -m streamlit run frontend/streamlit_app.py
```

Application URL:

http://localhost:8501

### Run Model Evaluation

```powershell
python -m app.benchmark_models
```

### Run Retrieval Evaluation

```powershell
python -m app.benchmark_retrieval
```

### Launch the Evaluation Dashboard

```powershell
python -m streamlit run frontend/evaluation_dashboard.py --server.port 8502
```

Dashboard URL:

http://localhost:8502

### Test LangGraph Workflow

```powershell
python -m app.test_agentic_rag
```

## Example Clinical Use Cases

- Identify documented diagnoses.
- Retrieve documented medications.
- Summarize clinical history.
- Retrieve documented treatment plans.
- Identify follow-up recommendations.
- Detect unavailable clinical information.
- Compare evidence retrieval across search strategies.
- Evaluate clinical answer quality across language models.

## Example Clinical Interaction

Question:

What medications are documented?

Expected answer based on the synthetic clinical note:

Metformin and lisinopril.

Source:

sample_clinical_note.pdf, Page 1, Chunk 1.

Missing-information example:

Question:

What is the patient's blood pressure reading?

Expected response:

The information is not documented in the provided context.

## Development Roadmap

| Phase | Implementation | Status |
|---|---|---|
| 1 | Project Environment Setup | Completed |
| 2 | Clinical PDF Processing | Completed |
| 3 | Embeddings and FAISS | Completed |
| 4 | Local LLM RAG | Completed |
| 5 | Initial Clinical Evaluation | Completed |
| 6 | FastAPI Backend | Implemented |
| 7 | Streamlit Frontend | Implemented |
| 8 | Azure OpenAI Integration | Implemented |
| 9 | Azure AI Search and Retrieval Evaluation | Benchmark Review Pending |
| 10 | LangGraph Agentic RAG | In Progress |
| 11 | Docker Containerization | Planned |
| 12 | Advanced Clinical LLM Evaluation | Planned |
| 13 | Azure Container Apps | Planned |
| 14 | Azure Document Intelligence | Planned |
| 15 | Azure Monitor | Planned |
| 16 | Azure Key Vault | Planned |

## Documentation

- [System Architecture](docs/ARCHITECTURE.md)
- [Installation and Setup Guide](docs/SETUP_GUIDE.md)
- [Clinical Evaluation Framework](docs/EVALUATION.md)
- [Project Roadmap](docs/PROJECT_ROADMAP.md)
- [API Reference](docs/API_REFERENCE.md)
- [Security and Responsible AI](docs/SECURITY.md)
- [Development Changelog](CHANGELOG.md)

## Current Limitations

- Small synthetic clinical document corpus.
- Limited number of golden evaluation questions.
- Preliminary single-reviewer clinical evaluation.
- No statistical validation of model performance.
- No validated claim-level citation verification.
- No production authentication or authorization.
- No production-grade clinical safety certification.
- Agentic workflow development is ongoing.

## Future Enhancements

- Expand the synthetic clinical dataset across specialties.
- Develop larger human-validated golden evaluation datasets.
- Implement clinical error severity classification.
- Introduce claim-level groundedness evaluation.
- Implement agentic evidence grading and query rewriting.
- Add human-in-the-loop review.
- Implement automated regression testing.
- Containerize the application using Docker.
- Deploy using Azure Container Apps.
- Integrate Azure Document Intelligence.
- Implement cloud monitoring and secure secret management.

## Responsible AI and Clinical Disclaimer

This project is intended for educational, research, and portfolio
demonstration purposes.

Only synthetic clinical documentation is used.

The application is not intended for clinical diagnosis, treatment
recommendations, patient care, or independent medical decision-making.

Generated responses require appropriate human validation.

The project does not claim HIPAA compliance, regulatory approval,
or production clinical readiness.

## Author

Hemanth Kumar Madugundu

Healthcare Domain Specialist | Clinical AI Evaluation |
Generative AI | RAG | Healthcare Data Quality

Healthcare professional with 15+ years of domain experience spanning
clinical documentation, medical scribing, medical transcription,
healthcare data annotation, clinical AI quality evaluation,
human-in-the-loop model assessment, and workflow automation.

This independent portfolio project demonstrates the application of
healthcare domain expertise to AI engineering, clinical information
retrieval, model evaluation, and cloud-based generative AI systems.

LinkedIn:
https://www.linkedin.com/in/hemanth-kumar-madugundu/
