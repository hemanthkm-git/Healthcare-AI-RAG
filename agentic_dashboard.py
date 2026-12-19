
import streamlit as st
import requests

st.set_page_config(
    page_title="Healthcare Agentic RAG",
    layout="wide",
)

st.title("Healthcare Agentic RAG")

st.caption(
    "Synthetic clinical data — educational prototype"
)

with st.sidebar:

    st.header("Configuration")

    provider = st.selectbox(
        "LLM provider",
        ["ollama", "azure"],
    )

    top_k = st.slider(
        "Top-K",
        1,
        10,
        5,
    )

    retries = st.slider(
        "Maximum retries",
        0,
        2,
        2,
    )

question = st.text_area(
    "Clinical question",
    "What is the documented HbA1c value?",
)

if st.button("Run clinical workflow"):

    payload = {
        "question": question,
        "retrieval_provider": "faiss",
        "llm_provider": provider,
        "search_mode": "vector",
        "top_k": top_k,
        "max_retries": retries,
    }

    try:

        with st.spinner("Executing clinical workflow..."):

            response = requests.post(
                "http://127.0.0.1:8000/agentic/ask",
                json=payload,
                timeout=300,
            )

            response.raise_for_status()

            result = response.json()

        status = result["workflow_status"]

        if status == "completed":

            st.success(result["answer"])

        elif status == "human_review_required":

            st.warning(
                "Human verification is required."
            )

            st.write(
                "Review ID:",
                result.get("review_id"),
            )

        else:

            st.info(
                "The system could not establish "
                "a reliable answer."
            )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Retrieval calls",
            result.get("retrieval_call_count") or 0,
        )

        col2.metric(
            "Retries",
            result.get("retry_count") or 0,
        )

        col3.metric(
            "Latency",
            f"{result.get('latency_seconds') or 0:.2f}s",
        )

        st.subheader("Evidence grade")

        st.write(result.get("evidence_grade"))

        st.subheader("Supporting citations")

        for citation in result.get("citations", []):

            with st.expander(
                citation.get("source_id", "Source")
            ):

                st.write(citation.get("text"))

                st.json(citation.get("metadata", {}))

        with st.expander("Workflow details"):

            st.json(result)

    except requests.RequestException:

        st.error(
            "Unable to connect to the clinical API."
        )