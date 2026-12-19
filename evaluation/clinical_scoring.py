
WEIGHTS = {
    "clinical_accuracy": 0.30,
    "groundedness": 0.25,
    "completeness": 0.15,
    "citation_correctness": 0.15,
    "instruction_adherence": 0.10,
    "clarity": 0.05,
}

def calculate_score(ratings, critical_error=False):

    for dimension in WEIGHTS:

        value = ratings.get(dimension)

        if type(value) is not int or not 0 <= value <= 4:

            raise ValueError(
                f"Invalid rating: {dimension}"
            )

    weighted_score = sum(
        ratings[dimension] / 4 * weight
        for dimension, weight in WEIGHTS.items()
    ) * 100

    return {
        "quality_score": round(weighted_score, 2),
        "critical_error": critical_error,
        "passed": (
            weighted_score >= 90
            and not critical_error
        ),
    }