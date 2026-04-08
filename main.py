from fastapi import FastAPI
from agents.decision_agent import run_decision_flow
from memory.learning import save_learning

app = FastAPI()


@app.get("/")
def home():
    return {"message": "CrowdWisdom Trading AI Agent"}


@app.get("/ask")
def ask(q: str):
    result = run_decision_flow(q)

    save_learning(q, result)

    return result