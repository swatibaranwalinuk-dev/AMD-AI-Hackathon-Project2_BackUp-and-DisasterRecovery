"""
Configuration file for the Intelligent Backup & Disaster Recovery Agent.
"""

from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
REPORT_DIR = OUTPUT_DIR / "reports"
LOG_DIR = OUTPUT_DIR / "logs"

# Ensure folders exist
REPORT_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Local vLLM OpenAI-compatible server
VLLM_BASE_URL = "http://localhost:8000/v1"
VLLM_API_KEY = "hackathon-key"

# IMPORTANT:
# This must match the model name you use when starting vLLM
DEFAULT_MODEL = "Qwen/Qwen2.5-3B-Instruct"

DEFAULT_RTO_HOURS = 4
DEFAULT_RPO_MINUTES = 30

CRITICALITY_WEIGHTS = {
    "tier1": 1.0,
    "tier2": 0.7,
    "tier3": 0.4
}