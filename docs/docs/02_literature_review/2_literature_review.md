# 2. Literature Review

## 2.1 Related work (background)
| Area | Reference work | How Smart Clinic uses it |
|---|---|---|
| Arabic language model | MARBERT / MARBERTv2 (Abdul-Mageed et al., 2021), pre-trained on Arabic including dialectal tweets | Fine-tuned for multi-label symptom detection in Egyptian Arabic |
| Chest X-ray data | NIH ChestX-ray14 (Wang et al., 2017), 14 thoracic findings | Training and official test list |
| Chest X-ray models | CheXNet (Rajpurkar et al., 2017) used DenseNet121 | DenseNet121 backbone; ConvNeXt-Tiny (Liu et al., 2022) added for the ensemble |
| Explainability | Grad-CAM (Selvaraju et al., 2017) | Attention maps in the research notebook |
| Report understanding | RadGraph (Jain et al., 2021) for entities and relations; medSpaCy (Eyre et al., 2021) for clinical NLP and ConText negation | Entity/relation extraction and negation/uncertainty |
| Tabular classification | Random Forest (Breiman, 2001) | Disease prediction from a 130-symptom binary vector |

**Gap addressed:** most medical-AI projects treat symptoms, images and reports separately and in English. Smart Clinic joins the three in one workflow and accepts **Egyptian-Arabic** patient input.

## 2.2 Feedback & Evaluation (lecturer's assessment)
> ⚠️ **Draft feedback.** No lecturer comments were provided, so the text below is a *realistic placeholder written from the project's evidence*. **Replace it with the lecturer's actual comments before submission.**

**Strengths**
- Clear problem and three complementary AI layers.
- Rigorous X-ray methodology: patient-level split, official NIH test list, confidence intervals, subgroup analysis.
- Honest handling of the symptom dataset (duplicates detected and removed).
- Bilingual, working end-to-end demo.

**Weaknesses**
- Disease model evaluated on only 61 records; near-perfect scores are not convincing.
- Report layer works only on English text and needs a separate environment.
- No automated tests or CI; models are stored on Google Drive, not versioned.
- System KPIs (latency) not yet measured.

**Overall assessment (draft):** a strong, well-scoped graduation project with good engineering of the CV layer; evidence for the disease model and automated testing should be strengthened.

## 2.3 Suggested Improvements
| # | Improvement | Benefit | Effort |
|---|---|---|---|
| 1 | Collect or find real, non-duplicated symptom–disease data; use cross-validation on unique records | Credible disease-model accuracy | High |
| 2 | Add top-3 disease probabilities and an "uncertain" state in the app (code already has `show_probs`) | Safer, more transparent output | Low |
| 3 | Show Grad-CAM heatmaps in the Streamlit X-ray tab | Explainability for doctors | Medium |
| 4 | Add Arabic report support (translation or Arabic clinical NLP) | Wider usability | High |
| 5 | Add `pytest` tests and a GitHub Actions workflow | Quality assurance | Medium |
| 6 | Track experiments in MLflow and publish models on Hugging Face | Reproducibility, no manual Drive download | Medium |
| 7 | Replace the subprocess worker by a REST service (FastAPI) for the report layer; containerise with Docker | Cleaner deployment, solves the dependency conflict permanently | Medium |
| 8 | Deploy on Azure (App Service / Container Apps) | Public access for the demo | Medium |
| 9 | Improve negation/uncertainty scope and X-ray thresholds for Infiltration and Pneumonia | Better clinical value | Medium |
| 10 | Usability test with real clinicians | Validate real-world usefulness | Medium |

## 2.4 Final Grading Criteria
The guidelines state that marks are split across *documentation, implementation, testing and presentation* but give no weights. The table below is the **proposed self-assessment breakdown (illustrative — confirm the official weights with DEPI)**.

| Component | Weight | Evidence in this repository |
|---|---|---|
| Documentation | 30 % | `docs/` (planning, requirements, design, final reports) |
| Implementation | 35 % | Notebooks, `app.py`, `arabic_layer/`, `xray_model.py`, `radiology_worker.py` |
| Testing & QA | 15 % | `docs/06_testing/` |
| Final presentation & demo | 20 % | `docs/07_final_reports/` presentation outline, live demo |
