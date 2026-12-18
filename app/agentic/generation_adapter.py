
"""
Optional LLM provider adapter.

Prefer existing project providers where possible.
"""

import os
import json
import urllib.request

def generate_with_ollama(prompt):

    model = os.getenv("OLLAMA_MODEL")

    if not model:
        raise ValueError(
            "Configure the existing Ollama model name."
        )

    base_url = os.getenv(
        "OLLAMA_BASE_URL",
        "http://localhost:11434",
    ).rstrip("/")

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0,
            "num_predict": 512,
        },
    }

    request = urllib.request.Request(
        base_url + "/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
        },
        method="POST",
    )

    with urllib.request.urlopen(
        request,
        timeout=120,
    ) as response:

        result = json.loads(
            response.read().decode("utf-8")
        )

    return {
        "text": result["response"],
        "input_tokens": result.get(
            "prompt_eval_count",
            0,
        ),
        "output_tokens": result.get(
            "eval_count",
            0,
        ),
    }

def generate_with_azure(prompt):

    from openai import AzureOpenAI

    client = AzureOpenAI(
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        api_version=os.environ["AZURE_OPENAI_API_VERSION"],
        timeout=60,
        max_retries=0,
    )

    response = client.chat.completions.create(
        model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    usage = response.usage

    return {
        "text": response.choices[0].message.content,
        "input_tokens": (
            usage.prompt_tokens if usage else 0
        ),
        "output_tokens": (
            usage.completion_tokens if usage else 0
        ),
    }

def generate_clinical_answer(prompt, provider):

    provider = provider.strip().lower()

    if provider == "ollama":
        return generate_with_ollama(prompt)

    if provider in (
        "azure",
        "azure_openai",
    ):
        return generate_with_azure(prompt)

    raise ValueError("Unsupported LLM provider.")