from fastapi import FastAPI
from orchestrator import run_agent

api = FastAPI()

@api.post("/optimize")
def optimize(path: str):
    return {"report": run_agent(path)}