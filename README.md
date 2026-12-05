# 🩺 Smart Clinic

![Smart Clinic Infographic](Info_Graphic.PNG)

AI-powered clinic assistant that understands **Egyptian-Arabic** symptom descriptions, flags findings on **chest X-rays**, and summarises **radiology reports** — in one bilingual (Arabic / English) Streamlit app.

> ⚠️ Educational and research use only. **Not a medical device.**

**DEPI — Microsoft ML Engineer Track**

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
