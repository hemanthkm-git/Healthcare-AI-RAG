
from typing import Literal

from fastapi import APIRouter, HTTPException

from pydantic import BaseModel, Field

from app.agentic.service import run_agentic_rag

router = APIRouter(
    prefix="/agentic",
    tags=["Agentic Clinical RAG"],
)

class ClinicalQuestion(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=600,
    )

    retrieval_provider: Literal[
        "faiss",
        "azure",
    ] = "faiss"

    llm_provider: Literal[
        "ollama",
        "azure",
    ] = "ollama"

    search_mode: Literal[
        "vector",
        "keyword",
        "hybrid",
    ] = "vector"

    top_k: int = Field(
        default=5,
        ge=1,
        le=10,
    )

    max_retries: int = Field(
        default=2,
        ge=0,
        le=2,
    )

@router.post("/ask")
def ask_question(request: ClinicalQuestion):

    try:

        result = run_agentic_rag(
            **request.model_dump()
        )

        completed = (
            result.get("workflow_status") == "completed"
            and result.get("grounded") is True
        )

        return {
            "question": result.get("question"),
            "answer": (
                result.get("answer", "")
                if completed
                else ""
            ),
            "citations": (
                result.get("citations", [])
                if completed
                else []
            ),
            "workflow_status": result.get(
                "workflow_status"
            ),
            "evidence_grade": result.get(
                "evidence_grade"
            ),
            "grounded": completed,
            "review_id": result.get("review_id"),
            "retry_count": result.get("retry_count"),
            "retrieval_call_count": result.get(
                "retrieval_call_count"
            ),
            "llm_call_count": result.get(
                "llm_call_count"
            ),
            "latency_seconds": result.get(
                "total_latency_seconds"
            ),
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Clinical workflow execution failed.",
        )