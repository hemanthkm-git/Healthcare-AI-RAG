
from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from app.agentic.state import ClinicalRAGState

from app.agentic.nodes import (
    initialize_workflow,
    classify_question,
    select_retrieval_strategy,
    retrieve_evidence,
)

def build_clinical_graph():

    builder = StateGraph(ClinicalRAGState)

    builder.add_node(
        "initialize",
        initialize_workflow,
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
        retrieve_evidence,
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

    builder.add_edge(
        "retrieve",
        END,
    )

    return builder.compile()

clinical_graph = build_clinical_graph()