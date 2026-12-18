
"""
Healthcare-AI-RAG
Phase 10 - Stage 2 - Step 19

Conditional Routing Unit Tests

Synthetic data only.
No Azure or Ollama API calls.
"""

import unittest

from copy import deepcopy

from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from app.agentic.state import (
    ClinicalRAGState,
    create_stage2_defaults,
)

from app.agentic.routing import (
    decide_next_action,
    routing_decision_node,
    route_after_decision,
    generate_answer_placeholder,
    rewrite_query_placeholder,
    human_review_placeholder,
    abstain_node,
)


def make_state(
    grade="insufficient",
    retry_count=0,
    max_retries=2,
    **overrides,
):
    """Create an isolated synthetic agent state."""

    state = create_stage2_defaults()

    state.update({
        "question": "What is the documented HbA1c?",
        "evidence_grade": grade,
        "evidence_sufficient": (
            grade == "sufficient"
        ),
        "retry_count": retry_count,
        "max_retries": max_retries,
    })

    state.update(overrides)

    return state


class TestConditionalRouting(unittest.TestCase):

    def check_route(
        self,
        state,
        expected,
    ):

        result = decide_next_action(state)

        self.assertEqual(
            result["next_action"],
            expected,
            msg=result["routing_reason"],
        )

        self.assertTrue(
            result["routing_reason"]
        )

        return result

    def test_01_sufficient_evidence(self):

        self.check_route(
            make_state("sufficient"),
            "generate_answer",
        )

    def test_02_partial_evidence(self):

        self.check_route(
            make_state("partial"),
            "rewrite_query",
        )

    def test_03_insufficient_evidence(self):

        self.check_route(
            make_state("insufficient"),
            "rewrite_query",
        )

    def test_04_retry_remaining(self):

        self.check_route(
            make_state(
                "insufficient",
                retry_count=1,
                max_retries=2,
            ),
            "rewrite_query",
        )

    def test_05_retry_limit_reached(self):

        self.check_route(
            make_state(
                "insufficient",
                retry_count=2,
                max_retries=2,
            ),
            "abstain",
        )

    def test_06_partial_retry_exhausted(self):

        self.check_route(
            make_state(
                "partial",
                retry_count=2,
                max_retries=2,
            ),
            "abstain",
        )

    def test_07_contradictory_evidence(self):

        self.check_route(
            make_state("contradictory"),
            "human_review",
        )

    def test_08_review_flag_priority(self):

        self.check_route(
            make_state(
                "sufficient",
                requires_human_review=True,
            ),
            "human_review",
        )

    def test_09_unresolved_conflicts(self):

        self.check_route(
            make_state(
                "sufficient",
                evidence_conflicts=[
                    "Metformin 500 mg",
                    "Metformin 1000 mg",
                ],
            ),
            "human_review",
        )

    def test_10_not_evaluated(self):

        self.check_route(
            make_state("not_evaluated"),
            "abstain",
        )

    def test_11_invalid_grade(self):

        self.check_route(
            make_state("unknown_grade"),
            "abstain",
        )

    def test_12_negative_retry_count(self):

        self.check_route(
            make_state(
                retry_count=-1,
            ),
            "abstain",
        )

    def test_13_invalid_retry_type(self):

        self.check_route(
            make_state(
                retry_count="1",
            ),
            "abstain",
        )

    def test_14_inconsistent_evidence_state(self):

        self.check_route(
            make_state(
                "sufficient",
                evidence_sufficient=False,
            ),
            "abstain",
        )

    def test_15_zero_retries_allowed(self):

        self.check_route(
            make_state(
                "insufficient",
                max_retries=0,
            ),
            "abstain",
        )

    def test_16_sufficient_at_retry_limit(self):

        self.check_route(
            make_state(
                "sufficient",
                retry_count=2,
                max_retries=2,
            ),
            "generate_answer",
        )

    def test_17_no_input_mutation(self):

        state = make_state("partial")

        original = deepcopy(state)

        decide_next_action(state)

        self.assertEqual(
            state,
            original,
        )

    def test_18_pending_review(self):

        self.check_route(
            make_state(
                "sufficient",
                review_status="pending",
            ),
            "human_review",
        )

    def test_19_invalid_selected_route(self):

        state = make_state("sufficient")

        state["next_action"] = "invalid_route"

        self.assertEqual(
            route_after_decision(state),
            "abstain",
        )

    def test_20_stale_routing_decision(self):

        state = make_state("contradictory")

        state["next_action"] = "generate_answer"

        self.assertEqual(
            route_after_decision(state),
            "human_review",
        )


