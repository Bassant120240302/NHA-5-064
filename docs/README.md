# 🩺 Smart Clinic

AI-powered clinic assistant: understands **Egyptian-Arabic** symptom descriptions, flags findings on **chest X-rays**, and summarises **radiology reports**, in one bilingual (Arabic / English) Streamlit app.

> ⚠️ Educational and research use only. **Not a medical device.**

**DEPI — Microsoft ML Engineer Track · Team NHA-5-064**
Noran Reda · Ahmed Ibrahim (ML) | Bassant Abdullah · Alaa Mohamed (NLP, Bassant also deployment lead) | Mohamed Khaled · Hala Mohamed (CV)

## Features
| Tab | What it does | Model |
|---|---|---|
| Symptoms | Arabic sentence or manual selection → predicted disease (41 classes, 130 symptoms) | MARBERTv2 + Random Forest |
| Chest X-ray | Upload PNG/JPG → flagged findings among 14 labels | DenseNet121 (320 px) + ConvNeXt-Tiny (224 px) ensemble |
| Reports | Paste an English radiology report → present / uncertain / negated findings + summary; browse 3,677 pre-computed reports | RadGraph + medSpaCy |

## Key results
| Layer | Result |
|---|---|
| Arabic NLP | micro-F1 0.988 (precision 99.9 %, recall 97.7 %, threshold 0.5) |
| Disease prediction | Random Forest; 303 unique records after de-duplication (small test set, see limitations) |
| Chest X-ray | test macro-AUC **0.818** (95 % CI 0.812–0.824), validation 0.8475 |
| Reports | 3,677 reports, 45,720 findings (26,977 present, 18,208 negated, 425 uncertain, 110 negated and uncertain) |

## System requirements
- Python 3.10 or 3.11 (use the version your models were built with), 8 GB RAM minimum (16 GB recommended), ~1 GB for the bundled models plus the Arabic layer; GPU optional (the X-ray ensemble runs on CPU).
- Windows, Linux or macOS.
- **Two virtual environments are required** because the dependency versions conflict (`transformers` 4.57.6 vs 4.43.4).

## Installation
1. **Clone the repository and download the models**
   ```bash
   git clone https://github.com/nhahub/NHA-5-064.git
   cd NHA-5-064
   ```
   Download the model files from Google Drive (https://drive.google.com/drive/folders/1OQ0V8FLW7T-1eU0coy9ZHsqxDUS79ty0) and place them as shown in the repository structure (`arabic_layer/`, `models/`, X-ray weights, `radiology/`).

2. **Main environment** (Arabic NLP, disease model, X-ray, Streamlit)
   ```bash
   python -m venv venv
   # Windows: venv\Scripts\activate      Linux/macOS: source venv/bin/activate
   pip install -r requirements.txt
   ```
   `requirements.txt`:
   ```
   streamlit
   tensorflow==2.21.0
   transformers==4.57.6
   torch
   torchvision
   scikit-learn
   joblib
   pandas
   numpy
   pillow
   h5py
   ```

3. **Radiology environment** (must be named `venv_rad`, in the project root)
   ```bash
   python -m venv venv_rad
   # Windows: venv_rad\Scripts\activate    Linux/macOS: source venv_rad/bin/activate
   pip install -r requirements_rad.txt
   deactivate
   ```
   `requirements_rad.txt`:
   ```
   radgraph==0.1.18
   medspacy==1.3.1
   spacy==3.8.14
   transformers==4.43.4
   pandas==2.2.2
   numpy==2.0.2
   streamlit
   pypdf
   ```

## Configuration
| Item | Where | Notes |
|---|---|---|
| Theme | `.streamlit/config.toml` | Light theme, primary `#1E4C8F` (see note below) |
| X-ray ensemble | `xray/config.json`, `xray/E6_best.pth`, `xray/E7_best.pth` | Labels, per-label thresholds, member models; CPU inference |
| Report worker | `venv_rad/Scripts/python.exe` (Windows) or `venv_rad/bin/python` | Detected automatically by `app.py` |
| Disease model | `models/disease_prediction_model.joblib` | Dict with `model`, `label_encoder`, `feature_names` |
| Arabic layer | `arabic_layer/` | Contains `predict.py`, config, tokenizer, weights |
| Default language | `st.session_state["lang"]` in `app.py` | Arabic by default |

> **Note:** Streamlit reads its theme only from a folder named `.streamlit` (with a leading dot). In the deployment bundle the folder is named `streamlit/`; rename it to `.streamlit/`.

## Run
```bash
# activate the MAIN environment, then
streamlit run app.py
```
Open http://localhost:8501. The first use of each tab is slow because models load once (then cached).

## Testing
```bash
pip install pytest
pytest tests/ -v
```

## Troubleshooting
| Problem | Fix |
|---|---|
| App crashes on Windows with `0xc0000005` | Keep `import torch` as the **first** import in `app.py` |
| "venv_rad not found" | Create `venv_rad` in the project root (step 3) |
| "Arabic model flagged N symptoms … weights not loaded" | Re-copy the Arabic weights file into `arabic_layer/` and check `model_config.json` |
| Report tab hangs | Look at the terminal that started Streamlit; the worker prints its errors there |

## Limitations
- English reports only; the Arabic UI translates terms but the report text must be English. The disclaimer text is defined in `app.py` — make sure it is displayed (see bug BUG-12).
- The disease model was trained on only 303 unique records; do not treat its accuracy as real-world performance.
- X-ray model is weaker on Infiltration and Pneumonia and on AP-view images.

## Documentation
All documents are in [`docs/`](docs/README.md).

## Data & model credits
NIH ChestX-ray14, Indiana University chest X-ray reports, MARBERTv2, RadGraph, medSpaCy.
