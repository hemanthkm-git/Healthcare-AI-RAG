
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")


class AzureEmbeddingService:
    """
    Generate text embeddings using Azure OpenAI.
    """

    def __init__(self):

        endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        api_key = os.getenv("AZURE_OPENAI_API_KEY")

        self.deployment = os.getenv(
            "AZURE_OPENAI_EMBEDDING_DEPLOYMENT"
        )

        self.dimensions = int(
            os.getenv("AZURE_EMBEDDING_DIMENSIONS", "1536")
        )

        if not all([endpoint, api_key, self.deployment]):
            raise ValueError(
                "Azure embedding configuration is incomplete."
            )

        self.client = OpenAI(
            api_key=api_key,
            base_url=f"{endpoint.rstrip('/')}/openai/v1/",
            timeout=60.0,
            max_retries=2,
        )

    def embed_text(self, text: str) -> list[float]:
        """
        Generate an embedding for one text string.
        """

        return self.embed_batch([text])[0]

    def embed_batch(
        self,
        texts: list[str],
    ) -> list[list[float]]:
        """
        Generate embeddings for multiple text strings.
        """

        if not texts:
            raise ValueError("No input texts provided.")

        if any(not text.strip() for text in texts):
            raise ValueError("Embedding input cannot be empty.")

        response = self.client.embeddings.create(
            model=self.deployment,
            input=texts,
            dimensions=self.dimensions,
        )

        ordered_data = sorted(
            response.data,
            key=lambda item: item.index,
        )

        embeddings = [
            item.embedding for item in ordered_data
        ]

        if len(embeddings) != len(texts):
            raise ValueError(
                "Embedding response count mismatch."
            )

        for embedding in embeddings:

            if len(embedding) != self.dimensions:

                raise ValueError(
                    "Embedding dimension mismatch."
                )

        return embeddings


if __name__ == "__main__":

    service = AzureEmbeddingService()

    text = "The patient has essential hypertension."

    embedding = service.embed_text(text)

    print("=" * 60)
    print("AZURE OPENAI EMBEDDING TEST")
    print("=" * 60)

    print("Deployment:", service.deployment)
    print("Clinical text:", text)
    print("Embedding dimensions:", len(embedding))
    print("First 10 values:", embedding[:10])

    print("\nAzure embedding generated successfully!")
