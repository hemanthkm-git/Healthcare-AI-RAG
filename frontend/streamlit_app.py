
import requests
import streamlit as st


API_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="Healthcare AI RAG",
    page_icon="🏥",
    layout="wide",
)


st.title("Healthcare AI RAG")
st.caption(
    "Multi-provider clinical document intelligence assistant"
)

st.info(
    "Portfolio demonstration using synthetic clinical data. "
    "Not intended for clinical decision-making."
)


if "result" not in st.session_state:
    st.session_state.result = None


with st.sidebar:

    st.header("Pipeline Configuration")

    retrieval_provider = st.selectbox(
        "Retrieval Provider",
        options=["faiss", "azure"],
        format_func=lambda value: {
            "faiss": "Local FAISS",
            "azure": "Azure AI Search",
        }[value],
    )

    if retrieval_provider == "azure":

        search_mode = st.radio(
            "Search Mode",
            options=["vector", "keyword", "hybrid"],
            index=2,
        )

    else:

        search_mode = "vector"

        st.caption("FAISS uses local vector search.")

    llm_provider = st.selectbox(
        "Generation Provider",
        options=["ollama", "azure"],
        format_func=lambda value: {
            "ollama": "Ollama - Llama 3.2 3B",
            "azure": "Azure OpenAI",
        }[value],
    )

    top_k = st.slider(
        "Top K Retrieved Chunks",
        min_value=1,
        max_value=10,
        value=3,
    )

    st.divider()

    st.subheader("Backend Status")

    try:

        health = requests.get(
            f"{API_URL}/health",
            timeout=5,
        )

        if health.ok:

            st.success("API Connected")

        else:

            st.error("API unavailable")

    except requests.RequestException:

        st.error("FastAPI is not running.")

    st.divider()

    st.caption("Selected Pipeline")

    st.write(
        f"{retrieval_provider.upper()} "
        f"→ {search_mode.upper()} "
        f"→ {llm_provider.upper()}"
    )


question = st.text_area(
    "Enter your clinical question",
    placeholder=(
        "Example: What medications are documented?"
    ),
    height=100,
)


col1, col2 = st.columns([1, 1])

with col1:

    ask_button = st.button(
        "Generate Answer",
        type="primary",
        use_container_width=True,
    )

with col2:

    clear_button = st.button(
        "Clear Results",
        use_container_width=True,
    )


if clear_button:

    st.session_state.result = None


if ask_button:

    st.session_state.result = None

    if not question.strip():

        st.warning("Please enter a clinical question.")

    else:

        payload = {
            "question": question.strip(),
            "top_k": top_k,
            "retrieval_provider": retrieval_provider,
            "search_mode": search_mode,
            "llm_provider": llm_provider,
        }

        with st.spinner(
            "Retrieving evidence and generating answer..."
        ):

            try:

                response = requests.post(
                    f"{API_URL}/ask",
                    json=payload,
                    timeout=180,
                )

                if response.ok:

                    st.session_state.result = (
                        response.json()
                    )

                else:

                    st.error(
                        f"API request failed: "
                        f"{response.status_code}"
                    )

                    st.write(response.text)

            except requests.RequestException as error:

                st.error(
                    f"Connection error: "
                    f"{type(error).__name__}"
                )


result = st.session_state.result


if result:

    st.divider()

    st.subheader("Clinical Answer")

    st.caption(
        f"Question: {result['question']}"
    )

    st.write(result["answer"])

    st.divider()

    st.subheader("Pipeline Performance")

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Retrieved Chunks",
        result["retrieved_chunks"],
    )

    m2.metric(
        "Retrieval Latency",
        f"{result['retrieval_latency_seconds']:.2f}s",
    )

    m3.metric(
        "Generation Latency",
        f"{result['generation_latency_seconds']:.2f}s",
    )

    m4.metric(
        "Total Latency",
        f"{result['total_latency_seconds']:.2f}s",
    )

    t1, t2, t3 = st.columns(3)

    input_tokens = result.get("input_tokens")
    output_tokens = result.get("output_tokens")

    t1.metric(
        "Input Tokens",
        input_tokens
        if input_tokens is not None else "N/A",
    )

    t2.metric(
        "Output Tokens",
        output_tokens
        if output_tokens is not None else "N/A",
    )

    total_tokens = (
        input_tokens + output_tokens
        if input_tokens is not None
        and output_tokens is not None
        else "N/A"
    )

    t3.metric(
        "Total Generation Tokens",
        total_tokens,
    )

    st.caption(
        f"Retrieval: {result['retrieval_provider']} | "
        f"Search: {result['search_mode']} | "
        f"Model: {result['model']}"
    )

    st.divider()

    st.subheader("Retrieved Clinical Evidence")

    for rank, source in enumerate(
        result["sources"],
        start=1,
    ):

        with st.expander(
            f"Evidence {rank} | "
            f"{source['document']} | "
            f"Page {source['page_number']}"
        ):

            st.write(
                "Chunk ID:",
                source["chunk_id"],
            )

            if source.get("score") is not None:

                st.write(
                    "Search Score:",
                    round(source["score"], 4),
                )

            if source.get("distance") is not None:

                st.write(
                    "FAISS Distance:",
                    round(source["distance"], 4),
                )

            st.write(source["text"])

    st.caption(
        "Retrieved evidence is not automatically "
        "verified as supporting every generated claim."
    )

    st.divider()

    with st.expander("View Raw API Response"):

        st.json(result)
