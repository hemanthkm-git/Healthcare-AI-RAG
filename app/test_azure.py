
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
api_key = os.getenv("AZURE_OPENAI_API_KEY")
deployment = os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT")

if not all([endpoint, api_key, deployment]):
    raise ValueError("Azure configuration is incomplete.")

client = OpenAI(
    api_key=api_key,
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    timeout=60.0,
)

response = client.responses.create(
    model=deployment,
    input=(
        "Clinical note: The patient has hypertension "
        "and type 2 diabetes mellitus. "
        "What diagnoses are documented? "
        "Use only the supplied clinical note."
    ),
    max_output_tokens=300,
    store=False,
)

print("=" * 60)
print("AZURE OPENAI CONNECTION TEST")
print("=" * 60)

print("Deployment:", deployment)
print("Answer:", response.output_text)

if response.usage:
    print("Input tokens:", response.usage.input_tokens)
    print("Output tokens:", response.usage.output_tokens)
    print("Total tokens:", response.usage.total_tokens)

print("Azure OpenAI request completed!")
