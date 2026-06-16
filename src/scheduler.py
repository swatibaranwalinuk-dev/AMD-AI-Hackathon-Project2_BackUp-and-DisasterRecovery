"""
Backup schedule optimizer.

Goal:
- Increase backup frequency for high criticality assets
- Increase backup frequency if data changes quickly
- Increase backup frequency if last backup is too old

This is simple rule-based logic, which is ideal for a beginner hackathon.
Later you can replace this with ML or reinforcement learning.
"""

from typing import List
from .models import Asset, ScheduleRecommendation
from .config import CRITICALITY_WEIGHTS


def recommend_backup_frequency(asset: Asset) -> ScheduleRecommendation:
    """
    Recommend a better backup frequency (in hours) for a given asset.
    Lower hours = more frequent backup.
    """
    current = asset.backup_frequency_hours

    # Start with current value
    recommended = current
    reasons = []

    # Reduce interval (more frequent) for high criticality systems
    weight = CRITICALITY_WEIGHTS.get(asset.criticality.lower(), 0.5)

    if weight >= 1.0:
        recommended = min(recommended, 1.0)
        reasons.append("Tier-1 critical system requires frequent backup.")

    elif weight >= 0.7:
        recommended = min(recommended, 4.0)
        reasons.append("Tier-2 system should be backed up more frequently.")

    else:
        recommended = min(recommended, 12.0)
        reasons.append("Tier-3 system can use a less aggressive schedule.")

    # Faster data change means more frequent backup needed
    if asset.change_rate_percent_per_day > 20:
        recommended = min(recommended, 1.0)
        reasons.append("High daily data change rate detected.")

    elif asset.change_rate_percent_per_day > 10:
        recommended = min(recommended, 2.0)
        reasons.append("Moderate daily data change rate detected.")

    # If current backup is stale, recommend a tighter schedule
    if asset.last_backup_hours_ago > current:
        recommended = min(recommended, max(1.0, current / 2))
        reasons.append("Recent backup appears stale relative to current policy.")

    # Make it cleaner for presentation
    recommended = round(recommended, 2)

    if not reasons:
        reasons.append("Current schedule is acceptable.")

    return ScheduleRecommendation(
        asset_id=asset.asset_id,
        current_frequency_hours=current,
        recommended_frequency_hours=recommended,
        reason=" ".join(reasons)
    )

def optimize_schedule(assets: List[Asset]) -> List[Asset]:
    """
    Apply schedule recommendation to all assets.
    """
    return [recommend_backup_frequency(asset) for asset in assets]
