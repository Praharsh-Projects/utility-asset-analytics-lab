from __future__ import annotations

from fastapi import FastAPI, HTTPException

from app.pipeline import AssetAnalyticsPipeline
from app.storage import Storage

app = FastAPI(
    title="Utility Asset Analytics Lab",
    description="Utility telemetry analytics for asset health scoring and maintenance recommendations.",
    version="0.1.0",
)

pipeline = AssetAnalyticsPipeline()
storage = Storage()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/telemetry/import")
def import_telemetry() -> dict[str, int]:
    assets, telemetry = pipeline.import_payloads()
    return {
        "assets_loaded": storage.replace_assets(assets),
        "telemetry_loaded": storage.replace_telemetry(telemetry),
    }


@app.get("/assets")
def get_assets() -> list[dict]:
    assets = storage.fetch_assets()
    if not assets:
        imported = import_telemetry()
        if imported["assets_loaded"] == 0:
            return []
        assets = storage.fetch_assets()
    return assets


@app.get("/assets/{asset_id}/health")
def get_asset_health(asset_id: str) -> dict:
    view = pipeline.build_health_view()
    records = view[view["asset_id"] == asset_id]
    if records.empty:
        raise HTTPException(status_code=404, detail=f"Asset '{asset_id}' not found")
    record = records.iloc[0].to_dict()
    record["reasons"] = list(record["reasons"])
    return record


@app.get("/alerts")
def get_alerts() -> list[dict]:
    view = pipeline.build_health_view()
    alerts = view[view["severity"].isin(["critical", "high", "medium"])].copy()
    alerts = alerts.sort_values(["risk_score", "criticality"], ascending=[False, False])
    return alerts[["asset_id", "location", "severity", "risk_score", "reasons"]].to_dict(orient="records")


@app.get("/recommendations")
def get_recommendations() -> list[dict]:
    view = pipeline.build_health_view().sort_values(["priority", "risk_score"])
    return view[["asset_id", "priority", "action", "rationale", "severity"]].to_dict(orient="records")


@app.get("/reports/summary")
def get_summary() -> dict:
    view = pipeline.build_health_view()
    severity_counts = view["severity"].value_counts().to_dict()
    highest_risk = view.sort_values("risk_score", ascending=False).iloc[0]
    return {
        "asset_count": int(len(view)),
        "severity_counts": severity_counts,
        "average_health_index": round(float(view["health_index"].mean()), 2),
        "highest_risk_asset": {
            "asset_id": highest_risk["asset_id"],
            "severity": highest_risk["severity"],
            "risk_score": float(highest_risk["risk_score"]),
            "action": highest_risk["action"],
        },
    }
