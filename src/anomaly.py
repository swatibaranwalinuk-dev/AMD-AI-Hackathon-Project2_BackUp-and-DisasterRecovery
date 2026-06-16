"""
Anomaly detection module.

For a hackathon beginner solution, a simple score-based detector works very well.
It is explainable and easy to demo.

Later, you can replace this with:
- IsolationForest
- OneClassSVM
- autoencoder-based anomaly detection
"""

from typing import List
from .models import IncidentSignal


def anomaly_score(signal: IncidentSignal) -> float:
    """
    Compute a simple anomaly risk score from common risk indicators.
    """
    score = 0.0

    # Failed backups increase risk
    score += min(signal.failed_backups_last_7d * 10, 40)

    # Large unexpected change increase risk
    score += min(signal.unusual_change_percent * 0.5, 25)

    # Binary risk flags
    if signal.suspected_ransomware:
        score += 30

    if signal.storage_growth_spike:
        score += 15

    return min(score, 100.0)


def detect_anomalies(signals: List[IncidentSignal]) -> List:
    """
    Return anomaly labels based on the risk score.
    """
    anomalies = []

    for s in signals:
        score = anomaly_score(s)

        if score >= 70:
            level = "HIGH"
        elif score >= 40:
            level = "MEDIUM"
        else:
            level = "LOW"

        anomalies.append({
            "asset_id": s.asset_id,
            "anomaly_score": round(score, 2),
            "risk_level": level,
            "details": {
                "failed_backups_last_7d": s.failed_backups_last_7d,
                "unusual_change_percent": s.unusual_change_percent,
                "suspected_ransomware": s.suspected_ransomware,
                "storage_growth_spike": s.storage_growth_spike
            }
        })

    return anomalies
