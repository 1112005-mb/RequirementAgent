import requests


DEFAULT_OLLAMA_URL = "http://localhost:11434"


def ollama_generate(prompt, model="llama3.2", base_url=DEFAULT_OLLAMA_URL, timeout=300):
    """
    Calls a local Ollama model and returns generated text.

    Ollama must be running locally:
    - ollama serve
    - ollama pull llama3.2
    """
    response = requests.post(
        f"{base_url.rstrip('/')}/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "top_p": 0.9,
                "num_predict": 1800,
            },
        },
        timeout=timeout,
    )
    response.raise_for_status()
    return response.json().get("response", "").strip()
