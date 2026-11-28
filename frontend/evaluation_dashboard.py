
import json
from pathlib import Path

import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent.parent

SUMMARY_FILE = (
    PROJECT_ROOT
    / "data"
    / "retrieval_benchmark_summary.json"
)

DETAIL_FILE = (
    PROJECT_ROOT
    / "data"
    / "retrieval_benchmark_results.json"
)


st.set_page_config(
    page_title="Clinical Retrieval Evaluation",
    layout="wide",
)

st.title("Clinical Retrieval Evaluation Dashboard")

st.caption(
    "FAISS vs Azure Vector, Keyword and Hybrid Search"
)


if not SUMMARY_FILE.exists():

    st.warning(
        "Run app.benchmark_retrieval first."
    )

    st.stop()


with open(
    SUMMARY_FILE,
    encoding="utf-8",
) as file:

    summaries = json.load(file)


df = pd.DataFrame(summaries)

st.subheader("Benchmark Summary")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True,
)

st.divider()

st.subheader("Retrieval Quality Metrics")

chart_data = df.set_index("configuration")

quality_columns = [
    "precision_at_k",
    "recall_at_k",
    "mrr",
    "hit_rate",
]

st.bar_chart(
    chart_data[quality_columns]
)

st.divider()

st.subheader("Average Retrieval Latency")

st.bar_chart(
    chart_data[["average_latency_seconds"]]
)

st.divider()

st.subheader("Detailed Test Case Analysis")

if DETAIL_FILE.exists():

    with open(
        DETAIL_FILE,
        encoding="utf-8",
    ) as file:

        details = json.load(file)

    selected = st.selectbox(
        "Retrieval Configuration",
        options=df["configuration"].tolist(),
    )

    filtered = [
        result
        for result in details
        if result["configuration"] == selected
    ]

    for result in filtered:

        with st.expander(
            f"{result['test_id']} - "
            f"{result['question']}"
        ):

            st.write(
                "Answerable:",
                result["answerable"],
            )

            st.write(
                "Latency:",
                result["latency_seconds"],
            )

            st.write(
                "Recall:",
                result["recall_at_k"],
            )

            st.write(
                "Precision:",
                result["precision_at_k"],
            )

            st.json(
                result["retrieved_chunks"]
            )


st.download_button(
    label="Download Benchmark Summary CSV",
    data=df.to_csv(index=False),
    file_name="retrieval_benchmark_summary.csv",
    mime="text/csv",
)

st.caption(
    "Results are based on a small synthetic dataset "
    "and do not establish clinical production readiness."
)
