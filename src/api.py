"""
FastAPI wrapper so you can demo the project as an API.

This is great for hackathons because:
- notebook demo works
- API demo works
- it looks more complete
"""

from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from .models import Asset, IntegrityResult, IncidentSignal
from .agent import IntelligentBDRAgent

app = FastAPI(title="Intelligent Backup & Disaster Recovery Agent")

agent = IntelligentBDRAgent(use_llm=True)


class AgentRequest(BaseModel):
    assets: List[Asset]
    integrity_results: List[IntegrityResult]
    incident_signals: List[IncidentSignal]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/run-agent")
def run_agent(payload: AgentRequest):
    result = agent.run(
        assets=payload.assets,
        integrity_results=payload.integrity_results,
        incident_signals=payload.incident_signals
    )
    return result.model_dump()
