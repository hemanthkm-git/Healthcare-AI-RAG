
import re
import time

from app.agentic.state import ClinicalRAGState

from app.retrieval_provider import RetrievalProvider

from app.rag import build_context

from app.agentic.evidence_grader import grade_evidence

retrieval_router = RetrievalProvider()

def add_trace(state, message):

    return [
        *state.get("execution_trace", []),
        message,
    ]

def initialize_workflow(state: ClinicalRAGState):

    question = state.get("question", "").strip()

    if not question:
        raise ValueError("Clinical question cannot be empty.")

    return {
        "question": question,
        "retrieval_query": question,
        "retrieval_provider": state.get(
            "retrieval_provider", "azure"
        ),
        "llm_provider": state.get(
            "llm_provider", "azure"
        ),
        "top_k": state.get("top_k", 3),
        "retry_count": 0,
        "max_retries": state.get("max_retries", 2),
        "requires_human_review": False,
        "workflow_status": "initialized",
        "execution_trace": [
            "Clinical workflow initialized"
        ],
    }

def classify_question(state: ClinicalRAGState):

    question = state["question"].lower()

    rules = [

        (
            "medication",
            [
                "medication", "medications",
                "medicine", "medicines",
                "drug", "drugs", "dosage",
                "metformin", "lisinopril",
            ],
        ),

        (
            "vital_sign",
            [
                "blood pressure", "bp",
                "heart rate", "pulse",
                "temperature", "oxygen saturation",
            ],
        ),

        (
            "follow_up",
            [
                "follow-up", "follow up",
                "next visit", "return visit",
                "appointment",
            ],
        ),

        (
            "diagnosis",
            [
                "diagnosis", "diagnoses",
                "diagnosed", "condition",
                "conditions", "assessment",
            ],
        ),

        (
            "treatment_plan",
            [
                "treatment", "plan",
                "management", "therapy",
            ],
        ),

        (
            "clinical_history",
            [
                "history", "medical history",
                "past medical history",
            ],
        ),
    ]

    question_type = "general"

    for category, keywords in rules:

        matched = any(
            re.search(
                r"\b" + re.escape(keyword) + r"\b",
                question,
            )
            for keyword in keywords
        )

        if matched:

            question_type = category
            break

    print("Question type:", question_type)

    return {
        "question_type": question_type,
        "workflow_status": "classified",
        "execution_trace": add_trace(
            state,
            f"Question classified as {question_type}",
        ),
    }

def select_retrieval_strategy(
    state: ClinicalRAGState,
):

    provider = state["retrieval_provider"]

    question_type = state["question_type"]

    if provider == "faiss":

        search_mode = "vector"

    elif provider == "azure":

        if question_type == "medication":

            search_mode = "hybrid"

        elif question_type == "vital_sign":

            search_mode = "hybrid"

        elif question_type == "diagnosis":

            search_mode = "hybrid"

        elif question_type == "follow_up":

            search_mode = "keyword"

        elif question_type == "clinical_history":

            search_mode = "vector"

        else:

            search_mode = "hybrid"

    else:

        raise ValueError(
            f"Unsupported retrieval provider: {provider}"
        )

    print("Retrieval provider:", provider)
    print("Selected search mode:", search_mode)

    return {
        "search_mode": search_mode,
        "workflow_status": "strategy_selected",
        "execution_trace": add_trace(
            state,
            f"Selected {provider}/{search_mode}",
        ),
    }

def retrieve_evidence(state: ClinicalRAGState):

    start = time.perf_counter()

    results = retrieval_router.retrieve(
        query=state["retrieval_query"],
        top_k=state["top_k"],
        provider=state["retrieval_provider"],
        search_mode=state["search_mode"],
    )

    latency = time.perf_counter() - start

    context = build_context(results)

    print("Retrieved clinical chunks:", len(results))

    return {
        "retrieved_chunks": results,
        "context": context,
        "retrieval_latency_seconds": round(
            latency, 4
        ),
        "workflow_status": "evidence_retrieved",
        "execution_trace": add_trace(
            state,
            f"Retrieved {len(results)} clinical chunks",
        ),
    }

def grade_evidence_node(
    state: ClinicalRAGState,
) -> dict:
    """
    Phase 10 - Stage 2

    Evaluate retrieved clinical evidence and
    return partial LangGraph state updates.
    """

    question = state.get("question", "")

    retrieved_chunks = state.get(
        "retrieved_chunks",
        [],
    )

    context = state.get("context", "")

    result = grade_evidence(
        question=question,
        retrieved_chunks=retrieved_chunks,
        context=context,
    )

    result["workflow_status"] = "evidence_graded"

    return result
