
# Deployment Guide

## 1. Deployment Modes

The project supports or explores three deployment modes:

1. Local development
2. Containerized deployment
3. Optional Azure cloud deployment

Local deployment is the recommended mode for routine portfolio demonstrations.

## 2. Local Architecture

```mermaid
flowchart LR

    U[Browser]
    S[Streamlit]
    A[FastAPI]
    G[LangGraph]
    F[FAISS]
    O[Ollama]

    U --> S --> A --> G
    G --> F
    G --> O
```

## 3. Local Deployment

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start the configured Ollama service if required.

Start the FastAPI application using its actual entry point.

Example:

```powershell
python -m uvicorn app.main:app --reload
```

Start the existing Streamlit application.

```powershell
python -m streamlit run <STREAMLIT_ENTRY_FILE>
```

## 4. Docker Deployment

Docker deployment is available after the Dockerfile and container configuration are implemented and validated.

Verify Docker:

```powershell
docker version
docker info
```

Build the image:

```powershell
docker build -t healthcare-ai-rag:local .
```

Example container execution:

```powershell
docker run --rm `
    --name healthcare-ai-rag `
    --env-file .env `
    -p 127.0.0.1:8000:8000 `
    healthcare-ai-rag:local
```

The container application must bind to an appropriate internal interface.

## 5. Ollama Connectivity from Docker

A container's localhost refers to the container itself.

When Ollama runs on the Windows host using Docker Desktop, the application may need to use:

http://host.docker.internal:11434

Configure the actual Ollama URL variable expected by the application.

## 6. Persistent Artifacts

Container deployment may require persistent volumes for:

- FAISS indexes
- Chunk metadata
- Review databases
- Evaluation reports
- Model caches

Avoid rebuilding embeddings on every application restart.

## 7. Optional Azure Architecture

```mermaid
flowchart TD

    U[Authorized User]
    APP[Azure Container Apps]
    API[FastAPI Application]
    SEARCH[Azure AI Search]
    OPENAI[Azure OpenAI]
    KEY[Azure Key Vault]
    MON[Application Insights]

    U --> APP --> API

    API --> SEARCH
    API --> OPENAI
    API --> KEY
    API -.-> MON
```

This is a proposed deployment architecture.

It does not imply that these resources have been provisioned.

## 8. Cloud Deployment Considerations

- Verify subscription availability.
- Estimate service costs.
- Configure managed identity where supported.
- Restrict network access.
- Protect secrets.
- Configure authentication.
- Establish monitoring.
- Test resource limits.
- Validate deployment using synthetic data.

## 9. Cost Management

Prefer local execution for routine development.

Azure budgets provide monitoring and alerts but are not necessarily hard spending limits.

Review all active resources and applicable charges.

Delete only resources that are no longer required and whose data has been appropriately preserved.

## 10. Deployment Validation

Verify:

- Application startup
- Health endpoint, where implemented
- Retrieval connectivity
- Generation connectivity
- Evidence validation
- Safe abstention
- Logging
- Authentication, where applicable

## 11. Rollback

Maintain a known working Git commit and container image.

If a deployment fails, restore the previous validated configuration.

Rebuild indexes when embedding compatibility changes.

## 12. Deployment Status

Do not claim a public cloud deployment until it has been successfully provisioned, secured and tested.