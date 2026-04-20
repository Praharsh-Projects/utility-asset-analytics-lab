# Utility Asset Analytics Lab

A utility-focused analytics platform for monitoring asset telemetry, detecting anomalies, and generating maintenance recommendations for infrastructure operations.

## Why this project exists

Utility operators need more than dashboards. They need a way to turn raw telemetry into decisions about which assets require attention first, why those assets look risky, and what action should be taken next.

This repository demonstrates a compact version of that workflow using synthetic infrastructure telemetry and a Python-based analytics stack.

## What it demonstrates

- telemetry ingestion for infrastructure assets
- baseline computation from historical measurements
- anomaly and risk scoring for operational equipment
- severity-based alerting and maintenance recommendations
- API delivery with FastAPI
- lightweight operational dashboarding with Streamlit
- local persistence using SQLite
- containerized local setup and CI-based test execution

## Architecture

```mermaid
flowchart TD
    A[Asset and Telemetry CSV Fixtures] --> B[Analytics Pipeline]
    B --> C[Baseline Computation]
    C --> D[Risk Scoring]
    D --> E[Recommendation Engine]
    E --> F[FastAPI API]
    E --> G[Streamlit Dashboard]
    F --> H[(SQLite Import Store)]
```

More detail: [docs/architecture.md](docs/architecture.md)

## Repository structure

```text
utility-asset-analytics-lab/
├── app/
│   ├── main.py
│   ├── models.py
│   ├── pipeline.py
│   ├── recommendations.py
│   ├── scoring.py
│   └── storage.py
├── docs/
│   └── architecture.md
├── sample_data/
│   ├── assets.csv
│   └── telemetry.csv
├── tests/
│   ├── test_api.py
│   └── test_pipeline.py
├── ui/
│   └── dashboard.py
├── .github/workflows/ci.yml
├── docker-compose.yml
├── Dockerfile
├── README.md
└── requirements.txt
```

## Data model

### Assets
- `asset_id`
- `asset_type`
- `location`
- `installation_year`
- `criticality`

### Telemetry
- `timestamp`
- `pressure_bar`
- `flow_rate`
- `temperature_c`
- `vibration_mm_s`
- `downtime_minutes`

## API quick reference

- `POST /telemetry/import` loads the sample asset and telemetry data into SQLite
- `GET /assets` returns the imported assets
- `GET /assets/{asset_id}/health` returns the latest health view for one asset
- `GET /alerts` returns medium, high, and critical anomalies
- `GET /recommendations` returns prioritized maintenance actions
- `GET /reports/summary` returns a portfolio-level summary

## Run locally

### Option A: Docker Compose

```bash
docker compose up --build
```

- API: `http://localhost:8000`
- API docs: `http://localhost:8000/docs`
- Dashboard: `http://localhost:8501`

### Option B: Local Python

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

In a second terminal:

```bash
source .venv/bin/activate
streamlit run ui/dashboard.py
```

## Example workflow

```bash
curl -X POST http://localhost:8000/telemetry/import
curl http://localhost:8000/reports/summary
curl http://localhost:8000/recommendations
```

Sample summary output: [docs/sample_summary.json](docs/sample_summary.json)

Dashboard mock: [docs/dashboard_mock.svg](docs/dashboard_mock.svg)

## Current implementation status

### Implemented now
- working FastAPI endpoints
- working analytics and recommendation pipeline
- synthetic utility telemetry fixtures
- Streamlit dashboard
- SQLite import persistence
- unit and API tests
- Docker and GitHub Actions CI scaffold

### Still to build
- richer telemetry scenarios and asset classes
- configurable scoring weights
- historical trend views in the dashboard
- PDF or CSV report export
- authentication and multi-user workflow

### Optional stretch work
- replace rule-based scoring with a learned anomaly model
- add maintenance cost estimation
- add scenario comparison across regions or asset types

## Suggested screenshots

Capture these before using the project as a headline CV item:
1. dashboard overview with asset risk table and recommendation queue
2. `/docs` API page showing the import and summary endpoints
3. sample `GET /reports/summary` response in the README

## Testing

```bash
pytest
```

## Resume-safe wording

### Safe now
- Built a utility telemetry analytics lab in Python using FastAPI, Streamlit, and SQLite to score infrastructure asset health and generate maintenance recommendations from synthetic operational data.
- Implemented anomaly scoring, severity-based alerting, and API endpoints for asset health, alerts, and recommendation summaries in a containerized local environment.

### Stronger after more polish
- Developed an analytics workflow for utility infrastructure monitoring that transforms asset telemetry into prioritized maintenance actions, dashboard views, and operational summaries for decision support.
