from sentence_transformers import CrossEncoder

from app.agentic.answer_generator import extract_text

model = None

def rerank(question, chunks, top_k=5):

    global model

    if not chunks:
        return []

    if model is None:

        model = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2",
            device="cpu",
        )

    pairs = [
        (question, extract_text(chunk))
        for chunk in chunks
    ]

    scores = model.predict(pairs)

    ranked = sorted(
        zip(chunks, scores),
        key=lambda item: float(item[1]),
        reverse=True,
    )

    return [
        chunk
        for chunk, score in ranked[:top_k]
    ]