# 🩺 Smart Clinic

AI-powered clinic assistant that understands **Egyptian-Arabic** symptom descriptions, flags findings on **chest X-rays**, and summarises **radiology reports** — in one bilingual (Arabic / English) Streamlit app.

> ⚠️ Educational and research use only. **Not a medical device.**

**DEPI — Microsoft ML Engineer Track · Team NHA-5-064**

| Module | Members |
|---|---|
| Machine Learning (disease prediction) | Noran Reda · Ahmed Ibrahim |
| NLP (Arabic symptom layer · report understanding) | Alaa Mohamed · Bassant Abdullah |
| Computer Vision (chest X-ray) | Hala Mohamed · Mohamed Khaled |
| Integration & deployment (Streamlit) | Bassant Abdullah |

## Features
| Tab | What it does | Model |
|---|---|---|
| Symptoms | Arabic sentence or manual selection → predicted disease (41 classes, 130 symptoms) | MARBERTv2 + Random Forest |
| Chest X-ray | Upload PNG/JPG → flagged findings among 14 labels | DenseNet121 (320 px) + ConvNeXt-Tiny (224 px) ensemble |
| Reports | Paste an English report → present / uncertain / negated findings + summary; browse 3,677 pre-computed reports | RadGraph + medSpaCy |

## Key results
| Layer | Result |
|---|---|
| Arabic NLP | micro-F1 0.988 (precision 99.9 %, recall 97.7 %, threshold 0.5) |
| Disease prediction | Random Forest on 303 unique records after de-duplication (small test set — see limitations) |
| Chest X-ray | test macro-AUC **0.818** (95 % CI 0.812–0.824), validation 0.8475 |
| Reports | 3,677 reports → 45,720 findings (26,977 present, 18,208 negated, 425 uncertain, 110 negated and uncertain) |

## Repository structure
```
NHA-5-064/
├── app.py                      # Streamlit entry point (UI only)
├── src/                        # reusable code
│   ├── config.py               #   all paths
│   ├── i18n.py                 #   UI strings and Arabic translation tables
│   ├── text_utils.py           #   Arabic cleaning, name translation, report wording
│   ├── styles.py               #   CSS and SVG assets
│   ├── xray_model.py           #   X-ray ensemble inference (CPU)
│   ├── radiology_client.py     #   talks to the report worker process
│   └── radiology_worker.py     #   RadGraph + medSpaCy worker (runs in venv_rad)
├── Notebooks/                  # 4 research notebooks (one per component)
├── models/                     # disease_prediction_model.joblib
├── arabic_layer/               # predict.py, model_config.json, tokenizer, weights
├── xray/                       # config.json (+ E6/E7 checkpoints from Drive)
├── radiology/                  # pre-computed report results (JSON)
├── tests/                      # pytest unit and data tests
├── scripts/check_assets.py     # verifies that all required files are in place
├── docs/                       # full project documentation (see docs/README.md)
├── .streamlit/config.toml      # light theme
├── .github/workflows/tests.yml # CI: runs pytest on every push
├── requirements.txt            # main environment
├── requirements-radiology.txt  # venv_rad environment
└── requirements-dev.txt        # test dependencies
```

## System requirements
- Python 3.10 or 3.11, 8 GB RAM (16 GB recommended), ~1 GB free disk for models. GPU optional (the X-ray ensemble runs on CPU).
- Windows, Linux or macOS.
- **Two virtual environments** are required because library versions conflict (`transformers` 4.57.6 vs 4.43.4).

## Installation
1. **Clone**
   ```bash
   git clone https://github.com/nhahub/NHA-5-064.git
   cd NHA-5-064
   ```
2. **Download the model files** from Google Drive
   (https://drive.google.com/drive/folders/1OQ0V8FLW7T-1eU0coy9ZHsqxDUS79ty0 → `4-Deployment`) and copy them into the folders listed in `models/`, `arabic_layer/` and `xray/` README files. Large files (`marbert_weights.npz`, `E6_best.pth`, `E7_best.pth`) are not stored in Git.
3. **Main environment**
   ```bash
   python -m venv venv
   # Windows: venv\Scripts\activate      Linux/macOS: source venv/bin/activate
   pip install -r requirements.txt
   ```
4. **Radiology environment** (must be named `venv_rad`, in the project root)
   ```bash
   python -m venv venv_rad
   # Windows: venv_rad\Scripts\activate    Linux/macOS: source venv_rad/bin/activate
   pip install -r requirements-radiology.txt
   deactivate
   ```
5. **Check that everything is in place**
   ```bash
   python scripts/check_assets.py
   ```

## Run
```bash
# activate the MAIN environment, then
streamlit run app.py
```
Open http://localhost:8501. The first use of each tab is slow because models load once and are then cached.

## Tests
```bash
pip install -r requirements-dev.txt
pytest -v
```
22 tests cover the text helpers, translation tables and the shipped data files. The same tests run on GitHub Actions for every push.

## Troubleshooting
| Problem | Fix |
|---|---|
| Crash on Windows with `0xc0000005` | Keep `import torch` as the **first** import in `app.py` |
| "venv_rad not found" | Create `venv_rad` in the project root (step 4) |
| "Arabic model flagged N symptoms … weights not loaded" | Re-copy `marbert_weights.npz` into `arabic_layer/` and check `model_config.json` |
| Report tab hangs | Read the terminal that started Streamlit; the worker prints its errors there |

## Limitations
- Reports must be in English; the Arabic UI translates terms only.
- The disease model was trained on only 303 unique records; its accuracy is not real-world performance.
- The X-ray model is weaker on Infiltration and Pneumonia and on AP-view images.

## Documentation
All documents are in [`docs/`](docs/README.md).

## Credits
NIH ChestX-ray14, Indiana University chest X-ray reports, MARBERTv2, RadGraph, medSpaCy.
