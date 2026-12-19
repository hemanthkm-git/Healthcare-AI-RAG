
import hashlib
import json

from app.agentic.answer_generator import (
    extract_text,
    extract_metadata,
)

def accumulate_evidence(previous, current):

    combined = []

    seen = set()

    for chunk in list(previous) + list(current):

        text = extract_text(chunk).strip()

        if not text:
            continue

        metadata = extract_metadata(chunk)

        payload = json.dumps(
            {
                "text": text,
                "metadata": metadata,
            },
            sort_keys=True,
        )

        fingerprint = hashlib.sha256(
            payload.encode("utf-8")
        ).hexdigest()

        if fingerprint in seen:
            continue

        seen.add(fingerprint)

        combined.append(chunk)

    return combined