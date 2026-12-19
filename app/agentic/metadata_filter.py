
def filter_patient_chunks(chunks, patient_id):

    if not isinstance(patient_id, str) or not patient_id.strip():
        raise ValueError("Patient scope is required.")

    filtered = []

    for chunk in chunks:

        if isinstance(chunk, dict):

            metadata = chunk.get(
                "metadata",
                {},
            )

        else:

            metadata = getattr(
                chunk,
                "metadata",
                {},
            )

        if not isinstance(metadata, dict):
            continue

        if metadata.get("patient_id") == patient_id:
            filtered.append(chunk)

    return filtered