
import os
from pathlib import Path

from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential

from azure.search.documents.indexes import SearchIndexClient

from azure.search.documents.indexes.models import (
    SearchIndex,
    SimpleField,
    SearchableField,
    SearchField,
    SearchFieldDataType,
    VectorSearch,
    HnswAlgorithmConfiguration,
    HnswParameters,
    VectorSearchProfile,
)

from azure.core.exceptions import ResourceNotFoundError


PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")


def create_search_index():

    endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
    admin_key = os.getenv("AZURE_SEARCH_ADMIN_KEY")

    index_name = os.getenv(
        "AZURE_SEARCH_INDEX",
        "clinical-rag-index",
    )

    dimensions = int(
        os.getenv("AZURE_EMBEDDING_DIMENSIONS", "1536")
    )

    if not endpoint or not admin_key:
        raise ValueError(
            "Azure Search configuration is incomplete."
        )

    index_client = SearchIndexClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(admin_key),
    )

    fields = [

        SimpleField(
            name="id",
            type=SearchFieldDataType.String,
            key=True,
            filterable=True,
        ),

        SimpleField(
            name="document",
            type=SearchFieldDataType.String,
            filterable=True,
        ),

        SimpleField(
            name="page_number",
            type=SearchFieldDataType.Int32,
            filterable=True,
            sortable=True,
        ),

        SimpleField(
            name="chunk_id",
            type=SearchFieldDataType.String,
            filterable=True,
        ),

        SearchableField(
            name="text",
            type=SearchFieldDataType.String,
        ),

        SearchField(
            name="content_vector",
            type=SearchFieldDataType.Collection(
                SearchFieldDataType.Single
            ),
            searchable=True,
            vector_search_dimensions=dimensions,
            vector_search_profile_name="clinical-vector-profile",
        ),
    ]

    vector_search = VectorSearch(

        algorithms=[
            HnswAlgorithmConfiguration(
                name="clinical-hnsw",
                parameters=HnswParameters(
                    metric="cosine",
                ),
            )
        ],

        profiles=[
            VectorSearchProfile(
                name="clinical-vector-profile",
                algorithm_configuration_name="clinical-hnsw",
            )
        ],
    )

    index = SearchIndex(
        name=index_name,
        fields=fields,
        vector_search=vector_search,
    )

    try:

        existing_index = index_client.get_index(index_name)

        vector_field = next(
            (
                field
                for field in existing_index.fields
                if field.name == "content_vector"
            ),
            None,
        )

        if (
            vector_field is None
            or vector_field.vector_search_dimensions != dimensions
        ):
            raise ValueError(
                "Existing index has incompatible vector dimensions."
            )

        print("Index already exists:", index_name)
        print("Existing vector dimensions verified.")
        return existing_index

    except ResourceNotFoundError:

        result = index_client.create_index(index)

        print("=" * 60)
        print("AZURE AI SEARCH INDEX CREATED")
        print("=" * 60)

        print("Index name:", result.name)
        print("Vector dimensions:", dimensions)
        print("Vector algorithm: HNSW")
        print("Similarity metric: Cosine")

        print("\nIndex created successfully!")

        return result


if __name__ == "__main__":

    create_search_index()
