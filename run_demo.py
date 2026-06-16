"""
Simple local runner for quick testing without the API.
"""

import json
from src.models import Asset, IntegrityResult, IncidentSignal
from src.agent import IntelligentBDRAgent

# Sample data
assets = [
    Asset(
        asset_id="A1",
        app_name="Core Banking",
        owner="Finance Ops",
        criticality="tier1",
        data_size_gb=1200,
        change_rate_percent_per_day=22,
        last_backup_hours_ago=3,
        recovery_priority=1,
        backup_frequency_hours=4,
        backup_target="geo-replica"
    ),
    Asset(
        asset_id="A2",
        app_name="CRM",
        owner="Sales",
        criticality="tier2",
        data_size_gb=400,
        change_rate_percent_per_day=8,
        last_backup_hours_ago=10,
        recovery_priority=2,
        backup_frequency_hours=12,
        backup_target="cloud"
    ),
    Asset(
        asset_id="A3",
        app_name="Archive",
        owner="Records",
        criticality="tier3",
        data_size_gb=3000,
        change_rate_percent_per_day=2,
        last_backup_hours_ago=24,
        recovery_priority=3,
        backup_frequency_hours=24,
        backup_target="local"
    ),
]

# Sample integrity results
integrity_results = [
    IntegrityResult(asset_id="A1", checksum_match=True, restorability_score=0.95, corruption_flags=0),
    IntegrityResult(asset_id="A2", checksum_match=True, restorability_score=0.82, corruption_flags=1),
    IntegrityResult(asset_id="A3", checksum_match=False, restorability_score=0.50, corruption_flags=3),
]

# Sample incident signals
incident_signals = [
    IncidentSignal(asset_id="A1", failed_backups_last_7d=1, unusual_change_percent=10, suspected_ransomware=False, storage_growth_spike=False),
    IncidentSignal(asset_id="A2", failed_backups_last_7d=2, unusual_change_percent=25, suspected_ransomware=False, storage_growth_spike=True),
    IncidentSignal(asset_id="A3", failed_backups_last_7d=4, unusual_change_percent=60, suspected_ransomware=True, storage_growth_spike=True),
]


def run_agent(use_llm: bool = True):
    """
    Callable function for terminal and dashboard.
    """
    agent = IntelligentBDRAgent(use_llm=use_llm)
    result = agent.run(assets, integrity_results, incident_signals)
    return result.model_dump()

if __name__ == "__main__":
    output = run_agent(use_llm=True)
    print("\n=== AGENT OUTPUT ===\n")
    print(json.dumps(output, indent=2))


# ✅ Chat helper for UI
def chat_with_agent(message: str):
    """
    Handles chat requests from dashboard UI.
    """
    agent = IntelligentBDRAgent(use_llm=True)
    return agent.chat(message)
