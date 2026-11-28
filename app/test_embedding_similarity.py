
import numpy as np

from app.azure_embeddings import AzureEmbeddingService


def cosine_similarity(vector1, vector2):

    a = np.array(vector1)
    b = np.array(vector2)

    return float(
        np.dot(a, b)
        / (np.linalg.norm(a) * np.linalg.norm(b))
    )


def main():

    service = AzureEmbeddingService()

    sentences = [
        "The patient has hypertension.",
        "The patient has high blood pressure.",
        "The patient has a fractured leg.",
    ]

    embeddings = service.embed_batch(sentences)

    similarity_1 = cosine_similarity(
        embeddings[0],
        embeddings[1],
    )

    similarity_2 = cosine_similarity(
        embeddings[0],
        embeddings[2],
    )

    print("=" * 60)
    print("CLINICAL SEMANTIC SIMILARITY")
    print("=" * 60)

    print("\nHypertension vs High Blood Pressure")
    print("Similarity:", round(similarity_1, 4))

    print("\nHypertension vs Fractured Leg")
    print("Similarity:", round(similarity_2, 4))

    if similarity_1 > similarity_2:
        print("\nSemantic similarity test: PASS")
    else:
        print("\nSemantic similarity test: FAIL")


if __name__ == "__main__":
    main()
