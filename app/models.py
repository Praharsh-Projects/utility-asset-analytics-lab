from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Asset:
    asset_id: str
    asset_type: str
    location: str
    installation_year: int
    criticality: int


@dataclass(slots=True)
class TelemetryRecord:
    asset_id: str
    timestamp: str
    pressure_bar: float
    flow_rate: float
    temperature_c: float
    vibration_mm_s: float
    downtime_minutes: int


@dataclass(slots=True)
class Alert:
    asset_id: str
    severity: str
    risk_score: float
    reasons: list[str]


@dataclass(slots=True)
class Recommendation:
    asset_id: str
    priority: str
    action: str
    rationale: str
