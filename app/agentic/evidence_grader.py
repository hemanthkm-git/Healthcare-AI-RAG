
"""
Healthcare-AI-RAG
Phase 10 - Stage 2 - Step 18

Deterministic Clinical Evidence Grader

Purpose:
- Check whether retrieved evidence supports a question.
- Identify missing clinical attributes.
- Flag possible conflicting clinical values.
- Return structured evidence grading results.

Limitations:
- Supports a limited set of clinical concepts.
- Uses rule-based matching, not clinical reasoning.
- Does not resolve temporal or patient identity conflicts.
- Intended for synthetic clinical data and evaluation.

Azure API calls: 0
LLM calls: 0
"""

import re
from typing import Any


LAB_PATTERNS = {
    "hba1c": (
        r"\b(?:hba1c|a1c|hemoglobin a1c|"
        r"glycated hemoglobin)\b"
    ),
    "creatinine": (
        r"\b(?:serum creatinine|creatinine)\b"
    ),
    "glucose": (
        r"\b(?:blood glucose|serum glucose|glucose)\b"
    ),
    "ldl": (
        r"\b(?:ldl cholesterol|ldl)\b"
    ),
    "hdl": (
        r"\b(?:hdl cholesterol|hdl)\b"
    ),
    "triglycerides": r"\btriglycerides\b",
    "potassium": r"\bpotassium\b",
    "sodium": r"\bsodium\b",
}


MEDICATIONS = [
    "metformin",
    "lisinopril",
    "atorvastatin",
    "amlodipine",
    "losartan",
    "aspirin",
    "levothyroxine",
    "omeprazole",
    "insulin",
]


DOSE_PATTERN = (
    r"(?P<value>\d+(?:\.\d+)?)"
    r"\s*(?P<unit>mcg|mg|g|units?)\b"
)


FREQUENCY_PATTERN = (
    r"\b(?:"
    r"once daily|twice daily|"
    r"three times daily|"
    r"four times daily|"
    r"every morning|every evening|"
    r"daily|nightly|weekly|"
    r"bid|tid|qid|qd|"
    r"every \d+ hours?"
    r")\b"
)


UNCERTAIN_PATTERN = (
    r"\b(?:"
    r"not documented|not available|"
    r"not measured|unknown|pending|"
    r"denies|discontinued|stopped|"
    r"held|consider|planned|"
    r"previously|historical|"
    r"if needed|target|goal"
    r")\b"
)


def normalize_text(text: str) -> str:
    """Normalize whitespace and capitalization."""

    return re.sub(
        r"\s+",
        " ",
        str(text),
    ).strip().lower()


def split_sentences(text: str) -> list[str]:
    """
    Split clinical text into simple evidence segments.

    Preserve decimal values such as 7.8 and 1.2.
    """

    return [
        segment.strip()
        for segment in re.split(
            r"(?<=[.!?])\s+|[\r\n;]+",
            text,
        )
        if segment.strip()
    ]


def extract_chunk_text(chunk: Any) -> str:
    """
    Support common retrieval result formats:
    - Plain text
    - Dictionaries
    - LangChain Document objects
    """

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

        return ""

    value = getattr(chunk, "page_content", "")

    if isinstance(value, str):
        return value

    return ""


def normalize_dose(value: str, unit: str) -> str:
    """
    Normalize mass-based medication doses to mg.

    Example:
        0.5 g = 500 mg
    """

    number = float(value)

    if unit == "g":
        number *= 1000
        unit = "mg"

    elif unit == "mcg":
        number /= 1000
        unit = "mg"

    elif unit in ("unit", "units"):
        unit = "units"

    return f"{number:g} {unit}"


def normalize_frequency(value: str) -> str:

    aliases = {
        "bid": "twice daily",
        "tid": "three times daily",
        "qid": "four times daily",
        "qd": "once daily",
        "daily": "once daily",
    }

    return aliases.get(value, value)


def build_result(
    grade: str,
    reason: str,
    relevant_count: int = 0,
    missing: list[str] | None = None,
    conflicts: list[str] | None = None,
) -> dict:
    """Create a consistent evidence grading result."""

    scores = {
        "not_evaluated": 0.0,
        "sufficient": 1.0,
        "partial": 0.5,
        "insufficient": 0.0,
        "contradictory": 0.0,
    }

    return {
        "evidence_grade": grade,
        "evidence_score": scores[grade],
        "evidence_sufficient": grade == "sufficient",
        "evidence_reason": reason,
        "relevant_chunk_count": relevant_count,
        "missing_information": missing or [],
        "evidence_conflicts": conflicts or [],
        "requires_human_review": (
            grade == "contradictory"
        ),
        "review_reason": (
            reason if grade == "contradictory" else ""
        ),
        "review_status": (
            "pending"
            if grade == "contradictory"
            else "not_required"
        ),
    }


