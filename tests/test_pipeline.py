from __future__ import annotations

from app.pipeline import AssetAnalyticsPipeline
from app.scoring import health_index, severity_from_score


def test_pipeline_builds_health_view() -> None:
    pipeline = AssetAnalyticsPipeline()
    view = pipeline.build_health_view()

    assert len(view) == 5
    highest = view.sort_values("risk_score", ascending=False).iloc[0]
    assert highest["asset_id"] in {"REG-101", "PMP-310"}
    assert highest["severity"] == "critical"


def test_scoring_helpers() -> None:
    assert severity_from_score(80) == "critical"
    assert severity_from_score(35) == "medium"
    assert health_index(22.5) == 77.5
