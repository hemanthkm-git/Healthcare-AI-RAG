
"""
Conservative extractive groundedness baseline.

This is not a clinically validated entailment model.
"""

import re

def normalize(text):

    text = text.casefold()

    text = re.sub(
        r"\[s\d+\]",
        "",
        text,
    )

    text = re.sub(r"\s+", " ", text)

    return text.strip(" .")

def review_result(reason, answer=""):

    return {
        "answer": "",
        "grounded": False,
        "groundedness_score": 0.0,
        "groundedness_reason": reason,
        "unsupported_claims": [answer] if answer else [],
        "requires_human_review": True,
        "review_status": "pending",
        "review_reason": reason,
        "workflow_status": "groundedness_failed",
    }

def validate_groundedness(state):

    answer = state.get("provisional_answer", "")

    citations = state.get("citations", [])

    if state.get("generation_status") != "completed":

        return review_result(
            "Answer generation is incomplete."
        )

    if not answer or not citations:

        return review_result(
            "Answer or supporting citations are missing.",
            answer,
        )

    if state.get("requires_human_review"):

        return review_result(
            "Existing human review requirement.",
            answer,
        )

    sources = {
        source["source_id"]: source
        for source in state.get("evidence_sources", [])
        if isinstance(source, dict)
        and "source_id" in source
    }

    verified_texts = []

    for citation in citations:

        source_id = citation.get("source_id")

        if source_id not in sources:

            return review_result(
                "Citation does not exist in retrieved evidence.",
                answer,
            )

        if citation.get("text") != sources[source_id].get("text"):

            return review_result(
                "Citation text does not match source evidence.",
                answer,
            )

        verified_texts.append(
            sources[source_id]["text"]
        )

    normalized_answer = normalize(answer)

    # Accept exact source sentences or extracts only.
    # Semantic paraphrases require additional validation.

    sentences = []

    for text in verified_texts:

        sentences.extend(
            re.split(
                r"(?<=[.!?])\s+|\n+",
                text,
            )
        )

    normalized_sentences = {
        normalize(sentence)
        for sentence in sentences
        if sentence.strip()
    }

    if normalized_answer not in normalized_sentences:

        return review_result(
            "Answer is not an exact supported source sentence.",
            answer,
        )

    return {
        "answer": answer,
        "grounded": True,
        "groundedness_score": 1.0,
        "groundedness_reason": (
            "Answer exactly matches a cited source sentence."
        ),
        "unsupported_claims": [],
        "workflow_status": "completed",
    }

def groundedness_node(state):

    return validate_groundedness(state)