def grade_lab_evidence(
    lab_name: str,
    lab_pattern: str,
    texts: list[str],
) -> dict:
    """Evaluate evidence for a laboratory value."""

    values = set()
    relevant_count = 0

    value_pattern = (
        lab_pattern
        + r"\s*(?:level|result|value)?"
        + r"\s*(?:is|was|of|:|=)?"
        + r"\s*(?P<value>\d+(?:\.\d+)?)"
        + r"\s*(?P<unit>%|mg/dl|mmol/l|meq/l|"
        + r"umol/l|µmol/l)"
    )

    for text in texts:

        normalized = normalize_text(text)

        if not re.search(lab_pattern, normalized):
            continue

        relevant_count += 1

        for segment in split_sentences(text):

            segment = normalize_text(segment)

            if re.search(UNCERTAIN_PATTERN, segment):
                continue

            for match in re.finditer(
                value_pattern,
                segment,
            ):

                number = float(match.group("value"))
                unit = match.group("unit")

                values.add(f"{number:g} {unit}")

    if len(values) > 1:

        return build_result(
            grade="contradictory",
            reason=(
                f"Multiple distinct {lab_name} values "
                "were detected. Dates, units and clinical "
                "context require verification."
            ),
            relevant_count=relevant_count,
            conflicts=sorted(values),
        )

    if len(values) == 1:

        return build_result(
            grade="sufficient",
            reason=(
                f"An explicit {lab_name} value "
                "with a unit was detected."
            ),
            relevant_count=relevant_count,
        )

    if relevant_count:

        return build_result(
            grade="partial",
            reason=(
                f"{lab_name} is mentioned, but an "
                "explicit supported value was not detected."
            ),
            relevant_count=relevant_count,
            missing=[f"{lab_name} value and unit"],
        )

    return build_result(
        grade="insufficient",
        reason=f"No relevant {lab_name} evidence detected.",
        missing=[f"{lab_name} value"],
    )


def grade_medication_evidence(
    question: str,
    medication: str,
    texts: list[str],
) -> dict:
    """Evaluate medication dose and frequency evidence."""

    medication_pattern = (
        rf"\b{re.escape(medication)}\b"
    )

    requires_frequency = bool(
        re.search(
            r"\b(?:frequency|how often|schedule|"
            r"regimen|how many times)\b",
            question,
        )
    )

    requires_dose = (
        not requires_frequency
        or bool(
            re.search(
                r"\b(?:dose|dosage|strength|how much)\b",
                question,
            )
        )
    )

    dose_pattern = (
        medication_pattern
        + r"\s*(?:dose|dosage|strength)?"
        + r"\s*(?:is|of|:|=)?\s*"
        + DOSE_PATTERN
    )

    doses = set()
    frequencies = set()
    complete_regimens = set()
    relevant_count = 0

    for text in texts:

        if not re.search(
            medication_pattern,
            normalize_text(text),
        ):
            continue

        relevant_count += 1

        for segment in split_sentences(text):

            segment = normalize_text(segment)

            if not re.search(
                medication_pattern,
                segment,
            ):
                continue

            if re.search(UNCERTAIN_PATTERN, segment):
                continue

            # Avoid attaching another medication's
            # frequency or dose to the target medication.
            other_medications = [
                name for name in MEDICATIONS
                if name != medication
                and re.search(
                    rf"\b{re.escape(name)}\b",
                    segment,
                )
            ]

            if other_medications:
                continue

            dose_matches = list(
                re.finditer(dose_pattern, segment)
            )

            frequency_matches = {
                normalize_frequency(match.group())
                for match in re.finditer(
                    FREQUENCY_PATTERN,
                    segment,
                )
            }

            frequencies.update(frequency_matches)

            for match in dose_matches:

                dose = normalize_dose(
                    match.group("value"),
                    match.group("unit"),
                )

                doses.add(dose)

                if len(frequency_matches) == 1:

                    frequency = next(
                        iter(frequency_matches)
                    )

                    complete_regimens.add(
                        (dose, frequency)
                    )

    conflicts = []

    if len(doses) > 1:

        conflicts.extend(
            f"{medication}: {dose}"
            for dose in sorted(doses)
        )

    if len(frequencies) > 1:

        conflicts.extend(
            f"{medication}: {frequency}"
            for frequency in sorted(frequencies)
        )

    if conflicts:

        return build_result(
            grade="contradictory",
            reason=(
                "Potential medication regimen conflict. "
                "Human verification is required."
            ),
            relevant_count=relevant_count,
            conflicts=conflicts,
        )

    if not relevant_count:

        return build_result(
            grade="insufficient",
            reason=(
                f"No evidence mentioning {medication} "
                "was detected."
            ),
            missing=[medication],
        )

    missing = []

    if requires_dose and not doses:
        missing.append(f"{medication} dose")

    if requires_frequency and not frequencies:
        missing.append(f"{medication} frequency")

    if (
        requires_dose
        and requires_frequency
        and not complete_regimens
        and not missing
    ):
        missing.append(
            "Dose and frequency linked in the same evidence"
        )

    if missing:

        return build_result(
            grade="partial",
            reason=(
                "Medication is mentioned, but required "
                "regimen attributes are incomplete."
            ),
            relevant_count=relevant_count,
            missing=missing,
        )

    return build_result(
        grade="sufficient",
        reason=(
            f"Requested {medication} regimen "
            "attributes were detected."
        ),
        relevant_count=relevant_count,
    )


