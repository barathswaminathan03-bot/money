from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / 'data'
UPLOAD_DIR = BASE_DIR / 'uploads'
REPORT_DIR = BASE_DIR / 'reports'
MODEL_DIR = BASE_DIR / 'models'
MAX_CONTENT_LENGTH = 10 * 1024 * 1024
ALLOWED_EXTENSIONS = {'csv'}
RISK_WEIGHTS = {'classifier': 0.60, 'anomaly': 0.40}
RISK_THRESHOLDS = [(75, 'Critical'), (50, 'High'), (25, 'Medium'), (0, 'Low')]
for folder in (DATA_DIR, UPLOAD_DIR, REPORT_DIR, MODEL_DIR): folder.mkdir(parents=True, exist_ok=True)
