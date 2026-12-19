
from collections import defaultdict

def reciprocal_rank_fusion(
    ranked_lists,
    k=60,
):

    if k <= 0:
        raise ValueError("k must be positive.")

    scores = defaultdict(float)

    for ranking in ranked_lists:

        unique_ranking = list(
            dict.fromkeys(ranking)
        )

        for rank, document_id in enumerate(
            unique_ranking,
            start=1,
        ):

            scores[document_id] += (
                1 / (k + rank)
            )

    return sorted(
        scores.items(),
        key=lambda item: (
            -item[1],
            item[0],
        ),
    )