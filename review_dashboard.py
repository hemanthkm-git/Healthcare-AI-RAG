
import streamlit as st

from app.agentic.review_store import (
    list_reviews,
    submit_review,
)

st.title("Clinical AI Human Review")

st.caption("Local synthetic-data review environment")

reviews = list_reviews()

st.metric(
    "Pending reviews",
    len(reviews),
)

if not reviews:

    st.info("No pending reviews.")

else:

    selected = st.selectbox(
        "Select review",
        reviews,
        format_func=lambda row: (
            row["question"]
            + " | "
            + row["review_id"][:8]
        ),
    )

    st.subheader("Clinical question")

    st.write(selected["question"])

    st.subheader("Proposed answer")

    st.write(
        selected["proposed_answer"]
        or "No proposed answer."
    )

    st.subheader("Retrieved evidence")

    st.code(
        selected["evidence_json"],
        language="json",
    )

    st.subheader("Review reason")

    st.write(selected["review_reason"])

    with st.form("review_form"):

        reviewer = st.text_input(
            "Reviewer name"
        )

        decision = st.radio(
            "Decision",
            [
                "approved",
                "corrected",
                "rejected",
            ],
        )

        corrected_answer = st.text_area(
            "Corrected answer"
        )

        feedback = st.text_area(
            "Clinical feedback"
        )

        submitted = st.form_submit_button(
            "Submit review"
        )

    if submitted:

        try:

            submit_review(
                selected["review_id"],
                reviewer,
                decision,
                feedback,
                corrected_answer,
            )

            st.rerun()

        except ValueError as error:

            st.error(str(error))