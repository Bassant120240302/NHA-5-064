import json
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.xray_model import load_ensemble, predict_image

if __name__ == "__main__":
    img_path = sys.argv[1]
    nets, config = load_ensemble()
    res = predict_image(Image.open(img_path), nets, config)
    flagged = res[res["flagged"]]["label"].tolist()
    print(json.dumps({"flagged": flagged}))
