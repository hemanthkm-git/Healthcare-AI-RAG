
from typing import TypedDict
from typing import Literal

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


    # -----------------------------------------
    # Phase 10 - Stage 2
    # Clinical evidence grading
    # -----------------------------------------

    evidence_grade: Literal[
        "not_evaluated",
        "sufficient",
        "partial",
        "insufficient",
        "contradictory",
    ]

    evidence_score: float
    relevant_chunk_count: int
    evidence_conflicts: list[str]
    missing_information: list[str]

    # -----------------------------------------
    # Query rewriting and retrieval retries
    # -----------------------------------------

    rewritten_query: str
    query_history: list[str]
    rewrite_reason: str

    # -----------------------------------------
    # Clinical answer validation
    # -----------------------------------------

    groundedness_score: float
    unsupported_claims: list[str]
    citations: list[dict]

    # -----------------------------------------
    # Human-in-the-loop review
    # -----------------------------------------

    review_reason: str

    review_status: Literal[
        "not_required",
        "pending",
        "approved",
        "rejected",
    ]

    # -----------------------------------------
    # Error handling and observability
    # -----------------------------------------

    error_message: str
    total_latency_seconds: float
    llm_call_count: int
    retrieval_call_count: int

    # -----------------------------------------
    # Phase 10 - Stage 2 - Conditional routing
    # -----------------------------------------

    next_action: Literal[
        "not_selected",
        "generate_answer",
        "rewrite_query",
        "human_review",
        "abstain",
    ]

    evidence_sources: list[dict]
    generation_status: str
    generation_latency_seconds: float
    generation_error: str
    input_tokens: int
    output_tokens: int
    provisional_answer: str

    review_id: str

    routing_reason: str


def create_stage2_defaults() -> ClinicalRAGState:
    """
    Return initial values for the Phase 10 Stage 2
    agentic workflow.

    Existing retrieval and LLM provider settings
    are intentionally not modified.
    """

    return {
        # Evidence grading
        "evidence_grade": "not_evaluated",
        "evidence_score": 0.0,
        "evidence_sufficient": False,
        "evidence_reason": "",
        "relevant_chunk_count": 0,
        "evidence_conflicts": [],
        "missing_information": [],

        # Query rewriting
        "rewritten_query": "",
        "query_history": [],
        "rewrite_reason": "",

        # Retry management
        "retry_count": 0,
        "max_retries": 2,

        # Answer generation
        "answer": "",
        "citations": [],

        # Groundedness
        "grounded": False,
        "groundedness_score": 0.0,
        "groundedness_reason": "",
        "unsupported_claims": [],

        # Human review
        "requires_human_review": False,
        "review_reason": "",
        "review_status": "not_required",

        # Observability
        "error_message": "",
        "total_latency_seconds": 0.0,
        "llm_call_count": 0,
        "retrieval_call_count": 0,

        # Conditional routing
        "next_action": "not_selected",
        "routing_reason": "",

        "evidence_sources": [],

        "generation_status": "not_started",
        "generation_latency_seconds": 0.0,
        "generation_error": "",
        "input_tokens": 0,
        "output_tokens": 0,
        "provisional_answer": "",

        "review_id": "",
    }
