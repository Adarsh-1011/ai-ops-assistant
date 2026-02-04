import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3:latest"

def call_llm(prompt: str) -> str:
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0,
            "num_predict": 200
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=600  # ⬅ increase timeout
    )

    response.raise_for_status()
    return response.json()["response"]
