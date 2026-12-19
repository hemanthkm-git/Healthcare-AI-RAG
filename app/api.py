import os
import time
import logging

from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from app.retrieval_provider import RetrievalProvider

from app.rag import (
    build_context,
    generate_answer_with_metrics,
)

from app.agentic.api_router import router as agentic_router


logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    app.state.retrieval_router = RetrievalProvider()

    print("Retrieval provider router initialized.")

    yield

    print("Healthcare RAG API shutting down.")


app = FastAPI(
    title="Healthcare Clinical RAG API",
    description=(
        "Multi-provider clinical document retrieval "
        "and AI question answering."
    ),
    version="2.0.0",
    lifespan=lifespan,
)

app.include_router(agentic_router)


class AskRequest(BaseModel):

    question: str = Field(
        min_length=3,
        max_length=1000,
    )

    top_k: int = Field(
        default=3,
        ge=1,
        le=10,
    )

    retrieval_provider: Literal[
        "faiss", "azure"
    ] | None = None

    search_mode: Literal[
        "vector", "keyword", "hybrid"
    ] = "hybrid"

    llm_provider: Literal[
        "ollama", "azure"
    ] | None = None


class SourceReference(BaseModel):

    document: str
    page_number: int
    chunk_id: str
    text: str

    score: float | None = None
    distance: float | None = None


class AskResponse(BaseModel):

    question: str
    answer: str

    retrieval_provider: str
    search_mode: str

    llm_provider: str
    model: str

    retrieved_chunks: int

    retrieval_latency_seconds: float
    generation_latency_seconds: float
    total_latency_seconds: float

    input_tokens: int | None = None
    output_tokens: int | None = None

    sources: list[SourceReference]


@app.get("/health")
def health(request: Request):

    return {
        "status": "healthy",
        "version": "2.0.0",
        "router_initialized": hasattr(
            request.app.state,
            "retrieval_router",
        ),
        "retrieval_providers": [
            "faiss",
            "azure",
        ],
        "llm_providers": [
            "ollama",
            "azure",
        ],
    }


@app.post("/ask", response_model=AskResponse)
def ask(payload: AskRequest, request: Request):

    total_start = time.perf_counter()

    question = payload.question.strip()

    if len(question) < 3:
        raise HTTPException(
            status_code=422,
            detail="Question cannot be empty.",
        )

    retrieval_provider = (
        payload.retrieval_provider
        or os.getenv("RETRIEVAL_PROVIDER", "faiss")
    ).strip().lower()

    llm_provider = (
        payload.llm_provider
        or os.getenv("LLM_PROVIDER", "ollama")
    ).strip().lower()

    search_mode = (
        "vector"
        if retrieval_provider == "faiss"
        else payload.search_mode
    )

    try:

        router = request.app.state.retrieval_router

        retrieval_start = time.perf_counter()

        results = router.retrieve(
            query=question,
            top_k=payload.top_k,
            provider=retrieval_provider,
            search_mode=search_mode,
        )

        retrieval_latency = (
            time.perf_counter() - retrieval_start
        )

        if not results:

            return AskResponse(
                question=question,
                answer=(
                    "The information is not documented "
                    "in the provided context."
                ),
                retrieval_provider=retrieval_provider,
                search_mode=search_mode,
                llm_provider=llm_provider,
                model="Not called",
                retrieved_chunks=0,
                retrieval_latency_seconds=round(
                    retrieval_latency, 3
                ),
                generation_latency_seconds=0,
                total_latency_seconds=round(
                    time.perf_counter() - total_start, 3
                ),
                sources=[],
            )

        context = build_context(results)

        generation_result = generate_answer_with_metrics(
            question=question,
            context=context,
            provider=llm_provider,
        )

        sources = [

            SourceReference(
                document=str(result["document"]),
                page_number=int(result["page_number"]),
                chunk_id=str(result["chunk_id"]),
                text=result["text"],
                score=(
                    float(result["score"])
                    if result.get("score") is not None
                    else None
                ),
                distance=(
                    float(result["distance"])
                    if result.get("distance") is not None
                    else None
                ),
            )

            for result in results
        ]

        total_latency = (
            time.perf_counter() - total_start
        )

        return AskResponse(
            question=question,
            answer=generation_result["answer"],
            retrieval_provider=retrieval_provider,
            search_mode=search_mode,
            llm_provider=generation_result["provider"],
            model=generation_result["model"],
            retrieved_chunks=len(results),
            retrieval_latency_seconds=round(
                retrieval_latency, 3
            ),
            generation_latency_seconds=(
                generation_result["latency_seconds"]
            ),
            total_latency_seconds=round(
                total_latency, 3
            ),
            input_tokens=generation_result.get(
                "input_tokens"
            ),
            output_tokens=generation_result.get(
                "output_tokens"
            ),
            sources=sources,
        )

    except Exception as error:

        logger.error(
            "RAG request failed: %s",
            type(error).__name__,
        )

        raise HTTPException(
            status_code=503,
            detail=(
                "RAG processing failed. "
                "Check provider configuration and service status."
            ),
        ) from error
