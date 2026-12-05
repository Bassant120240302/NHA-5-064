# 4. System Analysis & Design

> All diagrams use **Mermaid** and render directly on GitHub.

---
## 4.1 Problem Statement & Objectives
**Problem.** Patients describe symptoms in colloquial Egyptian Arabic; doctors must read long radiology reports and chest images. This costs time and can hide details (negations, uncertainty, multiple findings in one scan).

**Objectives**
1. Understand Egyptian-Arabic symptom descriptions and predict a likely disease.
2. Flag findings on chest X-rays (14 NIH labels).
3. Summarise radiology reports with negation and uncertainty.
4. Provide all of this in one bilingual interface.

**Constraints.** Educational use only; two incompatible dependency stacks; large models stored outside GitHub; English-only reports.

---
## 4.2 Use Case Diagram & Descriptions
```mermaid
flowchart LR
    P(["Patient"])
    D(["Doctor"])
    subgraph SC["Smart Clinic System"]
        UC1["UC-01 Predict disease from Arabic sentence"]
        UC2["UC-02 Predict disease from selected symptoms"]
        UC3["UC-03 Analyse chest X-ray"]
        UC4["UC-04 Analyse radiology report"]
        UC5["UC-05 Browse pre-computed reports"]
        UC6["UC-06 Switch language"]
    end
    P --> UC1
    P --> UC6
    D --> UC1
    D --> UC2
    D --> UC3
    D --> UC4
    D --> UC5
    D --> UC6
```

| Use case | Actor | Pre-condition | Main flow | Alternative / exception | Post-condition |
|---|---|---|---|---|---|
| UC-01 | Patient, Doctor | App running, Arabic model available | 1. Enter Arabic sentence 2. Press *Predict* 3. System cleans text, extracts symptoms, maps them to ML order 4. Disease shown | No symptom found → warning. More than 15 symptoms → "unreliable" error | Disease card displayed |
| UC-02 | Doctor | App running | 1. Select ≥ 1 symptom 2. Press *Predict* | Nothing selected → warning | Disease card displayed |
| UC-03 | Doctor | Image PNG/JPG | 1. Upload 2. Press *Analyze* 3. Ensemble runs 4. Flagged findings shown | Unsupported file → rejected by uploader | Flagged list displayed |
| UC-04 | Doctor | `venv_rad` exists | 1. Paste report 2. Press *Analyze report* 3. Worker returns findings 4. Summary shown | Empty text → warning. No `venv_rad` → error. Worker error → message | Summary card displayed |
| UC-05 | Doctor | `report_level_summary.json` exists | Open expander → choose report ID → view summary | – | Summary displayed |
| UC-06 | Any | – | Press "عربي" or "EN" | – | UI language and direction change |

---
## 4.3 Functional & Non-Functional Requirements
See [`../03_requirements/3_requirements_gathering.md`](../03_requirements/3_requirements_gathering.md) (FR-01 … FR-18, NFR-01 … NFR-11).

---
## 4.4 Software Architecture
**Style:** modular layered application — a presentation layer (Streamlit) calling independent AI service modules. The report layer runs as a **separate process** (client–worker) because its dependencies conflict with the other layers.

```mermaid
flowchart TB
    subgraph UI["Presentation layer - Streamlit app.py"]
        T1["Tab 1 Symptoms"]
        T2["Tab 2 Chest X-ray"]
        T3["Tab 3 Reports"]
        I18N["Bilingual UI and RTL CSS"]
    end
    subgraph ENV1["Main environment: TensorFlow, PyTorch, transformers 4.57.6"]
        AR["arabic_layer/predict.py - MARBERTv2"]
        DP["Disease model - joblib Random Forest"]
        XR["xray_model.py - DenseNet121 + ConvNeXt-Tiny"]
    end
    subgraph ENV2["Environment venv_rad: RadGraph, medSpaCy, transformers 4.43.4"]
        RW["radiology_worker.py"]
    end
    JS[("radiology/report_level_summary.json")]
    T1 --> AR --> DP
    T1 --> DP
    T2 --> XR
    T3 -- "stdin/stdout JSON" --> RW
    T3 --> JS
```

