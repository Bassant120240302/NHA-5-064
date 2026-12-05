# 5. Implementation (Source Code & Execution)

## 5.1 Source Code
### Repository structure
```
NHA-5-064/
├── app.py                          # Streamlit application (integration layer)
├── xray_model.py                   # load_ensemble(), predict_image()
├── radiology_worker.py             # RadGraph + medSpaCy worker (runs in venv_rad)
├── arabic_layer/                   # predict.py, model_config.json, tokenizer, weights
├── models/
│   └── disease_prediction_model.joblib
├── xray/
│   ├── config.json                 # labels, thresholds, ensemble members
│   ├── E6_best.pth                 # DenseNet121 @ 320 px (28 MB)
│   └── E7_best.pth                 # ConvNeXt-Tiny @ 224 px (111 MB)
├── radiology/
│   ├── report_level_summary.json   # 3,677 pre-computed report summaries
│   └── structured_findings.json    # 45,720 extracted findings
├── .streamlit/config.toml          # light theme (folder is named `streamlit/` in the bundle)
├── notebooks/
│   ├── Arabic_Layer_NLP_Final.ipynb
│   ├── Disease_Prediction_from_Symptoms_Final.ipynb
│   └── debi-project.ipynb          # chest X-ray experiments E1-E7
├── tests/test_helpers.py           # unit tests
├── docs/                           # all project documentation
├── requirements.txt                # main environment (in the deployment bundle)
├── requirements_rad.txt            # venv_rad environment
└── README.md
```
> Large files (model weights, datasets) are on Google Drive: https://drive.google.com/drive/folders/1OQ0V8FLW7T-1eU0coy9ZHsqxDUS79ty0

### Code quality evidence (from `app.py`)
| Criterion | How it is met |
|---|---|
| Structured & commented | Sections separated by banner comments (translations, language switch, worker, helpers, tabs); docstrings on `RadWorker`, `clean_arabic_text`, `show_probs`, `show_buckets` |
| Naming conventions | `snake_case` functions, `UPPER_CASE` constants (`AR_DISEASE`, `DROP_W`), descriptive names |
| Modular & reusable | Pure helpers (`norm`, `disease_name`, `finding_text`, `join_items`); model loaders cached with `st.cache_resource`; separate modules per AI layer |
| Security & error handling | `try/except` around the report worker; worker liveness check; reliability guard (> 15 symptoms); empty-input checks; HTML escaping in `finding_text`; no data persisted |
| Bilingual design | One translation dictionary `T` with `en` and `ar` |

### Suggested refactor (for maintainability)
Move the pure helpers (`clean_arabic_text`, `norm`, `disease_name`, `finding_text` …) to `utils.py` so they can be imported by tests without loading Streamlit. The current tests already work around this by reading the functions from `app.py` with `ast`.

## 5.2 Version Control & Collaboration
| Item | Details |
|---|---|
| Repository | https://github.com/nhahub/NHA-5-064 |
| Branching strategy | **Feature branching**: `main` (stable, demo-ready) ← `feature/arabic-layer`, `feature/disease-model`, `feature/xray`, `feature/report-nlp`, `feature/streamlit-app`, `feature/docs` |
| Commit messages | `type: short description`, e.g. `feat: add reliability guard for Arabic model`, `fix: import torch before TensorFlow on Windows`, `docs: add system design` |
| Pull requests | Each layer merged by PR with a short description, test evidence and one reviewer |
| CI/CD | Not yet implemented. Recommended workflow: GitHub Actions running `pytest tests/` on every push |

## 5.3 Deployment & Execution (README content)
See the repository [`README.md`](../../README.md) for the full guide: system requirements, installation of both environments, configuration, running the app, and troubleshooting.

## 5.4 Executable files & deployment link
| Item | Value |
|---|---|
| Application | Streamlit web app: `streamlit run app.py` (default http://localhost:8501) |
| Source & docs | https://github.com/nhahub/NHA-5-064 |
| Models, data, notebooks | Google Drive folder (link above) |
| Public hosted URL | *Not available yet — Azure deployment is a next step* |
