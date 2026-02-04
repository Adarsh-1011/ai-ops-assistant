from fastapi import FastAPI
from pydantic import BaseModel
import json
from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.verifier import verifier_agent

# Create FastAPI app (THIS is what uvicorn looks for)
app = FastAPI(title="AI Ops Assistant")


class TaskRequest(BaseModel):
    task: str


def run_task(task: str):
    # Step 1 — Plan
    plan = planner_agent(task)
    print("\n🧠 PLAN:\n", plan)

    # Step 2 — Execute tools
    results = executor_agent(plan)
    print("\n⚙️ RAW TOOL RESULTS:\n", results)

    # Step 3 — Verify & summarize
    summary = verifier_agent(task, results)

    return summary


@app.get("/")
def home():
    return {"message": "AI Ops Assistant is running 🚀"}


@app.post("/run-task")
def run_task_api(request: TaskRequest):
    output = run_task(request.task)
    try:
        return json.loads(output)
    except:
        return {"message": output}
