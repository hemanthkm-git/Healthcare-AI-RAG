
import os
from pathlib import Path

from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential

from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery

from app.azure_embeddings import AzureEmbeddingService


PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")


class AzureRetriever:

    def __init__(self):

        endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
        query_key = os.getenv("AZURE_SEARCH_QUERY_KEY")

        index_name = os.getenv(
            "AZURE_SEARCH_INDEX",
            "clinical-rag-index",
        )

        if not endpoint or not query_key:
            raise ValueError(
                "Azure Search query configuration is incomplete."
            )

        self.search_client = SearchClient(
            endpoint=endpoint,
            index_name=index_name,
            credential=AzureKeyCredential(query_key),
        )

        self.embedding_service = None

        self.select_fields = [
            "id",
            "document",
            "page_number",
            "chunk_id",
            "text",
        ]

    def get_embedding_service(self):

        if self.embedding_service is None:

            self.embedding_service = AzureEmbeddingService()

        return self.embedding_service

    def format_results(self, results):

        formatted_results = []

        for result in results:

            formatted_results.append({
                "id": result["id"],
                "document": result["document"],
                "page_number": result["page_number"],
                "chunk_id": result["chunk_id"],
                "text": result["text"],
                "score": result.get("@search.score"),
            })

        return formatted_results

    def vector_search(
        self,
        query: str,
        top_k: int = 3,
    ) -> list[dict]:

        query_vector = (
            self.get_embedding_service().embed_text(query)
        )

        vector_query = VectorizedQuery(
            vector=query_vector,
            k_nearest_neighbors=top_k,
            fields="content_vector",
        )

        results = self.search_client.search(
            search_text=None,
            vector_queries=[vector_query],
            select=self.select_fields,
            top=top_k,
        )

        return self.format_results(results)

    def keyword_search(
        self,
        query: str,
        top_k: int = 3,
    ) -> list[dict]:

        results = self.search_client.search(
            search_text=query,
            search_fields=["text"],
            select=self.select_fields,
            top=top_k,
        )

        return self.format_results(results)

    def hybrid_search(
        self,
        query: str,
        top_k: int = 3,
    ) -> list[dict]:

        query_vector = (
            self.get_embedding_service().embed_text(query)
        )

        vector_query = VectorizedQuery(
            vector=query_vector,
            k_nearest_neighbors=max(top_k, 10),
            fields="content_vector",
        )

        results = self.search_client.search(
            search_text=query,
            search_fields=["text"],
            vector_queries=[vector_query],
            select=self.select_fields,
            top=top_k,
        )

        return self.format_results(results)

    def retrieve(
        self,
        query: str,
        top_k: int = 3,
        search_mode: str = "hybrid",
    ) -> list[dict]:

        if not query.strip():
            raise ValueError("Search query cannot be empty.")

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        search_mode = search_mode.strip().lower()

        if search_mode == "vector":

            return self.vector_search(query, top_k)

        if search_mode == "keyword":

            return self.keyword_search(query, top_k)

        if search_mode == "hybrid":

            return self.hybrid_search(query, top_k)

        raise ValueError(
            f"Unsupported search mode: {search_mode}"
        )
