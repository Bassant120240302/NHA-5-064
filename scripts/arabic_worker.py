import json
import os
import sys
from pathlib import Path

os.environ["USE_TORCH"] = "0"
os.environ["USE_TF"] = "1"

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "models" / "arabic_layer"))
import predict

if __name__ == "__main__":
    text = sys.argv[1]
    vec = predict.predict_symptoms_vector(text)
    print("@@VEC@@" + json.dumps({"labels": predict.ML_LABELS, "vec": [int(x) for x in vec]}))
