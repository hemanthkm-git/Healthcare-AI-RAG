
import os
from pathlib import Path

from dotenv import load_dotenv

from app.retriever import Retriever
from app.azure_retriever import AzureRetriever


PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")

CHUNKS_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "sample_clinical_note.json"
)


class RetrievalProvider:

    def __init__(self):

        self.faiss_retriever = None
        self.azure_retriever = None

    def get_faiss_retriever(self):

        if self.faiss_retriever is None:

            print("Initializing FAISS retriever...")

            self.faiss_retriever = Retriever(
                str(CHUNKS_FILE)
            )

        return self.faiss_retriever

    def get_azure_retriever(self):

        if self.azure_retriever is None:

            print("Initializing Azure AI Search retriever...")

            self.azure_retriever = AzureRetriever()

        return self.azure_retriever

    def retrieve(
        self,
        query: str,
        top_k: int = 3,
        provider: str | None = None,
        search_mode: str = "hybrid",
    ) -> list[dict]:

        provider = (
            provider
            or os.getenv("RETRIEVAL_PROVIDER", "faiss")
        ).strip().lower()

        if not query.strip():
            raise ValueError("Query cannot be empty.")

        if not 1 <= top_k <= 10:
            raise ValueError("top_k must be between 1 and 10.")

        if provider == "faiss":

            retriever = self.get_faiss_retriever()

            results = retriever.retrieve(
                query,
                top_k=top_k,
            )

        elif provider == "azure":

            retriever = self.get_azure_retriever()

            results = retriever.retrieve(
                query=query,
                top_k=top_k,
                search_mode=search_mode,
            )

        else:

            raise ValueError(
                f"Unsupported retrieval provider: {provider}"
            )

        return [
            {
                **result,
                "retrieval_provider": provider,
                "search_mode": (
                    "vector"
                    if provider == "faiss"
                    else search_mode
                ),
            }
            for result in results
        ]
