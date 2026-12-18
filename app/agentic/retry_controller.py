
"""
Healthcare-AI-RAG
Phase 10 - Stage 2 - Step 21

Bounded Retrieval Controller

Responsibilities:
- Enforce retrieval attempt limits.
- Prevent duplicate retrieval queries.
- Track attempted queries.
- Preserve the original clinical question.
- Clear stale evidence before retrieval.
- Handle retrieval failures safely.
- Reuse existing retrieval providers.

No new external dependencies.
"""

from collections.abc import Callable
from copy import deepcopy

from app.agentic.state import ClinicalRAGState

from app.agentic.query_rewriter import (
    normalize_query,
    MAX_QUERY_LENGTH,
    HARD_MAX_RETRIES,
)


DEFAULT_MAX_RETRIES = 2
GRAPH_RECURSION_LIMIT = 40


def validate_retry_budget(
    state: ClinicalRAGState,
) -> str:
    """
    Return an error message for invalid retry state.

    An empty string means the state is valid.
    """

    retry_count = state.get("retry_count", 0)

    max_retries = state.get(
        "max_retries",
        DEFAULT_MAX_RETRIES,
    )

    call_count = state.get(
        "retrieval_call_count",
        0,
    )

    if (
        type(retry_count) is not int
        or type(max_retries) is not int
        or type(call_count) is not int
    ):
        return "Retrieval counters must be integers."

    if (
        retry_count < 0
        or max_retries < 0
        or call_count < 0
    ):
        return "Retrieval counters cannot be negative."

    if max_retries > HARD_MAX_RETRIES:
        return "Maximum retry limit exceeds hard limit."

    if retry_count > max_retries:
        return "Retry budget has been exceeded."

    if call_count > max_retries + 1:
        return "Retrieval call budget has been exceeded."

    if retry_count != max(0, call_count - 1):
        return "Retrieval counters are inconsistent."

    return ""


def get_query_history(
    state: ClinicalRAGState,
) -> list[str]:

    history = state.get("query_history", [])

    if not isinstance(history, list):
        raise ValueError("Invalid query history.")

    if not all(
        isinstance(item, str) and item.strip()
        for item in history
    ):
        raise ValueError("Invalid query history entry.")

    normalized = [
        normalize_query(item)
        for item in history
    ]

    if len(normalized) != len(set(normalized)):
        raise ValueError("Duplicate query history entries.")

    return list(history)


def has_review_requirement(
    state: ClinicalRAGState,
) -> bool:

    return (
        state.get("requires_human_review") is True
        or bool(state.get("evidence_conflicts"))
        or state.get("evidence_grade") == "contradictory"
        or state.get("review_status", "not_required")
        != "not_required"
    )


def reset_evidence_fields() -> dict:
    """
    Clear evidence from the previous retrieval.

    Do not clear the original question, provider
    configuration, retry counters or query history.
    """

    return {
        "retrieved_chunks": [],
        "context": "",
        "evidence_grade": "not_evaluated",
        "evidence_score": 0.0,
        "evidence_sufficient": False,
        "evidence_reason": "",
        "relevant_chunk_count": 0,
        "evidence_conflicts": [],
        "missing_information": [],
        "answer": "",
        "citations": [],
        "grounded": False,
        "groundedness_score": 0.0,
        "groundedness_reason": "",
        "unsupported_claims": [],
        "next_action": "not_selected",
        "routing_reason": "",
        "error_message": "",
    }


def failure_result(
    reason: str,
    **updates,
) -> dict:
    """
    Fail safely without exposing provider secrets.
    """

    result = reset_evidence_fields()

    result.update({
        "workflow_status": "retrieval_failed",
        "error_message": reason,
        "next_action": "abstain",
        "routing_reason": reason,
    })

    result.update(updates)

    return result


def route_after_query_rewrite(
    state: ClinicalRAGState,
) -> str:
    """
    Decide whether a rewritten query may be retried.
    """

    if has_review_requirement(state):
        return "human_review"

    if validate_retry_budget(state):
        return "abstain"

    if (
        state.get("workflow_status")
        != "query_rewritten"
    ):
        return "abstain"

    if state.get("evidence_grade") not in (
        "partial",
        "insufficient",
    ):
        return "abstain"

    if state.get("evidence_sufficient") is not False:
        return "abstain"

    if state.get("retry_count", 0) >= state.get(
        "max_retries",
        DEFAULT_MAX_RETRIES,
    ):
        return "abstain"

    query = state.get("rewritten_query", "")

    if (
        not isinstance(query, str)
        or not query.strip()
        or len(query) > MAX_QUERY_LENGTH
    ):
        return "abstain"

    try:
        history = get_query_history(state)
    except ValueError:
        return "abstain"

    current_query = state.get("retrieval_query", "")

    original_question = state.get("question", "")

    if (
        not isinstance(current_query, str)
        or not isinstance(original_question, str)
        or not original_question.strip()
    ):
        return "abstain"

    if not query.startswith(original_question.strip()):
        return "abstain"

    seen = {
        normalize_query(item)
        for item in history + [
            current_query,
            original_question,
        ]
    }

    if normalize_query(query) in seen:
        return "abstain"

    return "retry"


