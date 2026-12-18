
"""
Healthcare-AI-RAG
Phase 10 - Stage 2 - Step 19

Conditional Routing Module

Responsibilities:
- Select the next workflow action.
- Enforce retrieval retry limits.
- Prioritize unresolved clinical conflicts.
- Terminate safely for invalid agent states.
- Record routing decisions for observability.

No external API calls.
"""

from typing import Literal

from app.agentic.state import ClinicalRAGState


RouteName = Literal[
    "generate_answer",
    "rewrite_query",
    "human_review",
    "abstain",
]


VALID_ROUTES = {
    "generate_answer",
    "rewrite_query",
    "human_review",
    "abstain",
}


def make_decision(
    action: RouteName,
    reason: str,
) -> dict:
    """Return a structured routing decision."""

    return {
        "next_action": action,
        "routing_reason": reason,
    }


def decide_next_action(
    state: ClinicalRAGState,
) -> dict:
    """
    Evaluate the current agent state and
    determine the next workflow action.

    This function does not modify the input state.
    """

    evidence_grade = state.get(
        "evidence_grade",
        "not_evaluated",
    )

    evidence_sufficient = state.get(
        "evidence_sufficient",
        False,
    )

    requires_review = state.get(
        "requires_human_review",
        False,
    )

    evidence_conflicts = state.get(
        "evidence_conflicts",
        [],
    )

    review_status = state.get(
        "review_status",
        "not_required",
    )

    retry_count = state.get(
        "retry_count",
        0,
    )

    max_retries = state.get(
        "max_retries",
        2,
    )

    # -----------------------------------------
    # Rule 1: Prioritize clinical safety
    # -----------------------------------------

    if (
        evidence_grade == "contradictory"
        or requires_review is True
        or bool(evidence_conflicts)
        or review_status in ("pending", "rejected")
    ):

        return make_decision(
            "human_review",
            (
                "Unresolved clinical evidence or "
                "human review requirement detected."
            ),
        )

    # -----------------------------------------
    # Rule 2: Validate retry configuration
    # -----------------------------------------

    if (
        type(retry_count) is not int
        or type(max_retries) is not int
        or retry_count < 0
        or max_retries < 0
        or retry_count > max_retries
    ):

        return make_decision(
            "abstain",
            "Invalid retrieval retry configuration.",
        )

    # -----------------------------------------
    # Rule 3: Validate evidence state
    # -----------------------------------------

    if type(evidence_sufficient) is not bool:

        return make_decision(
            "abstain",
            "Invalid evidence sufficiency flag.",
        )

    if evidence_grade not in (
        "sufficient",
        "partial",
        "insufficient",
    ):

        return make_decision(
            "abstain",
            (
                "Evidence has not been evaluated "
                "or the evidence grade is invalid."
            ),
        )

    if evidence_sufficient != (
        evidence_grade == "sufficient"
    ):

        return make_decision(
            "abstain",
            "Inconsistent evidence grading state.",
        )

    # -----------------------------------------
    # Rule 4: Sufficient evidence
    # -----------------------------------------

    if evidence_grade == "sufficient":

        return make_decision(
            "generate_answer",
            (
                "Evidence is provisionally sufficient "
                "for answer generation."
            ),
        )

    # -----------------------------------------
    # Rule 5: Partial or insufficient evidence
    # -----------------------------------------

    if evidence_grade in (
        "partial",
        "insufficient",
    ):

        if retry_count < max_retries:

            return make_decision(
                "rewrite_query",
                (
                    "Evidence is incomplete and "
                    "retrieval retries remain."
                ),
            )

        return make_decision(
            "abstain",
            (
                "Evidence remains incomplete and "
                "the retrieval retry limit is reached."
            ),
        )

    # Defensive fallback
    return make_decision(
        "abstain",
        "No valid routing decision could be made.",
    )


def routing_decision_node(
    state: ClinicalRAGState,
) -> dict:
    """
    LangGraph node that records the routing decision
    in the shared agent state.
    """

    result = decide_next_action(state)

    result["workflow_status"] = "routing_completed"

    return result


def route_after_decision(
    state: ClinicalRAGState,
) -> RouteName:
    """
    Conditional edge function.

    LangGraph uses the returned route name
    to select the next node.
    """

    action = state.get(
        "next_action",
        "abstain",
    )

    if action not in VALID_ROUTES:
        return "abstain"

    # Recheck the decision to prevent stale or
    # inconsistent state from selecting a branch.
    expected = decide_next_action(state)

    if action != expected["next_action"]:
        return expected["next_action"]

    return action


# =============================================
# Temporary branch endpoints
# =============================================

def generate_answer_placeholder(
    state: ClinicalRAGState,
) -> dict:
    """
    Step 22 will implement actual answer generation.
    """

    return {
        "answer": "",
        "citations": [],
        "grounded": False,
        "workflow_status": "ready_for_generation",
    }


def rewrite_query_placeholder(
    state: ClinicalRAGState,
) -> dict:
    """
    Step 20 will implement query rewriting.
    Step 21 will connect the retrieval loop.

    Do not increment retry_count here.
    """

    return {
        "answer": "",
        "citations": [],
        "grounded": False,
        "workflow_status": "ready_for_query_rewrite",
    }


def human_review_placeholder(
    state: ClinicalRAGState,
) -> dict:
    """
    Step 24 will implement persistent
    human-in-the-loop review.
    """

    reason = (
        state.get("review_reason")
        or state.get("routing_reason")
        or "Clinical evidence requires verification."
    )

    return {
        "answer": "",
        "citations": [],
        "grounded": False,
        "requires_human_review": True,
        "review_status": "pending",
        "review_reason": reason,
        "workflow_status": "human_review_required",
    }


def abstain_node(
    state: ClinicalRAGState,
) -> dict:
    """
    Return a safe non-clinical response when
    evidence or workflow state is insufficient.
    """

    return {
        "answer": (
            "The available evidence or workflow state "
            "does not support a reliable answer. "
            "Additional verification is required."
        ),
        "citations": [],
        "grounded": False,
        "workflow_status": "abstained",
    }
