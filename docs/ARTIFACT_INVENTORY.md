# Repository Artifact Inventory

This inventory lists tracked and nonignored repository files.

Descriptions are based on known modules and filename conventions.
Automatically inferred descriptions require manual verification.

| Artifact | Purpose |
|---|---|
| .dockerignore | Container build exclusions |
| .env.example | Sanitized environment configuration template |
| .github/workflows/ci.yml | Continuous integration workflow |
| .gitignore | Git exclusion configuration |
| agentic_dashboard.py | Python source module - document exact responsibility |
| app/__init__.py | Python source module - document exact responsibility |
| app/agentic/__init__.py | Python source module - document exact responsibility |
| app/agentic/answer_generator.py | Python source module - document exact responsibility |
| app/agentic/api_router.py | Python source module - document exact responsibility |
| app/agentic/clinical_prompts.py | Python source module - document exact responsibility |
| app/agentic/evidence_accumulator.py | Python source module - document exact responsibility |
| app/agentic/evidence_grader.py | Clinical evidence sufficiency assessment |
| app/agentic/generation_adapter.py | Python source module - document exact responsibility |
| app/agentic/graph.py | LangGraph nodes, edges and compilation |
| app/agentic/groundedness.py | Python source module - document exact responsibility |
| app/agentic/metadata_filter.py | Python source module - document exact responsibility |
| app/agentic/nodes.py | Individual LangGraph workflow operations |
| app/agentic/observability.py | Python source module - document exact responsibility |
| app/agentic/query_rewriter.py | Clinical retrieval query expansion |
| app/agentic/rank_fusion.py | Python source module - document exact responsibility |
| app/agentic/reranker.py | Python source module - document exact responsibility |
| app/agentic/retry_controller.py | Bounded retrieval retry control |
| app/agentic/review_store.py | Python source module - document exact responsibility |
| app/agentic/routing.py | Conditional workflow routing |
| app/agentic/service.py | Python source module - document exact responsibility |
| app/agentic/state.py | Shared clinical workflow state schema |
| app/api.py | Python source module - document exact responsibility |
| app/azure_embeddings.py | Embedding-related module - verify implementation |
| app/azure_ingestion.py | Python source module - document exact responsibility |
| app/azure_retriever.py | Retrieval-related module - verify provider |
| app/azure_search_index.py | Python source module - document exact responsibility |
| app/benchmark_models.py | Benchmark execution script - verify metrics |
| app/benchmark_retrieval.py | Benchmark execution script - verify metrics |
| app/chunker.py | Document chunking module - verify implementation |
| app/document_processor.py | Python source module - document exact responsibility |
| app/embeddings.py | Embedding-related module - verify implementation |
| app/evaluate_rag.py | Python source module - document exact responsibility |
| app/ingestion.py | Python source module - document exact responsibility |
| app/inspect_clinical_chunks.py | Document chunking module - verify implementation |
| app/llm_provider.py | Python source module - document exact responsibility |
| app/main.py | Python source module - document exact responsibility |
| app/rag.py | Python source module - document exact responsibility |
| app/retrieval_provider.py | Retrieval-related module - verify provider |
| app/retriever.py | Retrieval-related module - verify provider |
| app/test_agentic_rag.py | Automated test module - verify test scope |
| app/test_agentic_routing.py | Conditional routing tests |
| app/test_agentic_state.py | Workflow state tests |
| app/test_answer_generator.py | Automated test module - verify test scope |
| app/test_azure.py | Automated test module - verify test scope |
| app/test_azure_rag.py | Automated test module - verify test scope |
| app/test_azure_search.py | Automated test module - verify test scope |
| app/test_embedding_similarity.py | Automated test module - verify test scope |
| app/test_evidence_grader.py | Evidence grading tests |
| app/test_groundedness.py | Automated test module - verify test scope |
| app/test_langgraph.py | Initial graph smoke testing |
| app/test_query_rewriter.py | Query rewriting tests |
| app/test_retrieval_provider.py | Automated test module - verify test scope |
| app/test_retry_controller.py | Retrieval retry tests |
| app/text_cleaner.py | Python source module - document exact responsibility |
| app/validate_phase10.py | Python source module - document exact responsibility |
| app/vector_store.py | Python source module - document exact responsibility |
| app/visualize_agentic_graph.py | Python source module - document exact responsibility |
| CHANGELOG.md | Project development history |
| CONTRIBUTING.md | Contribution guidelines |
| data/benchmark_results.json | Structured data or configuration - verify contents |
| data/evaluation_questions.json | Structured data or configuration - verify contents |
| data/golden/clinical_qa_seed.jsonl | Golden evaluation dataset - verify schema |
| data/golden/preference_pairs.jsonl | Golden evaluation dataset - verify schema |
| data/processed/sample_clinical_note.json | Structured data or configuration - verify contents |
| data/raw/sample_clinical_note.pdf | PDF source artifact - verify synthetic content |
| data/raw/sample_clinical_note.txt | Project artifact - manual description required |
| data/retrieval_benchmark_results.json | Structured data or configuration - verify contents |
| data/retrieval_benchmark_summary.json | Structured data or configuration - verify contents |
| data/retrieval_golden_dataset.json | Golden evaluation dataset - verify schema |
| Dockerfile | Container image build instructions |
| docs/AGENTIC_RAG.md | Project documentation |
| docs/API_REFERENCE.md | Project documentation |
| docs/ARCHITECTURE.md | Project documentation |
| docs/ARTIFACT_INVENTORY.md | Generated repository inventory |
| docs/CI_CD.md | Project documentation |
| docs/DATA_DICTIONARY.md | Project documentation |
| docs/DEPLOYMENT.md | Project documentation |
| docs/EVALUATION.md | Project documentation |
| docs/INTERVIEW_GUIDE.md | Project documentation |
| docs/LLMOPS.md | Project documentation |
| docs/PROJECT_ROADMAP.md | Project documentation |
| docs/SECURITY.md | Project documentation |
| docs/SETUP_GUIDE.md | Project documentation |
| docs/TESTING.md | Project documentation |
| docs/TROUBLESHOOTING.md | Project documentation |
| docs/USER_GUIDE.md | Project documentation |
| evaluation/benchmark_evidence.py | Benchmark execution script - verify metrics |
| evaluation/clinical_rubric.json | Structured data or configuration - verify contents |
| evaluation/clinical_scoring.py | Python source module - document exact responsibility |
| evaluation/create_golden_dataset.py | Python source module - document exact responsibility |
| evaluation/metrics.py | Python source module - document exact responsibility |
| evaluation/security_cases.jsonl | JSON Lines dataset or report - verify schema |
| frontend/evaluation_dashboard.py | Python source module - document exact responsibility |
| frontend/streamlit_app.py | Python source module - document exact responsibility |
| monitoring_dashboard.py | Python source module - document exact responsibility |
| README.md | Main project overview and architecture |
| reports/clinical_agentic_graph.mmd | Project artifact - manual description required |
| reports/evidence_benchmark.csv | Tabular dataset or report - verify contents |
| reports/experiments/EXP001.json | Structured data or configuration - verify contents |
| reports/phase8_model_evaluation.md | Project documentation |
| reports/phase9_azure_search.md | Project documentation |
| requirements.phase9.txt | Project artifact - manual description required |
| requirements.tx | Project artifact - manual description required |
| requirements.txt | Python project dependencies |
| requirements-lock.txt | Project artifact - manual description required |
| review_dashboard.py | Python source module - document exact responsibility |

## Review Notes

- Verify inferred descriptions.
- Confirm that all published datasets are synthetic.
- Exclude credentials and private configuration.
- Update this inventory after major implementation changes.