def create_bounded_retrieval_node(
    retrieve_function: Callable,
) -> Callable:
    """
    Wrap the existing retrieval node.

    The existing retrieval function must:
    - Accept an agent state.
    - Read the retrieval_query field.
    - Return a dictionary of state updates.
    """

    def bounded_retrieval_node(
        state: ClinicalRAGState,
    ) -> dict:

        # Preserve clinical safety flags.
        if has_review_requirement(state):
            return {
                "workflow_status": "retrieval_blocked",
                "next_action": "human_review",
                "requires_human_review": True,
                "review_status": "pending",
                "answer": "",
                "citations": [],
                "grounded": False,
            }

        budget_error = validate_retry_budget(state)

        if budget_error:
            return failure_result(budget_error)

        call_count = state.get(
            "retrieval_call_count",
            0,
        )

        retry_count = state.get(
            "retry_count",
            0,
        )

        max_retries = state.get(
            "max_retries",
            DEFAULT_MAX_RETRIES,
        )

        if call_count >= max_retries + 1:
            return failure_result(
                "Maximum retrieval attempts reached."
            )

        question = state.get("question", "")

        if (
            not isinstance(question, str)
            or not question.strip()
        ):
            return failure_result(
                "Original question is invalid."
            )

        try:
            history = get_query_history(state)
        except ValueError:
            return failure_result(
                "Invalid retrieval query history."
            )

        # Initial retrieval.
        if call_count == 0:

            if history:
                return failure_result(
                    "Initial retrieval has unexpected history."
                )

            query = (
                state.get("retrieval_query")
                or question
            )

        # Additional retrieval attempt.
        else:

            if route_after_query_rewrite(state) != "retry":
                return failure_result(
                    "Rewritten query is not eligible for retry."
                )

            query = state.get("rewritten_query", "")

            retry_count += 1

        if (
            not isinstance(query, str)
            or not query.strip()
            or len(query) > MAX_QUERY_LENGTH
        ):
            return failure_result(
                "Retrieval query is invalid."
            )

        query = query.strip()

        if normalize_query(query) in {
            normalize_query(item)
            for item in history
        }:
            return failure_result(
                "Duplicate retrieval query blocked."
            )

        history.append(query)

        call_count += 1

        # Create isolated working state.
        working_state = deepcopy(dict(state))

        working_state.update(
            reset_evidence_fields()
        )

        working_state.update({
            "retrieval_query": query,
            "rewritten_query": "",
            "retry_count": retry_count,
            "retrieval_call_count": call_count,
            "query_history": list(history),
            "workflow_status": "retrieving",
        })

        counters = {
            "retrieval_query": query,
            "rewritten_query": "",
            "retry_count": retry_count,
            "max_retries": max_retries,
            "retrieval_call_count": call_count,
            "query_history": list(history),
        }

        try:

            provider_result = retrieve_function(
                working_state
            )

            if not isinstance(provider_result, dict):
                return failure_result(
                    "Retrieval returned an invalid result.",
                    **counters,
                )

            if (
                provider_result.get("error_message")
                or provider_result.get("workflow_status")
                in (
                    "error",
                    "failed",
                    "retrieval_failed",
                )
            ):
                return failure_result(
                    "Retrieval provider reported a failure.",
                    **counters,
                )

            if "retrieved_chunks" not in provider_result:
                return failure_result(
                    "Retrieval result is missing chunks.",
                    **counters,
                )

            chunks = provider_result["retrieved_chunks"]

            if not isinstance(chunks, list):
                return failure_result(
                    "Retrieved chunks must be a list.",
                    **counters,
                )

            context = provider_result.get(
                "context",
                "",
            )

            if not isinstance(context, str):
                return failure_result(
                    "Retrieved context must be text.",
                    **counters,
                )

            # Only accept expected retrieval outputs.
            # Do not allow the provider to overwrite
            # the question or retry counters.
            result = reset_evidence_fields()

            result.update({
                "retrieved_chunks": chunks,
                "context": context,
                "workflow_status": "retrieval_completed",
            })

            result.update(counters)

            # Preserve optional execution trace.
            if "execution_trace" in provider_result:
                result["execution_trace"] = (
                    provider_result["execution_trace"]
                )

            # Preserve safety signals if returned
            # by the existing retrieval provider.
            if has_review_requirement(provider_result):

                result.update({
                    "requires_human_review": True,
                    "review_status": "pending",
                    "evidence_conflicts": (
                        provider_result.get(
                            "evidence_conflicts",
                            [],
                        )
                    ),
                    "workflow_status": "retrieval_blocked",
                    "next_action": "human_review",
                })

            return result

        except Exception:

            # Avoid returning raw exception text,
            # which may contain credentials or URLs.
            return failure_result(
                "Retrieval provider execution failed.",
                **counters,
            )

    return bounded_retrieval_node


def route_after_retrieval(
    state: ClinicalRAGState,
) -> str:
    """
    Prevent failed retrieval from reaching
    clinical evidence grading.
    """

    if has_review_requirement(state):
        return "human_review"

    if state.get("workflow_status") == (
        "retrieval_completed"
    ):
        return "grade_evidence"

    return "abstain"
