# 3. Requirements Gathering

## 3.1 Stakeholder Analysis
| Stakeholder | Role | Needs | Influence |
|---|---|---|---|
| Doctor / radiologist | Primary user | Fast, clear summary of symptoms, X-ray findings, report content | High |
| Patient | Secondary user | Describe symptoms in own Egyptian-Arabic words | Medium |
| Clinic administrator | Sponsor | Reduce reading time; low cost; easy setup | High |
| Project team (6 members) | Builders | Maintainable code, reproducible models | High |
| DEPI lecturers / evaluation committee | Evaluators | Complete documentation, working demo | High |
| Dataset providers (NIH, Indiana University, public symptom data) | External | Correct citation and licence use | Low |
| Regulators / ethics | External | App must not claim to diagnose | Medium |

## 3.2 User Stories
| ID | As a… | I want to… | So that… |
|---|---|---|---|
| US-01 | patient | write my symptoms in Egyptian Arabic | I do not need medical terms |
| US-02 | doctor | pick symptoms from a list | I can test a case quickly |
| US-03 | doctor | see the predicted disease | I get a starting hypothesis |
| US-04 | doctor | upload a chest X-ray | the system flags possible findings |
| US-05 | doctor | paste a radiology report | I see what is present, uncertain and negated |
| US-06 | doctor | read a short plain-language summary of a report | I save reading time |
| US-07 | doctor | browse pre-computed results of 3,677 reports | I can review examples |
| US-08 | user | switch between Arabic and English | I use my preferred language |
| US-09 | user | see a disclaimer | I know it is not a medical device |
| US-10 | user | get an error message if the model result is unreliable | I am not misled |

## 3.3 Use Cases
| ID | Use case | Actor | Main flow |
|---|---|---|---|
| UC-01 | Predict disease from Arabic sentence | Patient / Doctor | Type sentence → system cleans text → extracts symptoms → predicts disease |
| UC-02 | Predict disease from selected symptoms | Doctor | Choose symptoms → predict |
| UC-03 | Analyse chest X-ray | Doctor | Upload image → run ensemble → show flagged findings |
| UC-04 | Analyse radiology report | Doctor | Paste report → worker extracts findings → show summary |
| UC-05 | Browse pre-computed reports | Doctor | Open expander → choose report ID → view summary |
| UC-06 | Switch language | Any user | Press "عربي" or "EN" |

*Full diagrams are in the design document (section 4).*

## 3.4 Functional Requirements
| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The system shall accept an Arabic sentence describing symptoms. | Must |
| FR-02 | The system shall clean Arabic text (remove diacritics and tatweel, unify Alef and Yaa forms, trim spaces) before prediction. | Must |
| FR-03 | The system shall detect symptoms among 130 labels using MARBERTv2. | Must |
| FR-04 | The system shall align the NLP symptom vector to the ML model's feature order **by symptom name**. | Must |
| FR-05 | The system shall predict one of 41 diseases from the symptom vector. | Must |
| FR-06 | The system shall let the user select symptoms manually (English names). | Must |
| FR-07 | The system shall show an error if more than 15 symptoms are detected (unreliable model output). | Should |
| FR-08 | The system shall warn when no symptom is detected or none is selected. | Must |
| FR-09 | The system shall accept PNG/JPG chest X-ray uploads. | Must |
| FR-10 | The system shall run the DenseNet121 (320 px) + ConvNeXt-Tiny (224 px) ensemble and apply one threshold per finding. | Must |
| FR-11 | The system shall list the flagged findings among the 14 NIH labels. | Must |
| FR-12 | The system shall accept pasted English radiology report text. | Must |
| FR-13 | The system shall extract findings and classify them as present, uncertain, negated, or negated-and-uncertain. | Must |
| FR-14 | The system shall generate a readable summary paragraph of the report. | Must |
| FR-15 | The system shall offer pre-computed results for 3,677 Indiana reports. | Should |
| FR-16 | The system shall provide Arabic and English interfaces, with right-to-left layout in Arabic. | Must |
| FR-17 | The system shall translate disease names, X-ray findings and report terms to Arabic when Arabic is selected. | Should |
| FR-18 | The system shall display a disclaimer on every page. | Must |

## 3.5 Non-functional Requirements
| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Performance | After models are loaded, symptom prediction ≤ 3 s, report analysis ≤ 5 s, X-ray analysis ≤ 15 s. |
| NFR-02 | Performance | Models are loaded once and cached (`st.cache_resource`); the report worker stays alive between requests. |
| NFR-03 | Accuracy | X-ray test macro-AUC ≥ 0.80; Arabic micro-F1 ≥ 0.90. |
| NFR-04 | Usability | One page, three tabs; clear spinners during loading; RTL support. |
| NFR-05 | Accessibility | High-contrast colours, readable fonts (Cairo/Inter), light theme forced for consistency. |
| NFR-06 | Reliability | Errors from the report worker are caught and shown as messages; app must not crash. |
| NFR-07 | Compatibility | Runs on Windows and Linux/macOS (`venv_rad` path is detected for both). |
| NFR-08 | Maintainability | Modular code: `app.py`, `arabic_layer/predict.py`, `xray_model.py`, `radiology_worker.py`. |
| NFR-09 | Security & privacy | No patient data is stored; uploaded images and text stay in memory; no authentication in this version. |
| NFR-10 | Safety | The system is decision support only and must say so. |
| NFR-11 | Portability | Two Python environments are required because dependency versions conflict (see technical documentation). |
