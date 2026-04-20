from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any


class Storage:
    def __init__(self, db_path: str | Path = "app.db") -> None:
        self.db_path = str(db_path)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize(self) -> None:
        with self._connect() as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS assets (
                    asset_id TEXT PRIMARY KEY,
                    asset_type TEXT NOT NULL,
                    location TEXT NOT NULL,
                    installation_year INTEGER NOT NULL,
                    criticality INTEGER NOT NULL
                );

                CREATE TABLE IF NOT EXISTS telemetry (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    asset_id TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    pressure_bar REAL NOT NULL,
                    flow_rate REAL NOT NULL,
                    temperature_c REAL NOT NULL,
                    vibration_mm_s REAL NOT NULL,
                    downtime_minutes INTEGER NOT NULL,
                    FOREIGN KEY(asset_id) REFERENCES assets(asset_id)
                );
                """
            )

    def replace_assets(self, rows: list[dict[str, Any]]) -> int:
        with self._connect() as connection:
            connection.execute("DELETE FROM assets")
            connection.executemany(
                """
                INSERT INTO assets(asset_id, asset_type, location, installation_year, criticality)
                VALUES (:asset_id, :asset_type, :location, :installation_year, :criticality)
                """,
                rows,
            )
        return len(rows)

    def replace_telemetry(self, rows: list[dict[str, Any]]) -> int:
        with self._connect() as connection:
            connection.execute("DELETE FROM telemetry")
            connection.executemany(
                """
                INSERT INTO telemetry(
                    asset_id, timestamp, pressure_bar, flow_rate,
                    temperature_c, vibration_mm_s, downtime_minutes
                )
                VALUES (
                    :asset_id, :timestamp, :pressure_bar, :flow_rate,
                    :temperature_c, :vibration_mm_s, :downtime_minutes
                )
                """,
                rows,
            )
        return len(rows)

    def fetch_assets(self) -> list[dict[str, Any]]:
        with self._connect() as connection:
            rows = connection.execute("SELECT * FROM assets ORDER BY asset_id").fetchall()
        return [dict(row) for row in rows]

    def fetch_telemetry(self) -> list[dict[str, Any]]:
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT * FROM telemetry ORDER BY timestamp, asset_id"
            ).fetchall()
        return [dict(row) for row in rows]
