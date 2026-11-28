
from typing import TypedDict

class ClinicalRAGState(TypedDict, total=False):

    # Original user input
    question: str

    # Current retrieval query
    retrieval_query: str

    # Clinical question classification
    question_type: str

    # Provider configuration
    retrieval_provider: str
    search_mode: str
    llm_provider: str
    top_k: int

    # Retrieved evidence
    retrieved_chunks: list[dict]
    context: str

    # Evidence evaluation
    evidence_sufficient: bool
    evidence_reason: str

    # Retry management
    retry_count: int
    max_retries: int

    # Answer generation
    answer: str
    model: str

    # Quality evaluation
    grounded: bool
    groundedness_reason: str
    requires_human_review: bool

    # Performance tracking
    retrieval_latency_seconds: float
    generation_latency_seconds: float

    # Workflow tracking
    workflow_status: str
    execution_trace: list[str]