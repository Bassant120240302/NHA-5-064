"""Project paths (one place to change them)."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = BASE_DIR / "src"
ARABIC_DIR = BASE_DIR / "arabic_layer"
MODELS_DIR = BASE_DIR / "models"
XRAY_DIR = BASE_DIR / "xray"
RADIOLOGY_DIR = BASE_DIR / "radiology"
DISEASE_MODEL = MODELS_DIR / "disease_prediction_model.joblib"
RADIOLOGY_WORKER = SRC_DIR / "radiology_worker.py"
RADIOLOGY_VENV = BASE_DIR / "venv_rad"
