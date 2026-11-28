
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from ollama import chat
from openai import OpenAI


PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def generate_with_ollama(messages: list[dict]) -> dict:

    model = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

    start_time = time.perf_counter()

    response = chat(
        model=model,
        messages=messages,
        options={
            "temperature": 0,
            "num_predict": 500,
        },
    )

    latency = time.perf_counter() - start_time

    return {
        "provider": "ollama",
        "model": model,
        "answer": response["message"]["content"],
        "latency_seconds": round(latency, 2),
        "input_tokens": response.get("prompt_eval_count"),
        "output_tokens": response.get("eval_count"),
    }


def generate_with_azure(messages: list[dict]) -> dict:

    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    deployment = os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT")

    if not all([endpoint, api_key, deployment]):
        raise ValueError("Azure configuration is incomplete.")

    client = OpenAI(
        api_key=api_key,
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        timeout=60.0,
        max_retries=1,
    )

    start_time = time.perf_counter()

    response = client.responses.create(
        model=deployment,
        input=messages,
        max_output_tokens=500,
        store=False,
    )

    latency = time.perf_counter() - start_time

    return {
        "provider": "azure",
        "model": deployment,
        "answer": response.output_text,
        "latency_seconds": round(latency, 2),
        "input_tokens": (
            response.usage.input_tokens
            if response.usage else None
        ),
        "output_tokens": (
            response.usage.output_tokens
            if response.usage else None
        ),
    }


def generate_with_provider(
    messages: list[dict],
    provider: str | None = None,
) -> dict:

    provider = (
        provider or os.getenv("LLM_PROVIDER", "ollama")
    ).strip().lower()

    if provider == "ollama":
        return generate_with_ollama(messages)

    if provider == "azure":
        return generate_with_azure(messages)

    raise ValueError(f"Unsupported provider: {provider}")
