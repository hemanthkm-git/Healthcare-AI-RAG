
import json

from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Clinical RAG Monitoring",
    layout="wide",
)

st.title("Clinical RAG Monitoring")

path = Path("logs/agentic_runs.jsonl")

if not path.exists():

    st.info("Execute clinical workflows first.")

    st.stop()

records = [
    json.loads(line)
    for line in path.read_text(
        encoding="utf-8"
    ).splitlines()
    if line.strip()
]

df = pd.DataFrame(records)

if df.empty:

    st.info("No workflow records available.")

    st.stop()

completed = (
    df["workflow_status"] == "completed"
).mean() * 100

review_rate = (
    df["workflow_status"]
    == "human_review_required"
).mean() * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total runs", len(df))

col2.metric(
    "Completion rate",
    f"{completed:.1f}%",
)

col3.metric(
    "Human review rate",
    f"{review_rate:.1f}%",
)

col4.metric(
    "P95 latency",
    f"{df['latency_seconds'].quantile(.95):.2f}s",
)

st.subheader("Workflow outcomes")

st.bar_chart(
    df["workflow_status"].value_counts()
)

st.subheader("Retrieval calls")

st.bar_chart(
    df["retrieval_calls"].value_counts()
)

st.subheader("Latency")

st.line_chart(
    df["latency_seconds"]
)

st.subheader("Workflow records")

st.dataframe(df)