
"""
Clinical answer generation.

Provider-independent implementation.
"""

import json
import time

from app.agentic.clinical_prompts import (
    build_clinical_prompt,
)

MAX_CONTEXT_CHARACTERS = 12000

def extract_text(chunk):

    if isinstance(chunk, str):
        return chunk

    if isinstance(chunk, dict):

        for key in (
            "text",
            "content",
            "page_content",
            "chunk_text",
        ):

            value = chunk.get(key)

            if isinstance(value, str) and value.strip():
                return value

    value = getattr(chunk, "page_content", "")

    return value if isinstance(value, str) else ""

def extract_metadata(chunk):

    if isinstance(chunk, dict):
        metadata = chunk.get("metadata", {})

    else:
        metadata = getattr(chunk, "metadata", {})

    if not isinstance(metadata, dict):
        return {}

    allowed = (
        "source",
        "page",
        "chunk_id",
        "patient_id",
        "document_id",
    )

    return {
        key: metadata[key]
        for key in allowed
        if key in metadata
        and isinstance(
            metadata[key],
            (str, int, float, bool),
        )
    }

def build_sources(chunks, context=""):

    sources = []
    total_characters = 0

    if not chunks and context:
        chunks = [context]

    for chunk in chunks:

        text = extract_text(chunk).strip()

        if not text:
            continue

        if (
            total_characters + len(text)
            > MAX_CONTEXT_CHARACTERS
        ):
            continue

        source = {
            "source_id": f"S{len(sources) + 1}",
            "text": text,
            "metadata": extract_metadata(chunk),
        }

        sources.append(source)

        total_characters += len(text)

    return sources

def generation_failure(reason, calls=0, latency=0.0):

    return {
        "answer": "",
        "provisional_answer": "",
        "citations": [],
        "generation_status": "failed",
        "generation_error": reason,
        "generation_latency_seconds": latency,
        "llm_call_count": calls,
        "grounded": False,
        "workflow_status": "generation_failed",
    }

def parse_model_output(raw_output, sources):

    if not isinstance(raw_output, str):
        raise ValueError("Model output must be text.")

    payload = json.loads(raw_output)

    if not isinstance(payload, dict):
        raise ValueError("Expected a JSON object.")

    status = payload.get("status")
    answer = payload.get("answer", "")
    source_ids = payload.get("source_ids", [])

    if status not in (
        "answered",
        "insufficient",
        "contradictory",
    ):
        raise ValueError("Invalid generation status.")

    if not isinstance(answer, str):
        raise ValueError("Invalid answer format.")

    if not isinstance(source_ids, list):
        raise ValueError("Invalid citation format.")

    if not all(
        isinstance(item, str)
        for item in source_ids
    ):
        raise ValueError("Invalid source ID.")

    valid_ids = {
        source["source_id"]
        for source in sources
    }

    if not set(source_ids).issubset(valid_ids):
        raise ValueError("Unknown citation source.")

    if status == "answered":

        if not answer.strip() or not source_ids:
            raise ValueError(
                "Answer requires supporting citations."
            )

    return {
        "status": status,
        "answer": answer.strip(),
        "source_ids": list(dict.fromkeys(source_ids)),
    }

def create_answer_generation_node(generate_function):

    def generate_answer_node(state):

        previous_calls = state.get("llm_call_count", 0)

        if (
            state.get("evidence_grade") != "sufficient"
            or state.get("evidence_sufficient") is not True
            or state.get("requires_human_review")
            or state.get("evidence_conflicts")
            or state.get("review_status", "not_required")
            != "not_required"
        ):

            return generation_failure(
                "Evidence is not eligible for generation.",
                previous_calls,
            )

        sources = build_sources(
            state.get("retrieved_chunks", []),
            state.get("context", ""),
        )

        if not sources:

            return generation_failure(
                "No usable clinical evidence.",
                previous_calls,
            )

        question = state.get("question", "")

        if not isinstance(question, str) or not question.strip():

            return generation_failure(
                "Invalid clinical question.",
                previous_calls,
            )

        prompt = build_clinical_prompt(
            question,
            sources,
        )

        start = time.perf_counter()

        calls = previous_calls + 1

        try:

            response = generate_function(
                prompt,
                state.get("llm_provider", "ollama"),
            )

            latency = time.perf_counter() - start

            if isinstance(response, str):

                raw_output = response
                input_tokens = 0
                output_tokens = 0

            elif isinstance(response, dict):

                raw_output = response["text"]

                input_tokens = response.get(
                    "input_tokens",
                    0,
                )

                output_tokens = response.get(
                    "output_tokens",
                    0,
                )

            else:
                raise ValueError("Invalid provider response.")

            parsed = parse_model_output(
                raw_output,
                sources,
            )

            if parsed["status"] == "contradictory":

                return {
                    "answer": "",
                    "provisional_answer": "",
                    "citations": [],
                    "generation_status": "contradictory",
                    "requires_human_review": True,
                    "review_status": "pending",
                    "review_reason": (
                        "Generation detected possible conflict."
                    ),
                    "llm_call_count": calls,
                    "generation_latency_seconds": latency,
                    "workflow_status": "human_review_required",
                }

            if parsed["status"] == "insufficient":

                return generation_failure(
                    "Model reported insufficient evidence.",
                    calls,
                    latency,
                )

            citations = [
                source
                for source in sources
                if source["source_id"]
                in parsed["source_ids"]
            ]

            return {
                "answer": "",
                "provisional_answer": parsed["answer"],
                "evidence_sources": sources,
                "citations": citations,
                "generation_status": "completed",
                "generation_error": "",
                "generation_latency_seconds": latency,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "llm_call_count": calls,
                "grounded": False,
                "workflow_status": "answer_generated",
            }

        except Exception:

            return generation_failure(
                "Answer generation or validation failed.",
                calls,
                time.perf_counter() - start,
            )

    return generate_answer_node