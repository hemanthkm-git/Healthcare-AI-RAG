
import time

from app.agentic.observability import log_workflow

from app.agentic.graph import clinical_graph

from app.agentic.retry_controller import (
    GRAPH_RECURSION_LIMIT,
)

def run_agentic_rag(
    question,
    retrieval_provider="faiss",
    llm_provider="ollama",
    search_mode="vector",
    top_k=5,
    max_retries=2,
):

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question is required.")

    if len(question) > 600:
        raise ValueError("Question is too long.")

    if type(top_k) is not int or not 1 <= top_k <= 10:
        raise ValueError("Invalid top_k.")

    if type(max_retries) is not int or not 0 <= max_retries <= 2:
        raise ValueError("Invalid retry budget.")

    initial_state = {
        "question": question.strip(),
        "retrieval_query": question.strip(),
        "retrieval_provider": retrieval_provider,
        "llm_provider": llm_provider,
        "search_mode": search_mode,
        "top_k": top_k,
        "max_retries": max_retries,
    }

    start = time.perf_counter()

    result = clinical_graph.invoke(
        initial_state,
        config={
            "recursion_limit": GRAPH_RECURSION_LIMIT,
        },
    )

    result["total_latency_seconds"] = (
        time.perf_counter() - start
    )

    log_workflow(result)

    return result