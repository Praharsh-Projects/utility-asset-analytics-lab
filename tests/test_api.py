from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_import_and_summary_endpoints() -> None:
    import_response = client.post("/telemetry/import")
    assert import_response.status_code == 200
    payload = import_response.json()
    assert payload["assets_loaded"] == 5

    summary_response = client.get("/reports/summary")
    assert summary_response.status_code == 200
    summary = summary_response.json()
    assert summary["asset_count"] == 5
    assert "highest_risk_asset" in summary


def test_asset_health_endpoint() -> None:
    response = client.get("/assets/REG-101/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["asset_id"] == "REG-101"
    assert payload["severity"] in {"critical", "high", "medium", "low"}
