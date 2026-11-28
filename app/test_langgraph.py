
from typing import TypedDict

from langgraph.graph import (
    StateGraph,
    START,
    END,
)

class ClinicalState(TypedDict):

    question: str
    processed_question: str
    status: str

def receive_question(state: ClinicalState):

    print("Node 1: Receiving clinical question")

    return {
        "processed_question": state["question"].strip(),
        "status": "Question received",
    }

def process_question(state: ClinicalState):

    print("Node 2: Processing clinical question")

    return {
        "processed_question": (
            state["processed_question"].lower()
        ),
        "status": "Question processed",
    }

builder = StateGraph(ClinicalState)

builder.add_node(
    "receive_question",
    receive_question,
)

builder.add_node(
    "process_question",
    process_question,
)

builder.add_edge(
    START,
    "receive_question",
)

builder.add_edge(
    "receive_question",
    "process_question",
)

builder.add_edge(
    "process_question",
    END,
)

graph = builder.compile()

if __name__ == "__main__":

    result = graph.invoke({
        "question": "What Medications Are Documented?"
    })

    print("\n" + "=" * 60)
    print("LANGGRAPH TEST RESULT")
    print("=" * 60)

    print(result)

    print("\nLangGraph executed successfully!")