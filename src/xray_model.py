"""X-ray ensemble (E6 DenseNet121 @320 + E7 ConvNeXt-Tiny @224) - CPU inference."""
import json

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torchvision.models as tvm
from PIL import Image

from .config import XRAY_DIR

MEAN = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
STD = torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1)


def build_model(arch, n_labels):
    # weights=None: no download needed, real weights come from the checkpoint
    if arch == "densenet121":
        m = tvm.densenet121(weights=None)
        m.classifier = nn.Linear(m.classifier.in_features, n_labels)
    elif arch == "convnext_tiny":
        m = tvm.convnext_tiny(weights=None)
        m.classifier[2] = nn.Linear(m.classifier[2].in_features, n_labels)
    else:
        raise ValueError(arch)
    return m


def prep(x_uint8):
    x = x_uint8.float().div_(255)
    return (x.expand(-1, 3, -1, -1) - MEAN) / STD


def load_ensemble():
    config = json.loads((XRAY_DIR / "config.json").read_text())
    labels = config["labels"]
    nets = []
    for m in config["members"]:
        net = build_model(m["arch"], len(labels))
        ck = torch.load(XRAY_DIR / m["file"], map_location="cpu", weights_only=False)
        net.load_state_dict(ck["model_state_dict"])
        nets.append((net.eval(), m["resolution"]))
    return nets, config


@torch.no_grad()
def predict_image(img: Image.Image, nets, config):
    img = img.convert("L")
    probs = []
    for net, res in nets:
        x = img.resize((res, res), Image.Resampling.BILINEAR)
        x = torch.from_numpy(np.asarray(x, dtype=np.uint8).copy())[None, None]
        probs.append(torch.sigmoid(net(prep(x)))[0].numpy())
    p = np.mean(probs, axis=0)
    thr = np.array(config["thresholds"])
    return pd.DataFrame({
        "label": config["labels"],
        "score": p.round(3),
        "threshold": thr.round(3),
        "flagged": p >= thr,
    }).sort_values("score", ascending=False)