**Key design decisions**
| Decision | Reason |
|---|---|
| Symptom vector mapped **by name** | Guarantees NLP output matches the ML feature order |
| Report layer in a **subprocess** with its own virtual environment | `transformers` 4.57.6 and 4.43.4 (and `numpy` versions) cannot coexist |
| Persistent worker (`@@READY@@` / `@@RESULT@@` protocol) | Load RadGraph once, answer many requests |
| `st.cache_resource` for models | Avoid reloading on each Streamlit rerun |
| `import torch` before TensorFlow | Avoids a Windows crash (0xc0000005) |

---
## 4.5 Database Design & Data Modeling
The application stores **no patient data** (NFR-09). Its data assets are model files and static JSON/CSV. The ERD below shows the logical relationships among those assets; the entities marked *(proposed)* are a recommended schema if persistence is added later.

### ER Diagram
```mermaid
erDiagram
    DISEASE ||--o{ DISEASE_SYMPTOM : "is described by"
    SYMPTOM ||--o{ DISEASE_SYMPTOM : "appears in"
    REPORT ||--o{ REPORT_FINDING : "contains"
    XRAY_LABEL ||--o{ XRAY_RESULT : "is scored in"
    PATIENT_SESSION ||--o{ XRAY_RESULT : "has (proposed)"
    PATIENT_SESSION ||--o{ PREDICTION : "has (proposed)"
    DISEASE ||--o{ PREDICTION : "is predicted in (proposed)"

    DISEASE { int disease_id PK
              string name }
    SYMPTOM { int symptom_id PK
              string name
              int position }
    DISEASE_SYMPTOM { int disease_id FK
                      int symptom_id FK }
    REPORT { string radgraph_report_id PK
             string uid
             string report_label }
    REPORT_FINDING { int finding_id PK
                     string radgraph_report_id FK
                     string text
                     string status }
    XRAY_LABEL { int label_id PK
                 string name
                 float threshold }
    PATIENT_SESSION { int session_id PK
                      datetime created_at
                      string language }
    PREDICTION { int prediction_id PK
                 int session_id FK
                 int disease_id FK
                 string input_text
                 float probability }
    XRAY_RESULT { int result_id PK
                  int session_id FK
                  int label_id FK
                  float score
                  bool flagged }
```

### Logical & Physical Schema
| Table / asset | Attributes (type) | Keys | Notes |
|---|---|---|---|
| `SYMPTOM` | symptom_id (int), name (text), position (int) | PK symptom_id; UNIQUE name | 130 rows; `position` = feature order of the ML model |
| `DISEASE` | disease_id (int), name (text) | PK disease_id; UNIQUE name | 41 rows |
| `DISEASE_SYMPTOM` | disease_id, symptom_id | PK (disease_id, symptom_id) | Many-to-many; derived from `Training.csv` |
| `XRAY_LABEL` | label_id, name, threshold (float) | PK label_id | 14 NIH labels; thresholds in `xray/config.json` |
| `REPORT` | radgraph_report_id, uid, report_label | PK radgraph_report_id | 3,677 reports in `report_level_summary.json` |
| `REPORT_FINDING` | finding_id, radgraph_report_id, text, status ∈ {present, uncertain, negated, negated_uncertain} | PK finding_id; FK report | Stored as lists in the JSON columns `present_findings`, `uncertain_findings`, `negated_findings`, `negated_and_uncertain_findings` |
| `PATIENT_SESSION`, `PREDICTION`, `XRAY_RESULT` | see ERD | PK / FK as shown | *(proposed, not implemented)* |

**Normalization.** The proposed schema is in **3NF**: the many-to-many link `DISEASE_SYMPTOM` removes repeating groups; finding status is a value of a single column rather than four list columns; no non-key attribute depends on another non-key attribute.

**Physical storage today**
| File | Content |
|---|---|
| `models/disease_prediction_model.joblib` | dict: `model`, `label_encoder`, `feature_names` |
| `arabic_layer/` | tokenizer, weights, `model_config.json`, `predict.py` |
| `xray/E6_best.pth`, `xray/E7_best.pth`, `xray/config.json` | ensemble weights (28 MB and 111 MB), labels and 14 thresholds |
| `radiology/report_level_summary.json` | 3,677 pre-computed report summaries (columns: `radgraph_report_id`, `uid`, `report_label`, `total_entities`, four finding lists) |
| `radiology/structured_findings.json` | 45,720 finding rows (`finding`, `radgraph_label`, `finding_status`, `is_negated`, `is_uncertain`, `context_modifiers`) |
| `.streamlit/config.toml` | UI theme |

