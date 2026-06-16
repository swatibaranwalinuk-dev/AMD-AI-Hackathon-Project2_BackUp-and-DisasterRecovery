"""
Pydantic models for strongly-typed data structures.

These classes help us keep our inputs/outputs clean and predictable.
"""

from pydantic import BaseModel, Field
from typing import List, Optional


class Asset(BaseModel):
    asset_id: str
    app_name: str
    owner: str
    criticality: str  # tier1 / tier2 / tier3
    data_size_gb: float
    change_rate_percent_per_day: float
    last_backup_hours_ago: float
    recovery_priority: int
    backup_frequency_hours: float
    backup_target: str  # e.g. local, cloud, geo-replica


class IntegrityResult(BaseModel):
    asset_id: str
    checksum_match: bool
    restorability_score: float = Field(ge=0, le=1)
    corruption_flags: int


class IncidentSignal(BaseModel):
    asset_id: str
    failed_backups_last_7d: int
    unusual_change_percent: float
    suspected_ransomware: bool
    storage_growth_spike: bool


class ScheduleRecommendation(BaseModel):
    asset_id: str
    current_frequency_hours: float
    recommended_frequency_hours: float
    reason: str


class RecoveryAction(BaseModel):
    asset_id: str
    action: str
    priority: int
    estimated_rto_hours: float
    reason: str


class AgentOutput(BaseModel):
    schedule_recommendations: List[ScheduleRecommendation]
    integrity_summary: List[dict]
    anomalies: List[dict]
    recovery_plan: List[RecoveryAction]
    executive_summary: Optional[str] = None
