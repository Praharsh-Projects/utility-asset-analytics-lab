from __future__ import annotations

import math


def clamp(value: float, lower: float = 0.0, upper: float = 100.0) -> float:
    return max(lower, min(upper, value))


def score_asset(*, criticality: int, pressure_delta: float, vibration: float, downtime: int, temperature_delta: float) -> float:
    base = criticality * 8.0
    pressure_component = abs(pressure_delta) * 14.0
    vibration_component = max(vibration - 2.5, 0) * 12.0
    downtime_component = min(downtime, 180) / 3.0
    temperature_component = abs(temperature_delta) * 2.5
    return round(clamp(base + pressure_component + vibration_component + downtime_component + temperature_component), 2)


def severity_from_score(score: float) -> str:
    if score >= 75:
        return "critical"
    if score >= 50:
        return "high"
    if score >= 30:
        return "medium"
    return "low"


def health_index(score: float) -> float:
    return round(clamp(100.0 - score), 2)


def anomaly_ratio(value: float, baseline: float) -> float:
    if math.isclose(baseline, 0.0):
        return 0.0
    return round((value - baseline) / baseline, 4)
