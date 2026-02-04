from tools.weather_tool import get_weather
from tools.news_tool import get_news


def executor_agent(plan: dict):
    results = []

    steps = plan.get("steps", [])
    if not steps:
        return [{"error": "Planner returned no steps"}]

    for step in steps:
        tool = step.get("tool")
        user_input = step.get("input")

        if tool == "weather":
            results.append(get_weather(user_input))
        elif tool == "news":
            results.append(get_news(user_input))
        else:
            results.append({"error": f"Unknown tool: {tool}"})

    return results
