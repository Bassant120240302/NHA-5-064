"""Check that the large model files (kept on Google Drive) are in the right folders.

Usage:  python scripts/check_assets.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED = {
    "Disease model": "models/disease_prediction_model.joblib",
    "Arabic layer code": "arabic_layer/predict.py",
    "Arabic layer config": "arabic_layer/model_config.json",
    "Arabic layer weights": "arabic_layer/marbert_weights.npz",
    "Arabic tokenizer": "arabic_layer/tokenizer",
    "X-ray config": "xray/config.json",
    "X-ray model E6": "xray/E6_best.pth",
    "X-ray model E7": "xray/E7_best.pth",
    "Report summaries": "radiology/report_level_summary.json",
    "Radiology environment": "venv_rad",
}


def main():
    missing = 0
    for name, rel in REQUIRED.items():
        ok = (ROOT / rel).exists()
        missing += not ok
        print(("[ OK ] " if ok else "[MISSING] ") + f"{name:<24} {rel}")
    print("\nAll assets found." if not missing else
          f"\n{missing} item(s) missing - see the 'Download the model files' step in README.md.")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
