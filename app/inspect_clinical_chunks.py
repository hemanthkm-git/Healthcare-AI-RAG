
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

CHUNKS_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "sample_clinical_note.json"
)


with open(CHUNKS_FILE, encoding="utf-8") as file:

    chunks = json.load(file)


print("TOTAL CLINICAL CHUNKS:", len(chunks))


for chunk in chunks:

    print("\n" + "=" * 60)

    print("Document:", chunk["document"])
    print("Page:", chunk["page_number"])
    print("Chunk ID:", chunk["chunk_id"])

    print("\nClinical Text:")
    print(chunk["text"])

    print("=" * 60)