---
## 4.6 Data Flow & System Behavior

### DFD — Level 0 (context)
```mermaid
flowchart LR
    U(["User: patient or doctor"])
    S(("Smart Clinic System"))
    U -- "Arabic sentence, selected symptoms, X-ray image, report text, language choice" --> S
    S -- "Predicted disease, flagged findings, report summary" --> U
```

### DFD — Level 1
```mermaid
flowchart TB
    U(["User"])
    P1(("1.0 Clean and extract symptoms"))
    P2(("2.0 Predict disease"))
    P3(("3.0 Analyse X-ray"))
    P4(("4.0 Analyse report"))
    P5(("5.0 Render result in selected language"))
    D1[("D1 Arabic model files")]
    D2[("D2 Disease model joblib")]
    D3[("D3 X-ray weights and thresholds")]
    D4[("D4 Report summaries JSON")]
    U -- "Arabic sentence" --> P1
    D1 --> P1
    P1 -- "symptom vector" --> P2
    U -- "selected symptoms" --> P2
    D2 --> P2
    U -- "image" --> P3
    D3 --> P3
    U -- "report text" --> P4
    D4 --> P4
    P2 -- "disease" --> P5
    P3 -- "flagged findings" --> P5
    P4 -- "present, uncertain, negated" --> P5
    P5 --> U
```

### Sequence Diagram 1 — Symptom prediction (Arabic sentence)
```mermaid
sequenceDiagram
    actor User
    participant App as Streamlit app.py
    participant AR as arabic_layer.predict
    participant ML as Disease model
    User->>App: Arabic sentence + Predict
    App->>AR: load_arabic() (cached)
    App->>App: clean_arabic_text()
    App->>AR: predict_symptoms_vector(text)
    AR-->>App: vector (130)
    App->>App: map ML_LABELS to feature_names
    alt more than 15 symptoms
        App-->>User: Error: unreliable output
    else none detected
        App-->>User: Warning: no symptoms
    else valid
        App->>ML: predict(DataFrame)
        ML-->>App: encoded class
        App-->>User: Disease card (AR or EN)
    end
```

### Sequence Diagram 2 — X-ray analysis
```mermaid
sequenceDiagram
    actor User
    participant App as Streamlit app.py
    participant XR as xray_model
    User->>App: Upload PNG/JPG
    User->>App: Analyze
    App->>XR: load_ensemble() (cached)
    XR-->>App: nets, config
    App->>XR: predict_image(img, nets, config)
    XR-->>App: DataFrame label, score, threshold, flagged
    App-->>User: Flagged findings card
```

### Sequence Diagram 3 — Report analysis (worker process)
```mermaid
sequenceDiagram
    actor User
    participant App as Streamlit app.py
    participant W as RadWorker (client)
    participant P as radiology_worker.py (venv_rad)
    User->>App: Paste report + Analyze
    App->>W: get_rad_worker() (cached)
    W->>P: start process
    P-->>W: @@READY@@
    App->>W: analyze(text)
    W->>P: JSON line on stdin
    P-->>W: @@RESULT@@ + JSON
    W-->>App: result dict
    App->>App: show_buckets() builds summary
    App-->>User: Summary card
```

### Activity Diagram — Symptom prediction workflow
```mermaid
flowchart TD
    A([Start]) --> B{Input mode?}
    B -- Sentence --> C[Enter Arabic sentence]
    B -- Pick --> D[Select symptoms]
    C --> E[Clean text]
    E --> F[MARBERTv2 extracts symptoms]
    F --> G[Align to ML feature order]
    G --> H{Count of symptoms}
    H -- "0" --> W1[Warn: none detected]
    H -- "above 15" --> W2[Error: unreliable]
    H -- "1 to 15" --> I[Random Forest predicts]
    D --> J{Any selected?}
    J -- No --> W3[Warn: select one]
    J -- Yes --> I
    I --> K[Show disease in selected language]
    W1 --> Z([End])
    W2 --> Z
    W3 --> Z
    K --> Z
```

### State Diagram — Radiology worker lifecycle
```mermaid
stateDiagram-v2
    [*] --> NotCreated
    NotCreated --> Starting: first Analyze click
    Starting --> Ready: prints @@READY@@
    Starting --> Failed: process exits
    Ready --> Busy: analyze(text)
    Busy --> Ready: @@RESULT@@ received
    Busy --> Stopped: process exits
    Ready --> Stopped: Streamlit shutdown
    Failed --> [*]
    Stopped --> [*]
```