def grade_evidence(
    question: str,
    retrieved_chunks: list[Any] | None = None,
    context: str = "",
) -> dict:
    """
    Main evidence grading entry point.

    This function is independent of LangGraph,
    FAISS, Azure AI Search and LLM providers.
    """

    question = normalize_text(question or "")

    if not question:

        return build_result(
            grade="insufficient",
            reason="No clinical question was provided.",
            missing=["Clinical question"],
        )

    texts = [
        extract_chunk_text(chunk)
        for chunk in (retrieved_chunks or [])
    ]

    texts = [
        text for text in texts
        if text.strip()
    ]

    # Use assembled context only when chunk text
    # is unavailable.
    if not texts and isinstance(context, str):

        if context.strip():
            texts = [context]

    # Remove duplicate evidence text.
    texts = list(dict.fromkeys(texts))

    if not texts:

        return build_result(
            grade="insufficient",
            reason="No retrieved clinical evidence.",
            missing=["Clinical evidence"],
        )

    matched_labs = [
        (name, pattern)
        for name, pattern in LAB_PATTERNS.items()
        if re.search(pattern, question)
    ]

    matched_medications = [
        medication
        for medication in MEDICATIONS
        if re.search(
            rf"\b{re.escape(medication)}\b",
            question,
        )
    ]

    concept_count = (
        len(matched_labs)
        + len(matched_medications)
    )

    if concept_count > 1:

        return build_result(
            grade="insufficient",
            reason=(
                "Multi-concept questions are not "
                "supported by the current baseline."
            ),
            missing=["Multi-concept evidence assessment"],
        )

    if matched_labs:

        if re.search(
            r"\b(?:trend|change|compare|normal|"
            r"interpret|why|when|date|target|goal|"
            r"previous|prior|baseline|latest|"
            r"most recent|current)\b",
            question,
        ):

            return build_result(
                grade="insufficient",
                reason=(
                    "Temporal or interpretive laboratory "
                    "questions require advanced grading."
                ),
            )

        if not re.search(
            r"\b(?:what|value|level|result|how much)\b",
            question,
        ):

            return build_result(
                grade="insufficient",
                reason="Unsupported laboratory question.",
            )

        lab_name, lab_pattern = matched_labs[0]

        return grade_lab_evidence(
            lab_name,
            lab_pattern,
            texts,
        )

    if matched_medications:

        if not re.search(
            r"\b(?:dose|dosage|strength|frequency|"
            r"how often|schedule|regimen|"
            r"how much|how many times)\b",
            question,
        ):

            return build_result(
                grade="insufficient",
                reason=(
                    "Medication question is outside "
                    "the dose/frequency grading scope."
                ),
            )

        return grade_medication_evidence(
            question,
            matched_medications[0],
            texts,
        )

    return build_result(
        grade="insufficient",
        reason=(
            "The clinical question is outside the "
            "supported rule-based grading scope."
        ),
        missing=["Advanced evidence assessment"],
    )
