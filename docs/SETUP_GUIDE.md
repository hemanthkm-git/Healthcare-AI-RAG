
# Installation and Setup Guide

## 1. Development Environment

The application is developed using:

- Windows
- Python 3.12
- Visual Studio Code
- PowerShell
- Git
- Ollama
- Microsoft Azure

## 2. Create a Python Virtual Environment

From the project root:

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Verify dependencies:

```powershell
python -m pip check
```

## 3. Environment Configuration

Create the environment file:

```powershell
Copy-Item .env.example .env
```

Configure the required environment variables.

Do not commit the actual .env file.

## 4. Local LLM Setup

Install Ollama from:

https://ollama.com/

Download the local model:

```powershell
ollama pull llama3.2:3b
```

Verify the installed models:

```powershell
ollama list
```

Start Ollama if it is not already running:

```powershell
ollama serve
```

## 5. Azure Resource Configuration

Cloud execution requires:

- An Azure subscription
- An Azure OpenAI resource
- A deployed chat model
- A deployed embedding model
- An Azure AI Search resource

Configure the Azure endpoints, deployment names, API keys,
search index name, and embedding dimensions in .env.

The configured embedding dimensions must match the actual
embedding model output and Azure Search vector index.

Use the lowest suitable service tiers and monitor Azure costs.

## 6. Clinical Document Ingestion

Place synthetic clinical PDF documents in:

data/raw/

Run the document ingestion pipeline:

```powershell
python -m app.ingestion
```

Verify processed clinical chunks:

```powershell
python -m app.inspect_clinical_chunks
```

## 7. Azure Embedding Verification

```powershell
python -m app.azure_embeddings
```

Test semantic similarity:

```powershell
python -m app.test_embedding_similarity
```

## 8. Azure Search Index Creation

```powershell
python -m app.azure_search_index
```

Upload clinical chunks:

```powershell
python -m app.azure_ingestion
```

Test Azure retrieval:

```powershell
python -m app.test_azure_search
```

Test cloud RAG:

```powershell
python -m app.test_azure_rag
```

## 9. Retrieval Provider Testing

```powershell
python -m app.test_retrieval_provider
```

## 10. Start FastAPI

Open a terminal and activate the virtual environment.

```powershell
python -m uvicorn app.api:app --reload
```

API health endpoint:

http://127.0.0.1:8000/health

Swagger documentation:

http://127.0.0.1:8000/docs

## 11. Start Streamlit

Open a separate terminal.

```powershell
.\.venv\Scripts\Activate.ps1
python -m streamlit run frontend/streamlit_app.py
```

Application:

http://localhost:8501

## 12. Model Benchmarking

```powershell
python -m app.benchmark_models
```

## 13. Retrieval Benchmarking

Inspect the processed clinical chunks:

```powershell
python -m app.inspect_clinical_chunks
```

Populate the golden relevance labels in:

data/retrieval_golden_dataset.json

Run the benchmark:

```powershell
python -m app.benchmark_retrieval
```

## 14. Evaluation Dashboard

```powershell
python -m streamlit run frontend/evaluation_dashboard.py --server.port 8502
```

Dashboard:

http://localhost:8502

## 15. LangGraph Testing

```powershell
python -m app.test_langgraph
python -m app.test_agentic_rag
python -m app.visualize_agentic_graph
```

These commands require the Phase 10 agentic modules.

## 16. Troubleshooting

| Error | Suggested Action |
|---|---|
| ModuleNotFoundError | Activate the virtual environment and install dependencies |
| Azure 401 Error | Verify API credentials |
| Azure 403 Error | Verify authentication and network configuration |
| Azure 404 Error | Verify resource, deployment, and index names |
| Azure 429 Error | Check quota and retry after a delay |
| Embedding Dimension Error | Verify embedding output and index dimensions |
| FastAPI Connection Error | Confirm the backend is running |
| Ollama Connection Error | Confirm Ollama is running |
| Missing Golden Labels | Complete relevance annotations before benchmarking |

## 17. Cost and Security

Use synthetic clinical data only.

Keep Azure API keys outside source control.

Monitor Azure resource usage and delete unused billable resources
when they are no longer required.
