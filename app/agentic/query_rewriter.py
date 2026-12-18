
"""
Healthcare-AI-RAG
Phase 10 - Stage 2 - Step 20

Deterministic Clinical Query Rewriter

Responsibilities:
- Preserve the original clinical question.
- Expand recognized clinical terminology.
- Target missing clinical attributes.
- Prevent duplicate retrieval queries.
- Maintain query history.
- Respect the existing retry budget.

No external API calls.
Synthetic clinical data only.
"""

import re

from app.agentic.state import ClinicalRAGState

# =============================================
# Clinical terminology dictionary
# =============================================

CLINICAL_SYNONYMS = {
    "hba1c": [
        "hemoglobin A1c",
        "glycated hemoglobin",
        "A1c",
    ],
    "creatinine": [
        "serum creatinine",
        "creatinine laboratory result",
    ],
    "glucose": [
        "blood glucose",
        "serum glucose",
        "blood sugar",
    ],
    "ldl": [
        "LDL cholesterol",
        "low-density lipoprotein",
    ],
    "hdl": [
        "HDL cholesterol",
        "high-density lipoprotein",
    ],
    "triglycerides": [
        "triglyceride level",
        "lipid panel",
    ],
    "potassium": [
        "serum potassium",
        "potassium laboratory result",
    ],
    "sodium": [
        "serum sodium",
        "sodium laboratory result",
    ],
    "metformin": [
        "metformin medication",
        "metformin prescription",
    ],
    "lisinopril": [
        "lisinopril medication",
        "lisinopril prescription",
    ],
    "atorvastatin": [
        "atorvastatin medication",
        "atorvastatin prescription",
    ],
    "amlodipine": [
        "amlodipine medication",
        "amlodipine prescription",
    ],
    "losartan": [
        "losartan medication",
        "losartan prescription",
    ],
    "aspirin": [
        "aspirin medication",
        "aspirin prescription",
    ],
    "levothyroxine": [
        "levothyroxine medication",
        "levothyroxine prescription",
    ],
    "omeprazole": [
        "omeprazole medication",
        "omeprazole prescription",
    ],
    "insulin": [
        "insulin medication",
        "insulin prescription",
    ],
}

ATTRIBUTE_EXPANSIONS = {
    "dose": [
        "dosage",
        "medication strength",
    ],
    "dosage": [
        "dose",
        "medication strength",
    ],
    "frequency": [
        "administration schedule",
        "dosing frequency",
    ],
    "how often": [
        "administration schedule",
        "dosing frequency",
    ],
    "route": [
        "route of administration",
    ],
    "value": [
        "documented result",
        "measured value",
    ],
    "level": [
        "laboratory result",
        "measured value",
    ],
    "unit": [
        "measurement unit",
    ],
}

MAX_QUERY_LENGTH = 600
MAX_ADDITIONAL_TERMS = 8
HARD_MAX_RETRIES = 2

def normalize_query(query: str) -> str:
    """
    Normalize a query for duplicate detection.

    Preserve punctuation and numeric values.
    """

    return re.sub(
        r"\s+",
        " ",
        query.strip().casefold(),
    )

def contains_term(text: str, term: str) -> bool:
    """Match complete clinical words or phrases."""

    pattern = (
        rf"(?<!\w){re.escape(term)}(?!\w)"
    )

    return bool(
        re.search(
            pattern,
            text,
            flags=re.IGNORECASE,
        )
    )

def unique_terms(terms: list[str]) -> list[str]:
    """Remove duplicate terms while preserving order."""

    seen = set()
    result = []

    for term in terms:

        if not isinstance(term, str):
            continue

        term = term.strip()

        normalized = normalize_query(term)

        if normalized and normalized not in seen:

            seen.add(normalized)
            result.append(term)

    return result

def identify_clinical_concepts(
    question: str,
) -> list[str]:
    """Identify supported clinical concepts."""

    concepts = []

    for concept, synonyms in CLINICAL_SYNONYMS.items():

        aliases = [concept] + synonyms

        if any(
            contains_term(question, alias)
            for alias in aliases
        ):
            concepts.append(concept)

    return concepts

def expand_clinical_terms(
    concepts: list[str],
) -> list[str]:
    """Return recognized clinical synonyms."""

    expansions = []

    for concept in concepts:

        expansions.append(concept)

        expansions.extend(
            CLINICAL_SYNONYMS.get(
                concept,
                [],
            )
        )

    return unique_terms(expansions)

def expand_attributes(text: str) -> list[str]:
    """Identify requested clinical attributes."""

    expansions = []

    for attribute, synonyms in (
        ATTRIBUTE_EXPANSIONS.items()
    ):

        if contains_term(text, attribute):

            expansions.append(attribute)
            expansions.extend(synonyms)

    return unique_terms(expansions)

def build_candidate(
    original_question: str,
    terms: list[str],
) -> str:
    """
    Construct a retrieval query.

    Preserve the original question exactly.
    Append only controlled search terms.
    """

    candidate = original_question.strip()

    added = 0

    for term in unique_terms(terms):

        if contains_term(candidate, term):
            continue

        proposed = f"{candidate} | {term}"

        if len(proposed) > MAX_QUERY_LENGTH:
            continue

        candidate = proposed
        added += 1

        if added >= MAX_ADDITIONAL_TERMS:
            break

    return candidate

