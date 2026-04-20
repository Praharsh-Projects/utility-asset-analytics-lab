from __future__ import annotations


def action_for(severity: str, reasons: list[str]) -> tuple[str, str]:
    if severity == "critical":
        return (
            "dispatch inspection within 24 hours",
            "Multiple telemetry indicators breached critical thresholds and warrant immediate field verification.",
        )
    if severity == "high":
        return (
            "schedule maintenance in next 3 days",
            "Asset health degradation is material and should be addressed before the next operating cycle.",
        )
    if severity == "medium":
        return (
            "increase monitoring cadence",
            "Indicators show early drift; closer observation can confirm whether the issue is persistent.",
        )
    return (
        "keep under routine review",
        "Current telemetry remains within acceptable operating bounds.",
    )


def priority_for(severity: str, criticality: int) -> str:
    if severity == "critical" or (severity == "high" and criticality >= 4):
        return "P1"
    if severity == "high":
        return "P2"
    if severity == "medium":
        return "P3"
    return "P4"