### Class Diagram (logical view of the modules)
```mermaid
classDiagram
    class StreamlitApp {
        +t(key) str
        +clean_arabic_text(text) str
        +disease_from_vector(vector, bundle) str
        +show_buckets(present, uncertain, negated, neg_unc)
        +finding_text(name, lang) str
        +disease_name(name, lang) str
        +xray_name(name, lang) str
    }
    class RadWorker {
        -Lock lock
        -Popen proc
        +RadWorker(python_path)
        +analyze(text) dict
    }
    class ArabicLayer {
        <<module>>
        +ML_LABELS list
        +predict_symptoms_vector(text) list
    }
    class DiseaseBundle {
        <<joblib_dict>>
        +model RandomForest
        +label_encoder LabelEncoder
        +feature_names list
    }
    class XrayModule {
        <<module>>
        +load_ensemble() tuple
        +predict_image(img, nets, config) DataFrame
    }
    class RadiologyWorker {
        <<script in venv_rad>>
        +RadGraph
        +medSpaCy
    }
    StreamlitApp --> RadWorker
    StreamlitApp --> ArabicLayer
    StreamlitApp --> DiseaseBundle
    StreamlitApp --> XrayModule
    RadWorker ..> RadiologyWorker : subprocess
```

---
## 4.7 UI/UX Design & Prototyping

### Wireframes (low fidelity)
**Screen 1 — Symptoms tab**
```
+----------------------------------------------------------+
| [+] العيادة الذكية                          [عربي] [EN]  |
| +------------------------------------------------------+ |
| |  تحليل الأعراض والأشعة والتقارير ...        (lungs)  | |
| +------------------------------------------------------+ |
|  [ الأعراض ]  [ أشعة الصدر ]  [ التقارير ]                |
| +------------------------------------------------------+ |
| | (o) جملة بالعربي   ( ) اختيار الأعراض                  | |
| | +--------------------------------------------------+ | |
| | | عندي صداع وتعب وحرارة                            | | |
| | +--------------------------------------------------+ | |
| | [ توقّع المرض ]                                      | |
| | +--------------------------------------------------+ | |
| | | المرض المتوقع:  <disease name>                   | | |
| | +--------------------------------------------------+ | |
| +------------------------------------------------------+ |
+----------------------------------------------------------+
```
**Screen 2 — Chest X-ray tab**
```
|  Upload a chest X-ray (PNG/JPG)  [ Browse files ]
|  [ thumbnail 320 px ]
|  [ Analyze ]
|  +--------------------------------------------+
|  | Flagged:  Hernia, Effusion                 |
|  +--------------------------------------------+
```
**Screen 3 — Reports tab**
```
|  Analyze a radiology report
|  +--------------------------------------------+
|  | INDICATION: ... FINDINGS: ... IMPRESSION   |
|  +--------------------------------------------+
|  [ Analyze report ]
|  +--------------------------------------------+
|  | Report summary: The report mentions ...    |
|  +--------------------------------------------+
|  > Browse pre-computed results (3677 reports)
```

### UI/UX Guidelines (taken from the implemented CSS)
| Item | Guideline |
|---|---|
| Primary colour | `#1E4C8F` (buttons, hero, active tab); hover `#163A6E` |
| Background / cards | page `#F3F7FC`; cards `#E8F0FA`; borders `#D6E0EE`, `#C5D7EE` |
| Text colour | `#14284A` (dark navy), secondary `#4B5E7C` |
| Typography | Cairo (Arabic) with Inter / Segoe UI fallback; headings bold 700 |
| Layout | Wide page, max width 1150 px, rounded corners (12–24 px), tabs for the three layers |
| Language | Arabic default; full RTL mode; English via the EN button |
| Accessibility | High contrast navy on white, light colour scheme forced, large 16–18 px text, icons with `aria-label`, finding chips differ by style (filled / tinted / outlined), not only by colour |
| Feedback | Spinners for slow loads, warnings and errors in plain language |
| Safety | Disclaimer text defined in both languages |

---
## 4.8 System Deployment & Integration

