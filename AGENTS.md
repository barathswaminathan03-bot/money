# LearnQuest / AML Platform Instructions

Read `building.md` before changing scope. This repository is an educational, local-only AML investigation prototype; predictions are investigation indicators, never evidence of wrongdoing.

## Engineering rules
- Preserve the React/Vite frontend, Flask REST backend, and isolated `ml/` pipeline architecture.
- Use real backend data for UI values. Never fabricate risks, alerts, model metrics, or graphs.
- Keep local persistence in `backend/data/*.json` and validate all client input and CSV uploads.
- Use deterministic synthetic data (`random_state=42`), safe filenames, capped uploads, and helpful error responses without internal paths.
- Hybrid risk is a documented combination of classifier probability and normalized Isolation Forest score. Do not call anomaly scores probabilities.
- Explain every flag with actual feature values, feature importances, and explicit rule indicators.
- After each delivery phase, run relevant tests and update `DEVELOPMENT_LOG.md` and `README.md`.
- Keep all artifacts in this workspace; do not add paid services or databases.
