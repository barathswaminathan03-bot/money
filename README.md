# LearnQuest — AML Intelligence

An educational, local-only AI-powered money-laundering detection and investigation prototype. It analyzes deterministic synthetic transactions with a Random Forest classifier and an Isolation Forest anomaly detector. A risk score is an investigation indicator, never proof of illegal activity.

## Features

- Flask REST API: dashboards, filtering/pagination, transaction inspection, hybrid ML prediction, alert workflow, investigations, account network data, CSV analysis, sample download, and CSV exports.
- React/Vite interface: live dashboard, review queue, transaction inspection with feature explanations, investigation creation, relationship explorer, reports, and synthetic test metrics.
- Reproducible synthetic transaction dataset (1,800 rows, fixed seed 42) including normal activity and labelled high-value, rapid/circular, overnight, and structured-style scenarios.
- Hybrid score: `100 × (0.60 × RF suspicious probability + 0.40 × normalized Isolation Forest anomaly score)`. The anomaly term is explicitly a normalized outlier score, not a probability. Bands: Low 0–24, Medium 25–49, High 50–74, Critical 75–100.

## Structure

`frontend/` contains the React application. `backend/` contains Flask routes, local data, JSON persistence, uploads and reports. `ml/` contains generation, features, and model training. No database or paid service is required.

## Run on Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
python -m ml.training.train
python backend\run.py
```

In a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the Vite URL (normally `http://localhost:5173`). The API runs at `http://localhost:5000`.

## API highlights

`GET /api/dashboard/summary`, `GET /api/dashboard/analytics`, `GET /api/transactions`, `GET /api/transactions/<id>`, `POST /api/transactions/analyze`, `POST /api/ml/predict`, `GET /api/ml/performance`, `GET/PATCH /api/alerts`, `GET/POST/PATCH /api/investigations`, `GET /api/network`, `POST /api/upload`, `GET /api/upload/sample`, and `GET /api/reports/export`.

Append `?format=pdf` to `/api/reports/export` for the generated PDF summary.

CSV requires: `transaction_id,sender_account,receiver_account,amount,transaction_type,timestamp,location,currency,channel`. Uploads are CSV-only, limited to 10 MB / 50,000 rows and never executed.

## Test

```powershell
python -m pytest backend\tests -q
```

The model evaluation page reports actual held-out synthetic-test metrics created during training. Synthetic results do not establish real-world effectiveness. Current limitations: model calibration, rule coverage, and CSV storage are appropriate only for demonstration; a production deployment would need governed data, validation, access control, audit logging, security review, and real representative labels.
