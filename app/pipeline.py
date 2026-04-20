from __future__ import annotations

from pathlib import Path

import pandas as pd

from app.recommendations import action_for, priority_for
from app.scoring import anomaly_ratio, health_index, score_asset, severity_from_score


ASSETS_CSV = Path("sample_data/assets.csv")
TELEMETRY_CSV = Path("sample_data/telemetry.csv")


class AssetAnalyticsPipeline:
    def __init__(self, assets_path: str | Path = ASSETS_CSV, telemetry_path: str | Path = TELEMETRY_CSV) -> None:
        self.assets_path = Path(assets_path)
        self.telemetry_path = Path(telemetry_path)

    def load_assets(self) -> pd.DataFrame:
        return pd.read_csv(self.assets_path)

    def load_telemetry(self) -> pd.DataFrame:
        return pd.read_csv(self.telemetry_path)

    def build_health_view(self) -> pd.DataFrame:
        assets = self.load_assets()
        telemetry = self.load_telemetry()

        baselines = (
            telemetry.groupby("asset_id")[["pressure_bar", "temperature_c", "flow_rate"]]
            .median()
            .rename(columns={
                "pressure_bar": "baseline_pressure_bar",
                "temperature_c": "baseline_temperature_c",
                "flow_rate": "baseline_flow_rate",
            })
            .reset_index()
        )

        latest = (
            telemetry.sort_values("timestamp")
            .groupby("asset_id")
            .tail(1)
            .reset_index(drop=True)
        )

        merged = latest.merge(assets, on="asset_id", how="inner").merge(baselines, on="asset_id", how="inner")

        merged["pressure_delta"] = merged["pressure_bar"] - merged["baseline_pressure_bar"]
        merged["temperature_delta"] = merged["temperature_c"] - merged["baseline_temperature_c"]
        merged["flow_delta_ratio"] = merged.apply(
            lambda row: anomaly_ratio(row["flow_rate"], row["baseline_flow_rate"]), axis=1
        )
        merged["risk_score"] = merged.apply(
            lambda row: score_asset(
                criticality=int(row["criticality"]),
                pressure_delta=float(row["pressure_delta"]),
                vibration=float(row["vibration_mm_s"]),
                downtime=int(row["downtime_minutes"]),
                temperature_delta=float(row["temperature_delta"]),
            ),
            axis=1,
        )
        merged["severity"] = merged["risk_score"].apply(severity_from_score)
        merged["health_index"] = merged["risk_score"].apply(health_index)
        merged["reasons"] = merged.apply(self._reasons_for_row, axis=1)
        merged[["action", "rationale"]] = merged.apply(
            lambda row: pd.Series(action_for(row["severity"], row["reasons"])), axis=1
        )
        merged["priority"] = merged.apply(
            lambda row: priority_for(row["severity"], int(row["criticality"])), axis=1
        )
        return merged

    @staticmethod
    def _reasons_for_row(row: pd.Series) -> list[str]:
        reasons: list[str] = []
        if abs(row["pressure_delta"]) >= 0.7:
            reasons.append("pressure drift versus historical baseline")
        if row["vibration_mm_s"] >= 4.0:
            reasons.append("elevated vibration")
        if row["downtime_minutes"] >= 45:
            reasons.append("recent downtime spike")
        if abs(row["temperature_delta"]) >= 6.0:
            reasons.append("temperature deviation")
        if abs(row["flow_delta_ratio"]) >= 0.18:
            reasons.append("flow-rate anomaly")
        if not reasons:
            reasons.append("no material anomaly detected")
        return reasons

    def import_payloads(self) -> tuple[list[dict], list[dict]]:
        assets = self.load_assets().to_dict(orient="records")
        telemetry = self.load_telemetry().to_dict(orient="records")
        return assets, telemetry
