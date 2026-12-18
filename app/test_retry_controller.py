
"""
Healthcare-AI-RAG
Phase 10 - Stage 2 - Step 21

Bounded Retrieval Controller Tests

Synthetic data and mock retrieval only.
No Azure or Ollama calls.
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

from app.agentic.retry_controller import (
    validate_retry_budget,
    create_bounded_retrieval_node,
    route_after_query_rewrite,
    route_after_retrieval,
    GRAPH_RECURSION_LIMIT,
)

from app.agentic.query_rewriter import (
    rewrite_query_node,
)

from app.agentic.routing import (
    routing_decision_node,
    route_after_decision,
    generate_answer_placeholder,
    human_review_placeholder,
    abstain_node,
)


def make_state(**overrides):

    question = "What is the HbA1c value?"

    state = create_stage2_defaults()

    state.update({
        "question": question,
        "retrieval_query": question,
        "retry_count": 0,
        "max_retries": 2,
        "retrieval_call_count": 0,
    })

    state.update(overrides)

    return state


def make_mock_retriever(responses):
    """
    Return predefined evidence for each call.
    """

    calls = []

    def retrieve(state):

        calls.append(
            state["retrieval_query"]
        )

        index = len(calls) - 1

        if index >= len(responses):
            raise RuntimeError(
                "Unexpected extra retrieval call."
            )

        response = responses[index]

        if isinstance(response, Exception):
            raise response

        return {
            "retrieved_chunks": response,
            "context": "\n".join(response),
        }

    return retrieve, calls


def mock_grade_evidence(state):
    """
    Mock evidence grading for workflow tests.

    This deliberately uses predefined synthetic
    markers. It does not evaluate clinical quality.
    """

    chunks = state.get(
        "retrieved_chunks",
        [],
    )

    if "CONTRADICTORY" in chunks:

        return {
            "evidence_grade": "contradictory",
            "evidence_sufficient": False,
            "evidence_conflicts": [
                "Unresolved synthetic conflict"
            ],
        }

    if "SUFFICIENT" in chunks:

        return {
            "evidence_grade": "sufficient",
            "evidence_sufficient": True,
        }

    if "PARTIAL" in chunks:

        return {
            "evidence_grade": "partial",
            "evidence_sufficient": False,
            "missing_information": [
                "HbA1c value"
            ],
        }

    return {
        "evidence_grade": "insufficient",
        "evidence_sufficient": False,
    }


def build_retry_test_graph(retrieve_function):

    workflow = StateGraph(
        ClinicalRAGState
    )

    workflow.add_node(
        "retrieve",
        create_bounded_retrieval_node(
            retrieve_function
        ),
    )

    workflow.add_node(
        "grade_evidence",
        mock_grade_evidence,
    )

    workflow.add_node(
        "routing_decision",
        routing_decision_node,
    )

    workflow.add_node(
        "rewrite_query",
        rewrite_query_node,
    )

    workflow.add_node(
        "generate_answer",
        generate_answer_placeholder,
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
        "retrieve",
    )

    workflow.add_conditional_edges(
        "retrieve",
        route_after_retrieval,
        {
            "grade_evidence": "grade_evidence",
            "human_review": "human_review",
            "abstain": "abstain",
        },
    )

    workflow.add_edge(
        "grade_evidence",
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

    workflow.add_conditional_edges(
        "rewrite_query",
        route_after_query_rewrite,
        {
            "retry": "retrieve",
            "human_review": "human_review",
            "abstain": "abstain",
        },
    )

    for node in (
        "generate_answer",
        "human_review",
        "abstain",
    ):
        workflow.add_edge(node, END)

    return workflow.compile()


class TestRetryController(unittest.TestCase):

    def test_01_valid_initial_budget(self):

        self.assertEqual(
            validate_retry_budget(make_state()),
            "",
        )

    def test_02_negative_retry_count(self):

        self.assertTrue(
            validate_retry_budget(
                make_state(retry_count=-1)
            )
        )

    def test_03_hard_retry_limit(self):

        self.assertTrue(
            validate_retry_budget(
                make_state(max_retries=10)
            )
        )

    def test_04_invalid_counter_type(self):

        self.assertTrue(
            validate_retry_budget(
                make_state(retry_count="1")
            )
        )

    def test_05_inconsistent_counters(self):

        self.assertTrue(
            validate_retry_budget(
                make_state(
                    retrieval_call_count=2,
                    retry_count=0,
                )
            )
        )

    def test_06_initial_retrieval_count(self):

        retrieve, calls = make_mock_retriever(
            [["SUFFICIENT"]]
        )

        node = create_bounded_retrieval_node(
            retrieve
        )

        result = node(make_state())

        self.assertEqual(
            result["retrieval_call_count"],
            1,
        )

        self.assertEqual(
            result["retry_count"],
            0,
        )

        self.assertEqual(len(calls), 1)

    def test_07_query_history_recorded(self):

        retrieve, _ = make_mock_retriever(
            [["SUFFICIENT"]]
        )

        state = make_state()

        result = create_bounded_retrieval_node(
            retrieve
        )(state)

        self.assertEqual(
            result["query_history"],
            [state["question"]],
        )

    def test_08_stale_evidence_cleared(self):

        retrieve, _ = make_mock_retriever(
            [["NEW EVIDENCE"]]
        )

        state = make_state(
            retrieved_chunks=["OLD EVIDENCE"],
            context="OLD CONTEXT",
            answer="OLD ANSWER",
            grounded=True,
        )

        result = create_bounded_retrieval_node(
            retrieve
        )(state)

        self.assertEqual(
            result["retrieved_chunks"],
            ["NEW EVIDENCE"],
        )

        self.assertEqual(result["answer"], "")

        self.assertFalse(result["grounded"])

    def test_09_input_not_mutated(self):

        retrieve, _ = make_mock_retriever(
            [["SUFFICIENT"]]
        )

        state = make_state()

        original = deepcopy(state)

        create_bounded_retrieval_node(
            retrieve
        )(state)

        self.assertEqual(state, original)

    def test_10_provider_exception(self):

        retrieve, calls = make_mock_retriever(
            [RuntimeError("Synthetic secret")]
        )

        result = create_bounded_retrieval_node(
            retrieve
        )(make_state())

        self.assertEqual(
            result["workflow_status"],
            "retrieval_failed",
        )

        self.assertEqual(
            result["retrieval_call_count"],
            1,
        )

        self.assertNotIn(
            "Synthetic secret",
            result["error_message"],
        )

        self.assertEqual(len(calls), 1)

    def test_11_invalid_provider_output(self):

        def invalid_retrieve(state):
            return None

        result = create_bounded_retrieval_node(
            invalid_retrieve
        )(make_state())

        self.assertEqual(
            result["workflow_status"],
            "retrieval_failed",
        )

    def test_12_missing_retrieved_chunks(self):

        def invalid_retrieve(state):
            return {"context": "Test"}

        result = create_bounded_retrieval_node(
            invalid_retrieve
        )(make_state())

        self.assertEqual(
            result["workflow_status"],
            "retrieval_failed",
        )

    def test_13_duplicate_query_blocked(self):

        state = make_state(
            retrieval_call_count=1,
            evidence_grade="insufficient",
            rewritten_query="What is the HbA1c value?",
            query_history=[
                "What is the HbA1c value?"
            ],
            workflow_status="query_rewritten",
        )

        self.assertEqual(
            route_after_query_rewrite(state),
            "abstain",
        )

    def test_14_empty_rewritten_query(self):

        state = make_state(
            retrieval_call_count=1,
            evidence_grade="insufficient",
            rewritten_query="",
            workflow_status="query_rewritten",
        )

        self.assertEqual(
            route_after_query_rewrite(state),
            "abstain",
        )

    def test_15_review_requirement_blocks_retry(self):

        state = make_state(
            requires_human_review=True,
        )

        self.assertEqual(
            route_after_query_rewrite(state),
            "human_review",
        )

    def test_16_failed_retrieval_skips_grading(self):

        state = make_state(
            workflow_status="retrieval_failed",
        )

        self.assertEqual(
            route_after_retrieval(state),
            "abstain",
        )

    def test_17_provider_cannot_override_counters(self):

        def retrieve(state):

            return {
                "retrieved_chunks": ["SUFFICIENT"],
                "context": "Synthetic evidence",
                "retry_count": 999,
                "retrieval_call_count": 999,
                "question": "Changed question",
            }

        result = create_bounded_retrieval_node(
            retrieve
        )(make_state())

        self.assertEqual(
            result["retrieval_call_count"],
            1,
        )

        self.assertEqual(
            result["retry_count"],
            0,
        )

        self.assertNotIn("question", result)

    def test_18_exhausted_budget_blocks_provider(self):

        retrieve, calls = make_mock_retriever(
            [["SUFFICIENT"]]
        )

        result = create_bounded_retrieval_node(
            retrieve
        )(make_state(
            retry_count=2,
            retrieval_call_count=3,
        ))

        self.assertEqual(len(calls), 0)

        self.assertEqual(
            result["workflow_status"],
            "retrieval_failed",
        )


class TestRetryGraph(unittest.TestCase):

    def run_graph(
        self,
        responses,
        **overrides,
    ):

        retrieve, calls = make_mock_retriever(
            responses
        )

        graph = build_retry_test_graph(
            retrieve
        )

        result = graph.invoke(
            make_state(**overrides),
            config={
                "recursion_limit":
                    GRAPH_RECURSION_LIMIT
            },
        )

        self.assertEqual(
            result["retrieval_call_count"],
            len(calls),
        )

        self.assertEqual(
            result["retry_count"],
            max(0, len(calls) - 1),
        )

        self.assertEqual(
            result["query_history"],
            calls,
        )

        self.assertLessEqual(
            len(calls),
            3,
        )

        return result, calls

    def test_19_success_without_retry(self):

        result, calls = self.run_graph(
            [["SUFFICIENT"]]
        )

        self.assertEqual(len(calls), 1)

        self.assertEqual(
            result["workflow_status"],
            "ready_for_generation",
        )

    def test_20_success_after_first_retry(self):

        result, calls = self.run_graph([
            ["INSUFFICIENT"],
            ["SUFFICIENT"],
        ])

        self.assertEqual(len(calls), 2)

        self.assertEqual(
            result["workflow_status"],
            "ready_for_generation",
        )

    def test_21_success_after_second_retry(self):

        result, calls = self.run_graph([
            ["INSUFFICIENT"],
            ["PARTIAL"],
            ["SUFFICIENT"],
        ])

        self.assertEqual(len(calls), 3)

        self.assertEqual(
            result["workflow_status"],
            "ready_for_generation",
        )

    def test_22_all_attempts_exhausted(self):

        result, calls = self.run_graph([
            ["INSUFFICIENT"],
            ["INSUFFICIENT"],
            ["INSUFFICIENT"],
        ])

        self.assertEqual(len(calls), 3)

        self.assertEqual(
            result["workflow_status"],
            "abstained",
        )

    def test_23_initial_conflict(self):

        result, calls = self.run_graph([
            ["CONTRADICTORY"],
        ])

        self.assertEqual(len(calls), 1)

        self.assertEqual(
            result["workflow_status"],
            "human_review_required",
        )

    def test_24_conflict_during_retry(self):

        result, calls = self.run_graph([
            ["INSUFFICIENT"],
            ["CONTRADICTORY"],
        ])

        self.assertEqual(len(calls), 2)

        self.assertEqual(
            result["workflow_status"],
            "human_review_required",
        )

    def test_25_zero_retries(self):

        result, calls = self.run_graph(
            [["INSUFFICIENT"]],
            max_retries=0,
        )

        self.assertEqual(len(calls), 1)

        self.assertEqual(
            result["workflow_status"],
            "abstained",
        )

    def test_26_provider_failure_during_retry(self):

        result, calls = self.run_graph([
            ["INSUFFICIENT"],
            RuntimeError("Synthetic failure"),
        ])

        self.assertEqual(len(calls), 2)

        self.assertEqual(
            result["workflow_status"],
            "abstained",
        )

    def test_27_all_queries_distinct(self):

        result, calls = self.run_graph([
            ["INSUFFICIENT"],
            ["INSUFFICIENT"],
            ["SUFFICIENT"],
        ])

        self.assertEqual(
            len(set(calls)),
            len(calls),
        )

    def test_28_original_question_preserved(self):

        result, calls = self.run_graph([
            ["INSUFFICIENT"],
            ["SUFFICIENT"],
        ])

        self.assertEqual(
            result["question"],
            "What is the HbA1c value?",
        )

    def test_29_unsupported_query_stops_safely(self):

        result, calls = self.run_graph(
            [["INSUFFICIENT"]],
            question="Why does the patient feel tired?",
            retrieval_query=(
                "Why does the patient feel tired?"
            ),
        )

        self.assertEqual(len(calls), 1)

        self.assertEqual(
            result["workflow_status"],
            "abstained",
        )

    def test_30_no_stale_evidence_after_retry(self):

        result, calls = self.run_graph([
            ["INSUFFICIENT", "OLD EVIDENCE"],
            ["SUFFICIENT", "NEW EVIDENCE"],
        ])

        self.assertNotIn(
            "OLD EVIDENCE",
            result["retrieved_chunks"],
        )

        self.assertIn(
            "NEW EVIDENCE",
            result["retrieved_chunks"],
        )


if __name__ == "__main__":

    print("=" * 60)
    print("Healthcare-AI-RAG")
    print("Phase 10 - Stage 2 - Step 21")
    print("Bounded Retrieval Retry Tests")
    print("=" * 60)

    unittest.main(verbosity=2)