def failure_result(
    reason: str,
    history: list[str],
) -> dict:
    """Return a safe unsuccessful rewrite result."""

    return {
        "rewritten_query": "",
        "query_history": history,
        "rewrite_reason": reason,
        "workflow_status": "query_rewrite_failed",
    }

def rewrite_clinical_query(
    state: ClinicalRAGState,
) -> dict:
    """
    Create a new retrieval query from agent state.

    This function:
    - Does not mutate the input state.
    - Does not execute retrieval.
    - Does not increment retry_count.
    """

    question = state.get("question", "")

    current_query = state.get(
        "retrieval_query",
        "",
    )

    raw_history = state.get(
        "query_history",
        [],
    )

    if not isinstance(raw_history, list):

        return failure_result(
            "Invalid query history.",
            [],
        )

    if not all(
        isinstance(item, str)
        for item in raw_history
    ):

        return failure_result(
            "Invalid query history entries.",
            [],
        )

    history = unique_terms(raw_history)

    if not isinstance(question, str):

        return failure_result(
            "Invalid original question.",
            history,
        )

    question = question.strip()

    if not question:

        return failure_result(
            "Original clinical question is empty.",
            history,
        )

    if len(question) > MAX_QUERY_LENGTH:

        return failure_result(
            "Original question exceeds query length limit.",
            history,
        )

    if not isinstance(current_query, str):

        return failure_result(
            "Invalid current retrieval query.",
            history,
        )

    current_query = (
        current_query.strip() or question
    )

    history = unique_terms(
        history + [current_query]
    )

    # -----------------------------------------
    # Safety and retry validation
    # -----------------------------------------

    grade = state.get("evidence_grade")

    if (
        grade not in ("partial", "insufficient")
        or state.get("evidence_sufficient") is not False
        or state.get("requires_human_review") is not False
        or state.get("evidence_conflicts")
        or state.get("review_status") != "not_required"
    ):

        return failure_result(
            "Evidence state does not permit rewriting.",
            history,
        )

    retry_count = state.get("retry_count", 0)
    max_retries = state.get("max_retries", 2)

    if (
        type(retry_count) is not int
        or type(max_retries) is not int
        or retry_count < 0
        or max_retries < 0
        or max_retries > HARD_MAX_RETRIES
        or retry_count >= max_retries
    ):

        return failure_result(
            "No valid retrieval retry budget remains.",
            history,
        )

    # -----------------------------------------
    # Identify concepts and attributes
    # -----------------------------------------

    concepts = identify_clinical_concepts(
        question
    )

    if len(concepts) != 1:

        return failure_result(
            "Query is outside the supported "
            "single-concept rewriting scope.",
            history,
        )

    clinical_terms = expand_clinical_terms(
        concepts
    )

    question_attributes = expand_attributes(
        question
    )

    missing_information = state.get(
        "missing_information",
        [],
    )

    if (
        not isinstance(missing_information, list)
        or not all(
            isinstance(item, str)
            for item in missing_information
        )
    ):

        return failure_result(
            "Invalid missing-information state.",
            history,
        )

    # Use only known attribute expansions.
    # Do not copy arbitrary retrieved instructions.
    missing_attributes = []

    for item in missing_information:

        missing_attributes.extend(
            expand_attributes(item)
        )

    missing_attributes = unique_terms(
        missing_attributes
    )

    # -----------------------------------------
    # Construct alternative query candidates
    # -----------------------------------------

    candidate_term_sets = [
        missing_attributes
        + clinical_terms
        + question_attributes,

        clinical_terms,

        missing_attributes
        + question_attributes,

        clinical_terms
        + question_attributes,
    ]

    seen_queries = {
        normalize_query(item)
        for item in history + [question]
    }

    selected_query = ""

    for terms in candidate_term_sets:

        candidate = build_candidate(
            question,
            terms,
        )

        if (
            normalize_query(candidate)
            not in seen_queries
        ):

            selected_query = candidate
            break

    if not selected_query:

        return failure_result(
            "No new distinct retrieval query "
            "could be constructed.",
            history,
        )

    # The new query is recorded as attempted
    # only when retrieval actually executes
    # in Step 21.

    return {
        "rewritten_query": selected_query,
        "query_history": history,
        "rewrite_reason": (
            "Expanded recognized clinical terminology "
            "and targeted missing clinical attributes "
            "while preserving the original question."
        ),
        "workflow_status": "query_rewritten",
    }

def rewrite_query_node(
    state: ClinicalRAGState,
) -> dict:
    """
    LangGraph wrapper for query rewriting.

    The actual retrieval loop will be
    connected in Step 21.
    """

    result = rewrite_clinical_query(state)

    # Remove any stale answer from an earlier stage.
    result.update({
        "answer": "",
        "citations": [],
        "grounded": False,
        "groundedness_score": 0.0,
    })

    if not result["rewritten_query"]:

        result.update({
            "next_action": "abstain",
            "routing_reason": result["rewrite_reason"],
        })

    return result