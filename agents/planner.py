import json
import re
import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3"


def planner_agent(task: str):
    prompt = f"""
You are an AI task planner.

Your job is to break the user request into tool-based steps.

TOOLS AVAILABLE:
1. weather → Use when the user asks about weather. Input must be a city name.
2. news → Use when the user asks about news. Input must be a topic.

IMPORTANT RULES:
- Respond with ONLY valid JSON
- Do NOT explain anything
- Do NOT add text before or after JSON

FORMAT:
{{
  "steps": [
    {{"tool": "weather", "input": "Mumbai"}},
    {{"tool": "news", "input": "Artificial Intelligence"}}
  ]
}}

USER TASK: "{task}"
"""

    response = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": prompt, "stream": False}
    )

    raw_text = response.json().get("response", "").strip()
    print("\n🔎 PLANNER RAW OUTPUT:\n", raw_text)

    # Extract JSON safely
    match = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if not match:
        return {"steps": []}

    try:
        plan = json.loads(match.group())
        if "steps" not in plan:
            return {"steps": []}
        return plan
    except json.JSONDecodeError:
        return {"steps": []}