def build_routing_test_graph():
    """
    Build a small isolated graph for testing
    actual LangGraph conditional edge execution.

    This does not replace the existing RAG graph.
    """

    workflow = StateGraph(ClinicalRAGState)

    workflow.add_node(
        "routing_decision",
        routing_decision_node,
    )

    workflow.add_node(
        "generate_answer",
        generate_answer_placeholder,
    )

    workflow.add_node(
        "rewrite_query",
        rewrite_query_placeholder,
    )

    workflow.add_node(
        "human_review",
        human_review_placeholder,
    )

    workflow.add_node(
        "abstain",
        abstain_node,
    )

    workflow.add_edge(
        START,
        "routing_decision",
    )

    workflow.add_conditional_edges(
        "routing_decision",
        route_after_decision,
        {
            "generate_answer": "generate_answer",
            "rewrite_query": "rewrite_query",
            "human_review": "human_review",
            "abstain": "abstain",
        },
    )

    for node in (
        "generate_answer",
        "rewrite_query",
        "human_review",
        "abstain",
    ):
        workflow.add_edge(node, END)

    return workflow.compile()


class TestRoutingGraph(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.graph = build_routing_test_graph()

    def test_21_generation_branch(self):

        result = self.graph.invoke(
            make_state("sufficient")
        )

        self.assertEqual(
            result["next_action"],
            "generate_answer",
        )

        self.assertEqual(
            result["workflow_status"],
            "ready_for_generation",
        )

        # No clinical answer generated yet.
        self.assertEqual(
            result["answer"],
            "",
        )

    def test_22_query_rewrite_branch(self):

        result = self.graph.invoke(
            make_state("partial")
        )

        self.assertEqual(
            result["next_action"],
            "rewrite_query",
        )

        self.assertEqual(
            result["workflow_status"],
            "ready_for_query_rewrite",
        )

        # Retry count must not increase
        # until actual retrieval is retried.
        self.assertEqual(
            result["retry_count"],
            0,
        )

    def test_23_human_review_branch(self):

        result = self.graph.invoke(
            make_state("contradictory")
        )

        self.assertEqual(
            result["next_action"],
            "human_review",
        )

        self.assertEqual(
            result["workflow_status"],
            "human_review_required",
        )

        self.assertTrue(
            result["requires_human_review"]
        )

        self.assertEqual(
            result["review_status"],
            "pending",
        )

    def test_24_abstention_branch(self):

        result = self.graph.invoke(
            make_state(
                "insufficient",
                retry_count=2,
                max_retries=2,
            )
        )

        self.assertEqual(
            result["next_action"],
            "abstain",
        )

        self.assertEqual(
            result["workflow_status"],
            "abstained",
        )

        self.assertIn(
            "does not support a reliable answer",
            result["answer"],
        )

        self.assertFalse(
            result["grounded"]
        )

        self.assertEqual(
            result["citations"],
            [],
        )


if __name__ == "__main__":

    print("=" * 60)
    print("Healthcare-AI-RAG")
    print("Phase 10 - Stage 2 - Step 19")
    print("Conditional Routing Tests")
    print("=" * 60)

    unittest.main(verbosity=2)
