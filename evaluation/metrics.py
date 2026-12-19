
def safe_divide(numerator, denominator):

    return (
        numerator / denominator
        if denominator
        else 0.0
    )

def classification_metrics(expected, predicted):

    if len(expected) != len(predicted):
        raise ValueError("Mismatched evaluation lengths.")

    tp = sum(
        a and b
        for a, b in zip(expected, predicted)
    )

    fp = sum(
        not a and b
        for a, b in zip(expected, predicted)
    )

    fn = sum(
        a and not b
        for a, b in zip(expected, predicted)
    )

    tn = sum(
        not a and not b
        for a, b in zip(expected, predicted)
    )

    precision = safe_divide(tp, tp + fp)

    recall = safe_divide(tp, tp + fn)

    f1 = safe_divide(
        2 * precision * recall,
        precision + recall,
    )

    return {
        "true_positive": tp,
        "false_positive": fp,
        "false_negative": fn,
        "true_negative": tn,
        "accuracy": safe_divide(
            tp + tn,
            len(expected),
        ),
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }

def recall_at_k(retrieved, relevant, k):

    relevant = set(relevant)

    if not relevant:
        return None

    hits = set(retrieved[:k]) & relevant

    return len(hits) / len(relevant)

def reciprocal_rank(retrieved, relevant):

    relevant = set(relevant)

    for index, document in enumerate(
        retrieved,
        start=1,
    ):

        if document in relevant:
            return 1 / index

    return 0.0

def percentile(values, percentile_value):

    if not values:
        return None

    ordered = sorted(values)

    position = (
        len(ordered) - 1
    ) * percentile_value / 100

    lower = int(position)

    upper = min(
        lower + 1,
        len(ordered) - 1,
    )

    fraction = position - lower

    return (
        ordered[lower]
        + fraction
        * (ordered[upper] - ordered[lower])
    )