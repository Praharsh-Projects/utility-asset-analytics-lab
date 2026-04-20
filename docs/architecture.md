# Architecture

## Overview

`utility-asset-analytics-lab` models a lightweight analytics workflow for utility infrastructure telemetry.

1. Asset metadata and synthetic telemetry are loaded from CSV fixtures.
2. The analytics pipeline computes per-asset baselines from historical measurements.
3. The latest measurement for each asset is scored using rule-based anomaly logic.
4. The API exposes asset health, alerts, recommendations, and summary views.
5. A Streamlit dashboard presents the same outputs for recruiter and interview demos.

## Components

- `app/pipeline.py`: data loading, baseline computation, anomaly detection, risk scoring
- `app/scoring.py`: reusable scoring utilities and severity mapping
- `app/recommendations.py`: maintenance action selection and priority rules
- `app/storage.py`: SQLite persistence for imported asset and telemetry payloads
- `app/main.py`: FastAPI endpoints
- `ui/dashboard.py`: Streamlit visualization layer

## Diagram

```mermaid
flowchart TD
    A[CSV Asset and Telemetry Fixtures] --> B[Analytics Pipeline]
    B --> C[Baseline Computation]
    C --> D[Risk Scoring and Severity Rules]
    D --> E[Recommendation Engine]
    E --> F[FastAPI Endpoints]
    E --> G[Streamlit Dashboard]
    F --> H[(SQLite Import Store)]
```
