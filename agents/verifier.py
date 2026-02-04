import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3"


def verifier_agent(task: str, results: list):
    # Convert tool results into readable text for the LLM
    results_text = json.dumps(results, indent=2)

    prompt = f"""
You are a helpful AI assistant.

The user asked: "{task}"

Here are the tool results in JSON format:
{results_text}

INSTRUCTIONS:
- If weather data is present, report temperature and description.
- If news data is present, summarize headlines.
- If any tool returned an error, mention it clearly.
- Do NOT say you lack real-time access.
- Only use the provided tool data.
"""

    response = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": prompt, "stream": False}
    )

    return response.json().get("response", "").strip()
