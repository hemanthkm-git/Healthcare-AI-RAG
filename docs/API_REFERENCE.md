
# Healthcare-AI-RAG API Reference

## 1. Overview

The FastAPI backend exposes clinical question-answering functionality through HTTP endpoints.

The running application's OpenAPI schema is the authoritative reference for implemented routes.

## 2. Base URL

Local development:

http://127.0.0.1:8000

## 3. Interactive Documentation

Swagger UI:

http://127.0.0.1:8000/docs

OpenAPI schema:

http://127.0.0.1:8000/openapi.json

## 4. Target Endpoint Contract

The following endpoint names describe the intended extended API.

Confirm actual availability using Swagger.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Service health |
| POST | /query | Traditional RAG question answering |
| POST | /agentic/query | Agentic clinical workflow |
| GET | /reviews | Retrieve authorized review records |
| POST | /reviews/{review_id}/decision | Submit review decision |
| GET | /metrics | Operational metrics |

## 5. Example Clinical Query

```json
{
  "question": "What is the HbA1c value?",
  "retrieval_provider": "faiss",
  "llm_provider": "ollama",
  "search_mode": "vector",
  "top_k": 3
}
```

Use the actual provider identifiers and request schema defined in the application.

## 6. Example Validated Response

```json
{
  "status": "completed",
  "answer": "HbA1c is 7.8%.",
  "evidence_grade": "sufficient",
  "grounded": true,
  "citations": [
    {
      "source_id": "S1",
      "document": "synthetic_clinical_note.pdf"
    }
  ],
  "retry_count": 0,
  "retrieval_call_count": 1,
  "requires_human_review": false
}
```

This is an illustrative target response.

## 7. Example Abstention Response

```json
{
  "status": "abstained",
  "answer": "The available clinical evidence does not support a reliable answer.",
  "evidence_grade": "insufficient",
  "grounded": false,
  "citations": [],
  "requires_human_review": false
}
```

## 8. Example Human Review Response

```json
{
  "status": "human_review_required",
  "answer": null,
  "requires_human_review": true,
  "review_status": "pending",
  "review_reason": "Potentially conflicting clinical evidence."
}
```

## 9. HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | Request processed |
| 400 | Invalid request |
| 401 | Authentication required |
| 403 | Access denied |
| 404 | Resource not found |
| 422 | Request validation failure |
| 429 | Rate limit exceeded |
| 500 | Internal application failure |
| 503 | Provider or service unavailable |

Abstention may be a successful workflow outcome rather than an HTTP error.

## 10. PowerShell API Inspection

```powershell
$schema = Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/openapi.json"

$schema.paths.PSObject.Properties.Name
```

This lists the routes exposed by the running application.

## 11. Request Validation

The backend should validate:

- Nonempty question
- Supported provider
- Supported retrieval mode
- Positive bounded Top-K
- Valid patient scope, where applicable
- Authorized review operations

## 12. Security

The local prototype is intended for controlled development.

Production deployment requires authentication, authorization, transport security, rate limiting and audit controls.

Operational error messages should not expose credentials or sensitive clinical information.