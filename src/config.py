"""Project paths (one place to change them)."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = BASE_DIR / "src"
MODELS_DIR = BASE_DIR / "models"
ARABIC_DIR = MODELS_DIR / "arabic_layer"
XRAY_DIR = MODELS_DIR / "xray"
RADIOLOGY_DIR = MODELS_DIR / "radiology"
DISEASE_MODEL = MODELS_DIR / "disease_prediction_model.joblib"
RADIOLOGY_WORKER = SRC_DIR / "radiology_worker.py"
RADIOLOGY_VENV = BASE_DIR / "venv_rad"
