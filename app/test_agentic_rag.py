
from app.agentic.graph import clinical_graph

def main():

    questions = [

        "What diagnoses are documented?",

        "What medications are documented?",

        "What is the patient's blood pressure reading?",

        "When is the next follow-up?",

        "What is the patient's medical history?",

        "What is the documented treatment plan?",

        "Summarize the clinical note.",
    ]

    for question in questions:

        print("\n" + "=" * 60)
        print("AGENTIC CLINICAL RAG TEST")
        print("=" * 60)

        result = clinical_graph.invoke({

            "question": question,

            "retrieval_provider": "faiss",

            "llm_provider": "azure",

            "top_k": 3,

            "max_retries": 2,
        })

        print("\nQuestion:", result["question"])

        print(
            "Question type:",
            result["question_type"],
        )

        print(
            "Search mode:",
            result["search_mode"],
        )

        print(
            "Retrieved chunks:",
            len(result["retrieved_chunks"]),
        )

        print(
            "Retrieval latency:",
            result["retrieval_latency_seconds"],
            "seconds",
        )

        print(
            "Workflow status:",
            result["workflow_status"],
        )

        print("\nExecution trace:")

        for step in result["execution_trace"]:

            print("-", step)

        print("\nRetrieved clinical context:")

        print(result["context"])

if __name__ == "__main__":

    main()