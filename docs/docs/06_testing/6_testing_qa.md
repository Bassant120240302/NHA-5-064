# 6. Testing & Quality Assurance

## 6.1 Test Plan
| Item | Details |
|---|---|
| Objective | Verify that all three layers work alone and together, and that the UI behaves correctly in Arabic and English |
| Levels | Unit (helper functions) → Integration (layers connected) → System / UAT (end-to-end scenarios) |
| Environment | Windows machine, main `venv` + `venv_rad`, Streamlit app on localhost:8501 |
| Entry criteria | Models downloaded, both environments installed |
| Exit criteria | All "Must" test cases pass; no open critical bug |
| Out of scope | Load testing, security penetration testing, clinical validation |
| Model evaluation | Reported in the notebooks (see KPIs) |

## 6.2 Automated Testing
**File:** `tests/test_helpers.py` · **Tool:** `pytest`
**Result (executed 5 Dec 2026): 16 passed, 0 failed.**

| Test | Checks |
|---|---|
| `test_clean_removes_diacritics_and_tatweel` | Diacritics and tatweel removed |
| `test_clean_unifies_alef_and_yaa` | أ إ آ → ا ; ى → ي |
| `test_clean_trims_spaces` | Extra spaces trimmed |
| `test_norm_keeps_lowercase_letters_only` | Normalisation used for name matching |
| `test_disease_name_english_unchanged` / `_arabic_translation` / `_unknown_falls_back` | Disease translation and fallback |
| `test_hepatitis_variants_are_distinct` | Hepatitis A–E are separate keys |
| `test_xray_name_arabic` | X-ray label translation |
| `test_finding_text_english_is_escaped` | HTML escaping (security) |
| `test_finding_text_arabic_gender_agreement` | Arabic adjective agreement |
| `test_finding_text_unknown_term_kept_in_bdi` | Fallback for unknown terms |
| `test_join_items_english` | "a, b and c" formatting |
| `test_as_list_handles_none_and_scalars` | Safe list conversion |
| `test_every_ml_disease_keyword_is_lowercase_letters` | Data-table consistency |
| `test_xray_translation_table_covers_14_labels` | All 14 NIH labels translated |

Run: `pytest tests/ -v`

## 6.3 Test Cases (manual: integration and system)
**Status:** *Pass / Fail must be filled in by the tester during the demo run-through.* "Expected" results come from the implemented logic in `app.py`.

| ID | Level | Area | Steps | Expected result | Status |
|---|---|---|---|---|---|
| TC-01 | System | Symptoms (sentence) | Enter the default sentence "عندي صداع وتعب وحرارة" → Predict | A disease card appears | ☐ |
| TC-02 | System | Symptoms (sentence) | Enter a sentence without symptoms → Predict | Warning "No symptoms detected" | ☐ |
| TC-03 | Integration | NLP → ML | Enter a sentence with 3 known symptoms | Detected symptoms are mapped by name; prediction returned | ☐ |
| TC-04 | Integration | Reliability guard | Force the Arabic model to return > 15 symptoms (e.g. wrong weights) | Error message "weights probably not loaded" and no prediction | ☐ |
| TC-05 | System | Symptoms (pick) | Select 2 symptoms → Predict | Disease card appears | ☐ |
| TC-06 | System | Symptoms (pick) | Select nothing → Predict | Warning "Select at least one symptom" | ☐ |
| TC-07 | System | X-ray | Upload a valid PNG → Analyze | Flagged findings or "nothing above threshold" | ☐ |
| TC-08 | System | X-ray | Upload a JPG/JPEG → Analyze | Same as TC-07 | ☐ |
| TC-09 | System | X-ray | Try a `.pdf` file | Rejected by the uploader | ☐ |
| TC-10 | System | Report | Use the sample report → Analyze report | Summary mentions effusion, uncertain pneumonia/consolidation; rules out pneumothorax | ☐ |
| TC-11 | System | Report | Empty text → Analyze report | Warning "Please paste a report first" | ☐ |
| TC-12 | Integration | Worker | Analyze two reports in a row | Second answer is fast (worker kept alive) | ☐ |
| TC-13 | Integration | Worker | Rename `venv_rad` and analyze | Error "venv_rad not found" | ☐ |
| TC-14 | System | Browse | Open the expander and choose a report ID | Summary shown with label and uid | ☐ |
| TC-15 | UI | Language | Press EN, then عربي | Texts change; layout flips to RTL in Arabic | ☐ |
| TC-16 | UI | Translation | In Arabic, predict a disease | Disease shown as "Arabic (English)" | ☐ |
| TC-17 | UI | Disclaimer | Open the app | Disclaimer is visible in both languages *(fails until BUG-12 is fixed)* | ☐ |
| TC-18 | Non-functional | Performance | Time each prediction after models are loaded | Meets NFR-01 targets | ☐ |
| TC-19 | Non-functional | Reliability | Run all scenarios in one session | No crash | ☐ |
| TC-20 | Compatibility | Platform | Run on Windows and (if possible) Linux | Both work; worker path detected | ☐ |

