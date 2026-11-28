
# Healthcare Clinical RAG API Reference

## Overview

The application exposes a REST API using FastAPI.

Base URL:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

API version: 2.0.0

## GET /health

Returns application initialization status and supported
retrieval and generation providers.

Example response:

```json
{
    "status": "healthy",
    "version": "2.0.0",
    "router_initialized": true,
    "retrieval_providers": [
        "faiss",
        "azure"
    ],
    "llm_providers": [
        "ollama",
        "azure"
    ]
}
```

The health endpoint confirms application initialization.
It does not independently verify connectivity to every
external provider.

## POST /ask

Retrieves clinical evidence and generates an answer.

### Request Body

```json
{
    "question": "What medications are documented?",
    "top_k": 3,
    "retrieval_provider": "azure",
    "search_mode": "hybrid",
    "llm_provider": "azure"
}
```

### Request Parameters

| Parameter | Type | Description |
|---|---|---|
| question | string | Clinical question, 3 to 1000 characters |
| top_k | integer | Requested chunks, 1 to 10 |
| retrieval_provider | string | faiss or azure |
| search_mode | string | vector, keyword, or hybrid |
| llm_provider | string | ollama or azure |

When FAISS is selected, vector retrieval is used.

If provider values are omitted, environment configuration
determines the selected providers.

### Response Fields

| Field | Description |
|---|---|
| question | Original clinical question |
| answer | Generated clinical answer |
| retrieval_provider | Selected retrieval provider |
| search_mode | Selected search strategy |
| llm_provider | Selected generation provider |
| model | Model or deployment identifier |
| retrieved_chunks | Number of retrieved chunks |
| retrieval_latency_seconds | Retrieval processing time |
| generation_latency_seconds | Generation processing time |
| total_latency_seconds | Total request processing time |
| input_tokens | Generation input token count |
| output_tokens | Generation output token count |
| sources | Retrieved clinical source records |

### Source Metadata

Each source may contain:

- document
- page_number
- chunk_id
- text
- score
- distance

Azure Search scores and FAISS distances use different
scoring mechanisms and should not be compared directly.

### Example PowerShell Request

```powershell
$body = @{
    question = "What medications are documented?"
    top_k = 3
    retrieval_provider = "azure"
    search_mode = "hybrid"
    llm_provider = "azure"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/ask" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

## Error Responses

| HTTP Status | Description |
|---|---|
| 200 | Successful request |
| 422 | Request validation error |
| 503 | Retrieval or generation processing failure |

## Missing Evidence Handling

If no clinical chunks are retrieved, the application returns
an abstention response without invoking the generation model.

When retrieved chunks do not contain the requested information,
the generation prompt instructs the model to abstain.

Prompt-based abstention does not guarantee reliable
hallucination prevention.

## Planned API Enhancements

- Agentic RAG endpoint
- Workflow execution traces
- Evidence sufficiency scores
- Groundedness evaluation
- Human review status
- Authentication and authorization
- Request identifiers
- Production observability