### Technology Stack
| Layer | Technology |
|---|---|
| Frontend | Streamlit (light theme in `config.toml`), custom CSS, inline SVG, Google Fonts (Cairo, Inter) |
| Backend / logic | Python 3, subprocess worker |
| Arabic NLP | TensorFlow 2.21.0, `transformers` 4.57.6, MARBERTv2, h5py, numpy |
| Disease ML | scikit-learn Random Forest, joblib, pandas |
| X-ray CV | PyTorch, torchvision (DenseNet121, ConvNeXt-Tiny), Pillow; CPU inference |
| Report NLP | RadGraph 0.1.18, medSpaCy 1.3.1, spaCy 3.8.14, `transformers` 4.43.4, pandas 2.2.2, numpy 2.0.2, pypdf |
| Storage | Files (joblib, JSON, `.pth`, weights); Google Drive for large assets |
| Source control | GitHub: nhahub/NHA-5-064 |
| Planned | MLflow, Hugging Face, Azure |

### Deployment Diagram
```mermaid
flowchart TB
    subgraph CL["Client"]
        BR["Web browser"]
    end
    subgraph HOST["Host machine (Windows/Linux)"]
        subgraph PROC1["Process 1: Streamlit (main venv)"]
            APP["app.py"]
            M1["MARBERTv2 weights"]
            M2["Random Forest joblib"]
            M3["E6 and E7 PyTorch weights"]
        end
        subgraph PROC2["Process 2: radiology_worker.py (venv_rad)"]
            RG["RadGraph + medSpaCy"]
        end
        JS[("radiology/ JSON")]
    end
    GD[("Google Drive: full project folder")]
    GH[("GitHub: source code and docs")]
    BR -- "HTTP :8501" --> APP
    APP -- "stdin/stdout" --> RG
    APP --> M1
    APP --> M2
    APP --> M3
    APP --> JS
    GD -. "download models and data" .-> HOST
    GH -. "clone" .-> HOST
```

### Component Diagram
```mermaid
flowchart LR
    UI["UI component (app.py)"]
    I18N["i18n component (T dict, RAD_AR, AR_DISEASE)"]
    NLP["Arabic NLP component"]
    ML["Disease model component"]
    CV["X-ray component"]
    RAD["Report component (worker)"]
    SUM["Summary builder (show_buckets)"]
    UI --> I18N
    UI --> NLP
    NLP --> ML
    UI --> ML
    UI --> CV
    UI --> RAD
    RAD --> SUM
    SUM --> I18N
```

---
## 4.9 Additional Deliverables

### API Documentation (internal interfaces — the system exposes no public REST API)
| Interface | Signature | Description |
|---|---|---|
| `arabic_layer.predict.predict_symptoms_vector(text)` | `str → list[int]` (length 130) | Multi-hot symptom vector, order = `ML_LABELS` |
| `arabic_layer.predict.ML_LABELS` | `list[str]` | Symptom names in model order |
| `xray_model.load_ensemble()` | `→ (nets, config)` | Loads E6 + E7 and thresholds |
| `xray_model.predict_image(img, nets, config)` | `PIL.Image → DataFrame` | Columns `label`, `score`, `threshold`, `flagged`, sorted by score (descending) |
| `xray_model.build_model(arch, n_labels)` | `str, int → nn.Module` | `densenet121` or `convnext_tiny` with a 14-logit head |
| Disease bundle | `joblib.load(...) → dict` | Keys `model`, `label_encoder`, `feature_names` |
| Report worker request | one JSON line on stdin: `{"text": "<report>"}` | Sent by `RadWorker.analyze` |
| Report worker response | stdout line `@@RESULT@@<json>` | JSON has `summary` with `present`, `uncertain`, `negated`, `negated_and_uncertain`, or `error` |
| Worker ready signal | stdout line `@@READY@@` | Worker finished loading models |

### Testing & Validation
See [`../06_testing/6_testing_qa.md`](../06_testing/6_testing_qa.md): unit, integration and user-acceptance plan.

### Deployment Strategy
| Aspect | Current | Recommended next |
|---|---|---|
| Hosting | Local Streamlit run; code on GitHub; assets on Google Drive | Azure App Service / Container Apps |
| Pipeline | Manual | GitHub Actions: lint, tests, Docker build |
| Environments | Two virtual environments | Two Docker containers (app + report service) or one FastAPI report service |
| Model storage | Google Drive | Hugging Face Hub, versioned |
| Tracking | Notebook outputs | MLflow |
| Scaling | Single user | Move X-ray inference to GPU container; keep the report worker as a separate scalable service |
