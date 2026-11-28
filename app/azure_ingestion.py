
import os
import json
import hashlib
from pathlib import Path

from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient

from app.azure_embeddings import AzureEmbeddingService


PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")

CHUNKS_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "sample_clinical_note.json"
)

BATCH_SIZE = 16


def load_clinical_chunks():

    if not CHUNKS_FILE.exists():
        raise FileNotFoundError(
            f"Clinical chunks file not found: {CHUNKS_FILE}"
        )

    with open(
        CHUNKS_FILE,
        "r",
        encoding="utf-8",
    ) as file:

        chunks = json.load(file)

    if not isinstance(chunks, list) or not chunks:
        raise ValueError(
            "Expected a non-empty list of clinical chunks."
        )

    required_fields = {
        "document",
        "page_number",
        "chunk_id",
        "text",
    }

    for chunk in chunks:

        if not required_fields.issubset(chunk):
            raise ValueError(
                "A clinical chunk is missing required fields."
            )

        if not chunk["text"].strip():
            raise ValueError("Empty clinical chunk detected.")

    return chunks


def generate_document_id(chunk):

    unique_value = (
        f"{chunk['document']}_"
        f"{chunk['page_number']}_"
        f"{chunk['chunk_id']}"
    )

    return hashlib.sha256(
        unique_value.encode("utf-8")
    ).hexdigest()


def upload_clinical_chunks():

    endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
    admin_key = os.getenv("AZURE_SEARCH_ADMIN_KEY")

    index_name = os.getenv(
        "AZURE_SEARCH_INDEX",
        "clinical-rag-index",
    )

    if not endpoint or not admin_key:
        raise ValueError(
            "Azure Search configuration is incomplete."
        )

    search_client = SearchClient(
        endpoint=endpoint,
        index_name=index_name,
        credential=AzureKeyCredential(admin_key),
    )

    embedding_service = AzureEmbeddingService()

    chunks = load_clinical_chunks()

    print("=" * 60)
    print("AZURE CLINICAL DOCUMENT INGESTION")
    print("=" * 60)

    print("Total clinical chunks:", len(chunks))
    print("Embedding dimensions:", embedding_service.dimensions)

    total_success = 0
    total_failed = 0

    for start in range(0, len(chunks), BATCH_SIZE):

        batch = chunks[start:start + BATCH_SIZE]

        texts = [
            chunk["text"]
            for chunk in batch
        ]

        embeddings = embedding_service.embed_batch(texts)

        documents = []

        for chunk, embedding in zip(batch, embeddings):

            document = {
                "id": generate_document_id(chunk),
                "document": str(chunk["document"]),
                "page_number": int(chunk["page_number"]),
                "chunk_id": str(chunk["chunk_id"]),
                "text": chunk["text"],
                "content_vector": embedding,
            }

            documents.append(document)

        results = search_client.upload_documents(
            documents=documents
        )

        for result in results:

            if result.succeeded:

                total_success += 1

                print(
                    "Uploaded chunk:",
                    result.key[:12],
                )

            else:

                total_failed += 1

                print(
                    "Upload failed:",
                    result.error_message,
                )

    print("\n" + "=" * 60)
    print("INGESTION SUMMARY")
    print("=" * 60)

    print("Total chunks:", len(chunks))
    print("Successfully uploaded:", total_success)
    print("Failed uploads:", total_failed)

    if total_failed:
        raise RuntimeError(
            "One or more clinical chunks failed to upload."
        )

    print("\nClinical ingestion completed successfully!")


if __name__ == "__main__":

    upload_clinical_chunks()
