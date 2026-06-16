"""
Main AI Agent pipeline.

This file ties everything together.
"""

from typing import List
from .models import Asset, IntegrityResult, IncidentSignal, AgentOutput
from .scheduler import optimize_schedule
from .integrity import evaluate_integrity
from .anomaly import detect_anomalies
from .dr_orchestrator import build_recovery_plan
from .llm_client import LocalLLM


class IntelligentBDRAgent:
    def __init__(self, use_llm: bool = True):
        self.use_llm = use_llm
        self.llm = LocalLLM() if use_llm else None

    def run(
        self,
        assets: List[Asset],
        integrity_results: List[IntegrityResult],
        incident_signals: List[IncidentSignal]
    ) -> AgentOutput:
        """
        Run the full pipeline and return a structured response.
        """
        schedule_recommendations = optimize_schedule(assets)
        integrity_summary = evaluate_integrity(integrity_results)
        anomalies = detect_anomalies(incident_signals)
        recovery_plan = build_recovery_plan(assets, integrity_summary, anomalies)

        executive_summary = None

        if self.use_llm and self.llm is not None:
            try:
                executive_summary = self.llm.summarize_bdr_status(
                schedule=[x.model_dump() for x in schedule_recommendations],
                integrity=integrity_summary,
                anomalies=anomalies,
                recovery_plan=[x.model_dump() for x in recovery_plan]
                )
            except Exception as e:
                executive_summary = f"LLM summary could not be generated. Error: {str(e)}"


        return AgentOutput(
            schedule_recommendations=schedule_recommendations,
            integrity_summary=integrity_summary,
            anomalies=anomalies,
            recovery_plan=recovery_plan,
            executive_summary=executive_summary
        )

    # ✅ Chat interface method
    
    def chat(self, message: str) -> str:
        """
        Chat with full BDR context from latest run.
        """
    
        if not self.llm:
            return "LLM not enabled"
    
        # ✅ Run analysis WITHOUT LLM summary (fast + structured)
        output = self.run([], [], []).model_dump()
    
        # ✅ Inject context
        prompt = f"""
    You are a Backup & Disaster Recovery assistant.
    
    Here is the system analysis data:
    
    {output}
    
    Answer this user question STRICTLY based on the data above.
    
    If the user asks:
    - "most risky asset" → use anomaly_score
    - "why risky" → explain based on signals
    - "recovery plan" → use recovery_plan
    
    User question:
    {message}
    """
    
        return self.llm.chat(prompt)
