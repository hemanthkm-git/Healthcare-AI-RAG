
# Phase 9 - Azure AI Search

## Objective

Extend the existing clinical RAG application with
cloud-based vector and hybrid retrieval capabilities.

## Technologies

- Azure OpenAI Embeddings
- Azure AI Search
- Azure Search Python SDK
- HNSW vector indexing
- Cosine similarity
- BM25 keyword ranking
- Reciprocal Rank Fusion
- Python

## Architecture

Clinical PDF
-> Text extraction
-> Clinical chunking
-> Azure embeddings
-> Azure AI Search
-> Evidence retrieval
-> Azure OpenAI generation

## Implemented Search Methods

- Vector search
- Keyword search
- Hybrid search

## Engineering Features

- Batch embedding generation
- Deterministic document identifiers
- Source metadata preservation
- Vector dimension validation
- Separate admin and query credentials
- Reusable retrieval interface
- Retrieval latency measurement

## Validation

- Azure embedding generation: Passed
- Clinical semantic similarity: Passed
- Index creation: Pending
- Clinical document ingestion: Pending
- Vector retrieval: Pending
- Keyword retrieval: Pending
- Hybrid retrieval: Pending
- End-to-end cloud RAG: Pending

## Limitations

- Small synthetic clinical dataset
- No large-scale retrieval benchmark yet
- Search scores are not clinical accuracy scores
- Retrieved evidence requires relevance validation
- Not validated for clinical production use

## Future Work

- FAISS and Azure retrieval provider router
- FastAPI integration
- Streamlit search mode selection
- Recall@K and Precision@K
- Mean Reciprocal Rank
- Retrieval quality benchmarking
