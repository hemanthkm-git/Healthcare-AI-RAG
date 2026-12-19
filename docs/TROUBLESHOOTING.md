
# Healthcare-AI-RAG Troubleshooting

## 1. Python Command Not Found

Check:

```powershell
python --version
Get-Command python
```

Verify Python installation and PATH configuration.

## 2. Virtual Environment Activation Blocked

Use a process-scoped execution policy where permitted:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

## 3. ModuleNotFoundError

Example:

No module named 'app.agentic.retry_controller'

Verify the current directory:

```powershell
Get-Location
```

Verify the module:

```powershell
Test-Path .\app\agentic\retry_controller.py
```

List files:

```powershell
Get-ChildItem .\app\agentic -Name
```

Validate syntax:

```powershell
python -m py_compile app/agentic/retry_controller.py
```

Verify import:

```powershell
python -c "import app.agentic.retry_controller; print('Import successful')"
```

Run modules from the repository root using Python's module execution syntax.

## 4. Ollama Connection Failure

Verify Ollama:

```powershell
ollama list
```

Check whether the service is available:

```powershell
Invoke-RestMethod http://localhost:11434/api/tags
```

Verify the configured model name.

## 5. Embedding Generation Failure

Check:

- Provider configuration
- Authentication
- Model or deployment name
- Input text
- Vector dimensions
- Service availability
- Available local memory

Do not mix incompatible document and query embeddings.

## 6. FAISS Dimension Mismatch

The query embedding dimension must match the index dimension.

Rebuild the index if the embedding model changes.

## 7. Empty Clinical Chunks

Inspect extracted PDF text.

Potential causes:

- Scanned PDF without text layer
- Invalid file path
- Extraction failure
- Excessive preprocessing
- Incorrect chunking configuration

## 8. Missing Golden Labels

Example:

RET001 no golden labels

Verify that:

- The evaluation case exists.
- Expected chunk identifiers are present.
- Identifiers match the current index.
- Dataset loading is correct.
- Required reference labels are not empty.

Do not calculate retrieval metrics from invalid labels.

## 9. Low Retrieval Performance

Investigate:

1. Document extraction
2. Chunk quality
3. Embedding compatibility
4. Index integrity
5. Query formulation
6. Top-K
7. Search mode
8. Ranking
9. Metadata filtering

## 10. Swagger UI Not Opening

Verify server execution.

Example:

```powershell
python -m uvicorn app.main:app --reload
```

Check port usage:

```powershell
Get-NetTCPConnection -LocalPort 8000 `
    -ErrorAction SilentlyContinue
```

Use the actual application entry point.

## 11. Azure Authentication Failure

Verify:

- Resource endpoint
- Authentication configuration
- Deployment name
- API compatibility
- Subscription availability
- Resource permissions

Never print real credentials while troubleshooting.

## 12. Azure Rate Limit

Reduce request frequency and batch size.

Use bounded retries with appropriate backoff.

Check service quota and resource availability.

## 13. LangGraph Nodes Not Executing

Verify that:

- All nodes are registered before compilation.
- A single graph builder is used consistently.
- No premature return statement exists.
- Conditional routes map to valid node names.
- The compiled graph is initialized correctly.

## 14. Infinite Retrieval Loop

Verify:

- Retry counters
- Maximum retry limit
- Query history
- Duplicate query prevention
- Conditional route mapping
- Graph recursion limit

## 15. Stale Evidence

Reset invalidated evidence and generation fields when performing a new retrieval attempt.

Do not accidentally reset the retry history.

Future evidence accumulation should preserve provenance and potential conflicts.

## 16. Docker Desktop Engine Error

If Docker reports an unavailable Linux engine:

- Confirm Docker Desktop is running.
- Verify the selected container mode.
- Check WSL configuration where applicable.
- Restart Docker Desktop if necessary.
- Run docker info.

## 17. GitHub Push Protection

Example:

GH013 repository rule violation.

If an Azure OpenAI key is detected:

1. Rotate or revoke the exposed key.
2. Remove the secret from the working tree.
3. Remove it from affected Git history.
4. Verify secret exclusion.
5. Retry the push.

Adding .env to .gitignore alone is insufficient.

## 18. Offline Application Failure

Verify that all required components are local:

- Generation model
- Embedding model
- Vector index
- Metadata
- Model dependencies

Some embedding libraries require an initial online model download.

## 19. Unexpected Clinical Answer

Inspect:

- Original question
- Retrieved evidence
- Prompt context
- Model response
- Citation mapping
- Groundedness result

Classify the failure as retrieval, generation, validation or routing related.

Add a regression case after identifying the cause.