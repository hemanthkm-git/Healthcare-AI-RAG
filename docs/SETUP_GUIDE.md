
# Healthcare-AI-RAG — Setup Guide

## 1. Supported Development Environment

The project was developed primarily on Windows using Python, PowerShell and VS Code.

A system with 16 GB RAM can be used for small local experiments, depending on the selected model and available memory.

GPU acceleration is optional for the initial prototype.

## 2. Prerequisites

Install:

- Python compatible with the project dependencies
- Git
- VS Code
- Ollama
- Optional Docker Desktop

Azure resources are required only for cloud-based experiments.

## 3. Verify Installed Tools

```powershell
python --version
git --version
ollama --version
```

## 4. Open the Repository

```powershell
Set-Location "E:\GitHub Repositories\Healthcare-AI-RAG"
```

## 5. Virtual Environment

Create a virtual environment only if one does not already exist.

```powershell
python -m venv .venv
```

Activate:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use a process-scoped policy where permitted:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

## 6. Install Dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```

## 7. Environment Configuration

Create a private `.env` file using the existing configuration template.

```powershell
Copy-Item .env.example .env
```

Do not overwrite an existing working `.env` file unnecessarily.

The application may require configuration for:

- Local embedding model
- Ollama generation model
- Ollama service URL
- Azure OpenAI endpoint
- Azure authentication
- Azure generation deployment
- Azure embedding deployment
- Azure API version
- Azure AI Search endpoint
- Azure Search index
- Azure Search authentication

Use the exact environment variable names expected by the existing provider modules.

Do not rename working variables merely to match documentation examples.

## 8. Local Model Configuration

List installed models:

```powershell
ollama list
```

Install the model required by the existing configuration if it is not already available:

```powershell
ollama pull <MODEL_NAME>
```

Start Ollama if required:

```powershell
ollama serve
```

If the service is already running, do not start a duplicate instance.

## 9. Document Preparation

Place synthetic clinical documents in the existing input data directory.

Do not use real patient records.

Run the existing document ingestion and chunking scripts.

Verify:

- Documents loaded
- Text extracted
- Chunks created
- Metadata preserved
- No unexpected empty chunks

## 10. Build the Local Index

Execute the existing FAISS indexing module.

Verify:

- Embeddings generated
- Vector dimensions consistent
- Index created
- Metadata mapping saved
- Retrieval smoke test passed

## 11. Azure Integration

Cloud integration is optional.

Before running Azure experiments:

1. Verify subscription and resource availability.
2. Confirm endpoint and deployment names.
3. Verify authentication.
4. Confirm embedding compatibility.
5. Check available quota and budget.
6. Run a minimal smoke test.
7. Execute only the required benchmark batch.

Do not assume Azure credits are still available.

## 12. Run the Backend

Locate the existing FastAPI entry point.

For an application defined in `app/main.py`:

```powershell
python -m uvicorn app.main:app --reload
```

Open:

http://127.0.0.1:8000/docs

## 13. Run the Frontend

Locate the Streamlit entry point.

```powershell
python -m streamlit run <STREAMLIT_ENTRY_FILE>
```

Open:

http://localhost:8501

## 14. Offline Operation

To verify offline operation:

1. Install the required local models.
2. Download local embedding dependencies while online.
3. Build and persist the FAISS index.
4. Select local retrieval and generation providers.
5. Disconnect from the network.
6. Restart the application.
7. Run a synthetic clinical question.

Offline operation requires local availability of both embeddings and generation.

FAISS alone does not guarantee offline execution if the embedding provider uses Azure.

## 15. Setup Validation

```powershell
python -m pip check
python -m app.test_langgraph
```

Run the deterministic test suite described in TESTING.md.

Inspect the actual output before marking setup as complete.