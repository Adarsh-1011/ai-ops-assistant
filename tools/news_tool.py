import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")

def get_news(topic: str) -> str:
    if not API_KEY:
        return "News API key not configured."

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": topic,
        "language": "en",
        "pageSize": 3,
        "apiKey": API_KEY
    }

    response = requests.get(url, params=params, timeout=10)

    if response.status_code != 200:
        return "Failed to fetch news."

    articles = response.json().get("articles", [])
    if not articles:
        return "No news found."

    headlines = [a["title"] for a in articles]
    return " | ".join(headlines)
