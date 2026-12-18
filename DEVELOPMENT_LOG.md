# Development Log

## Phase 1 — 2026-12-18
- Verified workspace `E:\18.12 money` and reviewed complete `building.md`.
- Added permanent project directions, modular directory layout, Flask dependency manifest, local-safe configuration, and app entry point.
- Next: deterministic synthetic data, feature engineering, model training, then API and React integration.

## Phases 2–9 — 2026-12-18
- Implemented the React investigation-ledger UI and live API client.
- Implemented reproducible synthetic data, engineered behavioral features, Random Forest, Isolation Forest, hybrid scoring, feature-driven explanations, and saved models/metrics.
- Implemented dashboard, transactions, alerts, investigations, network data, protected CSV upload, exports, and performance APIs.
- Added backend integration tests and run documentation. Dependency installation may require normal network access.
- Training completed: accuracy 0.980, precision 0.944, recall 0.931, F1 0.937 on the 450-record held-out synthetic test split. Flask-Cors receives a safe local fallback only when the declared package is unavailable offline.
- Added a real ReportLab PDF report export and browser CSV upload control.
- Fixed direct backend startup so the sibling `ml` package is importable with `python backend\run.py`.
