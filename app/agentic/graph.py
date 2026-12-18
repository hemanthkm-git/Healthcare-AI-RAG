
"""
Healthcare-AI-RAG
Phase 10 - Integrated Agentic RAG
"""

from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from app.agentic.state import (
    ClinicalRAGState,
    create_stage2_defaults,
)

from app.agentic.nodes import (
    initialize_workflow,
    classify_question,
    select_retrieval_strategy,
    retrieve_evidence,
    grade_evidence_node,
)

from app.agentic.query_rewriter import (
    rewrite_query_node,
)

from app.agentic.routing import (
    routing_decision_node,
    route_after_decision,
    abstain_node,
)

from app.agentic.retry_controller import (
    create_bounded_retrieval_node,
    route_after_retrieval,
    route_after_query_rewrite,
    GRAPH_RECURSION_LIMIT,
)

from app.agentic.answer_generator import (
    create_answer_generation_node,
)

from app.agentic.generation_adapter import (
    generate_clinical_answer,
)

from app.agentic.groundedness import (
    groundedness_node,
)

from app.agentic.review_store import (
    human_review_node,
)

def initialize_agentic_workflow(state):

    result = {
        **create_stage2_defaults(),
        **initialize_workflow(state),
    }

    result.update({
        "retry_count": 0,
        "retrieval_call_count": 0,
        "query_history": [],
        "rewritten_query": "",
        "max_retries": state.get("max_retries", 2),
    })

    return result

def route_after_generation(state):

    if state.get("requires_human_review"):
        return "human_review"

    if state.get("generation_status") == "completed":
        return "groundedness"

    return "abstain"

def route_after_groundedness(state):

    if (
        state.get("grounded") is True
        and state.get("workflow_status") == "completed"
        and state.get("answer")
        and not state.get("requires_human_review")
    ):
        return "complete"

    return "human_review"

def build_clinical_graph(
    retrieval_function=retrieve_evidence,
    generation_function=generate_clinical_answer,
    review_function=human_review_node,
):

    builder = StateGraph(ClinicalRAGState)

    builder.add_node(
        "initialize",
        initialize_agentic_workflow,
    )

    builder.add_node(
        "classify",
        classify_question,
    )

    builder.add_node(
        "select_strategy",
        select_retrieval_strategy,
    )

    builder.add_node(
        "retrieve",
        create_bounded_retrieval_node(
            retrieval_function
        ),
    )

    builder.add_node(
        "grade_evidence",
        grade_evidence_node,
    )

    builder.add_node(
        "routing_decision",
        routing_decision_node,
    )

    builder.add_node(
        "rewrite_query",
        rewrite_query_node,
    )

    builder.add_node(
        "generate_answer",
        create_answer_generation_node(
            generation_function
        ),
    )

    builder.add_node(
        "groundedness",
        groundedness_node,
    )

    builder.add_node(
        "human_review",
        review_function,
    )

    builder.add_node(
        "abstain",
        abstain_node,
    )

    builder.add_edge(
        START,
        "initialize",
    )

    builder.add_edge(
        "initialize",
        "classify",
    )

    builder.add_edge(
        "classify",
        "select_strategy",
    )

    builder.add_edge(
        "select_strategy",
        "retrieve",
    )

    builder.add_conditional_edges(
        "retrieve",
        route_after_retrieval,
        {
            "grade_evidence": "grade_evidence",
            "human_review": "human_review",
            "abstain": "abstain",
        },
    )

    builder.add_edge(
        "grade_evidence",
        "routing_decision",
    )

    builder.add_conditional_edges(
        "routing_decision",
        route_after_decision,
        {
            "generate_answer": "generate_answer",
            "rewrite_query": "rewrite_query",
            "human_review": "human_review",
            "abstain": "abstain",
        },
    )

    builder.add_conditional_edges(
        "rewrite_query",
        route_after_query_rewrite,
        {
            "retry": "retrieve",
            "human_review": "human_review",
            "abstain": "abstain",
        },
    )

    builder.add_conditional_edges(
        "generate_answer",
        route_after_generation,
        {
            "groundedness": "groundedness",
            "human_review": "human_review",
            "abstain": "abstain",
        },
    )

    builder.add_conditional_edges(
        "groundedness",
        route_after_groundedness,
        {
            "complete": END,
            "human_review": "human_review",
        },
    )

    builder.add_edge(
        "human_review",
        END,
    )

    builder.add_edge(
        "abstain",
        END,
    )

    return builder.compile()

clinical_graph = build_clinical_graph()