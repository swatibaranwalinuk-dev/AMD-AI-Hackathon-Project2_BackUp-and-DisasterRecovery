"""
LLM client wrapper for a locally running vLLM OpenAI-compatible server.

Why this file exists:
- vLLM can expose an OpenAI-compatible HTTP API
- That means we can talk to our local AMD-hosted model as if it were an OpenAI API
- This keeps the rest of the project simple and modular
"""

from openai import OpenAI
from .config import VLLM_BASE_URL, VLLM_API_KEY, DEFAULT_MODEL


class LocalLLM:
    def __init__(self, model: str = DEFAULT_MODEL):
        self.model = model
        self.client = OpenAI(
            base_url=VLLM_BASE_URL,
            api_key=VLLM_API_KEY,
        )

    def summarize_bdr_status(self, schedule, integrity, anomalies, recovery_plan) -> str:
        """
        Ask the local vLLM model to summarize the BDR posture in business-friendly language.
        """

        prompt = f"""
You are an expert Backup and Disaster Recovery assistant.

I will give you four structured inputs:
1. Schedule recommendations
2. Integrity summary
3. Anomaly analysis
4. Recovery plan

Your task:
- Write a short executive summary
- List the top 3 risks
- List the top 3 recommended actions
- Explain in 2-3 sentences how this reduces RTO/RPO
- Keep the answer concise, clear, and professional

Schedule recommendations:
{schedule}

Integrity summary:
{integrity}

Anomalies:
{anomalies}

Recovery plan:
{recovery_plan}
"""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a concise, technical BDR operations analyst."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_tokens=500,
        )

        return response.choices[0].message.content
    
# ✅ Chat method for interactive assistant
    def chat(self, user_input: str) -> str:
        """
        Handles conversational queries using the LLM.
        """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are an expert Backup and Disaster Recovery assistant."},
                {"role": "user", "content": user_input}
            ],
            temperature=0.3,
            max_tokens=300
        )

        return response.choices[0].message.content