## 6.4 User Acceptance Testing (UAT) plan
1. Invite 3–5 users (team members not involved in coding, or a doctor/friend).
2. Give three tasks: predict a disease from an Arabic sentence; analyse an X-ray; summarise the sample report.
3. Record: task success (yes/no), time, confusion points, language used.
4. Acceptance: ≥ 80 % tasks completed without help; every user notices the disclaimer.

## 6.5 Model validation summary (from notebooks)
| Layer | Validation method | Result |
|---|---|---|
| Arabic NLP | Multi-label stratified 80/10/10 split; overfitting curves; threshold sweep 0.1–0.9 | micro-F1 0.988 at 0.5 |
| Disease model | 5-fold CV + 80/20 stratified split on unique records; 8 algorithms compared; extra check on `Testing.csv` (42 rows, 41 already in training) | RF selected; scores 1.00 (optimistic) |
| X-ray | Patient-level split; official NIH test list; bootstrap CI; subgroup analysis (PA/AP, sex) | test macro-AUC 0.8184 |
| Report NLP | Run on 3,677 reports; counts of findings by status | 45,720 findings: 26,977 present, 18,208 negated, 425 uncertain, 110 negated and uncertain |

## 6.6 Bug Reports
Bugs found while connecting the system and deploying it. Descriptions and fixes are taken from the implemented code and comments in `app.py`; fill in the dates and the person who fixed each bug.

| ID | Severity | Area | Description | Root cause | Resolution | Status |
|---|---|---|---|---|---|---|
| BUG-01 | Critical | Integration | App crashed on Windows with `0xc0000005` | PyTorch imported after TensorFlow | `import torch` moved to the first line of `app.py` | ✅ Fixed |
| BUG-02 | Critical | Integration | Report layer could not run in the same environment | `transformers` 4.57.6 (Arabic layer) conflicts with 4.43.4 (RadGraph), plus `numpy` versions | Created `venv_rad`; `radiology_worker.py` runs as a subprocess, communicates by JSON lines (`@@READY@@`, `@@RESULT@@`) | ✅ Fixed |
| BUG-03 | High | Integration | Arabic model flagged dozens of symptoms for any sentence | Weights not loaded correctly | Guard: > 15 symptoms → error "unreliable"; weights re-copied | ✅ Mitigated |
| BUG-04 | High | Integration | Wrong disease because symptom order differed | NLP and ML vectors had different order | Mapping by name via `dict(zip(ML_LABELS, vec))` | ✅ Fixed |
| BUG-05 | Medium | Deployment | Very slow first request in each tab | Models reloaded on every Streamlit rerun | `st.cache_resource` for models and the worker | ✅ Fixed |
| BUG-06 | Medium | Deployment | Concurrent clicks could mix worker output | Shared stdin/stdout pipe | `threading.Lock` in `RadWorker.analyze`; liveness check `proc.poll()` | ✅ Fixed |
| BUG-07 | Medium | UI | Arabic RTL broke the file uploader, icon fonts and tab layout; dark theme made text unreadable | Global RTL / theme CSS | Dedicated CSS: LTR uploader, Material icon font reset, forced light colour scheme, RTL only where needed | ✅ Fixed |
| BUG-08 | Medium | Report layer | Summary listed meaningless words (e.g. "lobe", "normal", "size") as findings | RadGraph extracts anatomy/modifier tokens as entities | `DROP_W` stop-word filter in `show_buckets` | ✅ Fixed |
| BUG-09 | Low | Report layer | Arabic summary had wrong gender agreement and mixed English terms | Naive term substitution | `RAD_AR` with gender, `SIZE_AR`/`SIDE_AR` agreement, `<bdi>` for untranslated terms | ✅ Fixed |
| BUG-10 | Low | Docs/Config | Early `requirements.txt` did not list `torch`, `streamlit`, `joblib`, `pandas`, `scikit-learn`, `Pillow`, which `app.py` imports | Incomplete dependency list | Completed in the deployment bundle's `requirements.txt` | ✅ Fixed |
| BUG-11 | Low | Deployment | No public hosted version; models are on Google Drive | Large files, no cloud deployment yet | Planned: Azure + Hugging Face | 🔶 Open |
| BUG-12 | Medium | UI / Safety | The disclaimer text exists in the translation dictionary (`T[lang]["disclaimer"]`) but is never displayed on the page | Missing `st.caption` call | Add `st.caption(t("disclaimer"))` below the hero section | 🔶 Open |
| BUG-13 | Low | Deployment | Theme file is in a folder named `streamlit/`; Streamlit only reads `.streamlit/config.toml` | Folder name without leading dot | Rename the folder to `.streamlit` | 🔶 Open |
| BUG-14 | Medium | Deployment | The deployment bundle does not contain `arabic_layer/` and `models/disease_prediction_model.joblib`, so the Symptoms tab cannot run from it; the report environment's requirements are not stored in the bundle | Files kept elsewhere (Drive) | Add both folders and a `requirements_rad.txt` to the repository or document the Drive download | 🔶 Open |

## 6.7 Quality summary
| Metric | Value |
|---|---|
| Automated tests | 16 / 16 passed |
| Bugs logged | 14 (10 fixed, 4 open, none critical) |
| Manual test cases defined | 20 (to be executed and ticked) |
