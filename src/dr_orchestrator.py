"""
Disaster Recovery (DR) orchestration module.

This module decides:
- which systems to recover first
- whether isolation is needed
- whether backup integrity blocks recovery
- rough estimated RTO priority ordering

For a hackathon, explainability + clear logic is powerful.
"""

from typing import List, Dict
from .models import Asset, RecoveryAction


def build_recovery_plan(
    assets: List[Asset],
    integrity_summary: List[dict],
    anomalies: List[dict]
    ) -> List:
    """
    Build a recovery plan by combining:
    - asset priority
    - integrity status
    - anomaly risk
    """
    integrity_map = {x["asset_id"]: x for x in integrity_summary}
    anomaly_map = {x["asset_id"]: x for x in anomalies}

    actions = []

    for asset in assets:
        integ = integrity_map.get(asset.asset_id, {})
        anom = anomaly_map.get(asset.asset_id, {})

        integrity_status = integ.get("status", "WARN")
        risk_level = anom.get("risk_level", "LOW")

        if risk_level == "HIGH" and anom.get("details", {}).get("suspected_ransomware", False):
            action = "Isolate asset, verify clean restore point, recover from last known good backup"
            reason = "High anomaly score with ransomware suspicion."
            estimated_rto = 2.0 if asset.criticality == "tier1" else 4.0

        elif integrity_status == "FAIL":
            action = "Block direct restore, locate alternate healthy backup copy, initiate manual approval"
            reason = "Integrity validation failed."
            estimated_rto = 4.0 if asset.criticality == "tier1" else 6.0

        else:
            action = "Recover using latest verified backup and validate application health"
            reason = "Backup appears restorable and risk is manageable."
            estimated_rto = 1.0 if asset.criticality == "tier1" else 3.0

        # Priority is based on business recovery priority
        actions.append(
            RecoveryAction(
                asset_id=asset.asset_id,
                action=action,
                priority=asset.recovery_priority,
                estimated_rto_hours=estimated_rto,
                reason=reason
            )
        )

    # Lower priority number means more important
    actions = sorted(actions, key=lambda x: x.priority)

    return actions
