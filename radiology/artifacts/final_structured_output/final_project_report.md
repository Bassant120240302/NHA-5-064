
# Medical Radiology Report Understanding System
## DEPI AI & Data Science Graduation Project

### 1. Project Overview

This project develops an NLP pipeline to transform unstructured
chest X-ray radiology reports into structured medical information.

The system identifies medical entities, extracts relations,
and analyzes contextual information such as negation and uncertainty.

### 2. Dataset

- Dataset: Indiana University Chest X-rays (Open-i).
- Processed reports: 3,677.
- Normal reports: 2,570.
- Abnormal reports: 1,107.

### 3. NLP Pipeline

1. Dataset loading and exploration.
2. Text cleaning and preprocessing.
3. Duplicate analysis.
4. Medical entity extraction using RadGraph.
5. Medical relation extraction using RadGraph.
6. Negation and uncertainty analysis using medSpaCy.
7. Structured finding generation.
8. Report-level summarization.

### 4. Results

- Reports processed: 3,677.
- Extracted entity records: 45,720.
- Extracted relation records: 53,406.
- Average extracted entities per report: 12.43.
- Reports with at least one extracted entity: 3,677.

Finding context status distribution:

- Present: 26,977.
- Negated: 18,208.
- Uncertain: 425.
- Negated and uncertain: 110.

### 5. Generated Artifacts

The project generates:

- Entity extraction results.
- Relation extraction results.
- Context analysis results.
- Structured findings in CSV and JSON.
- Report-level summaries in CSV and JSON.
- Evaluation statistics.
- Visualization figures.

### 6. Qualitative Evaluation

Representative normal and abnormal reports were inspected.

The pipeline successfully identifies multiple medical entities
and some negated findings.

However, qualitative inspection revealed contextual scope errors.
Some findings in later sentences or the impression section were
incorrectly assigned negation or uncertainty.

Therefore, the current context extraction results require
further validation and correction.


### 7. Conclusion

The project demonstrates an end-to-end prototype for medical
radiology report information extraction.

It transforms thousands of unstructured reports into structured
entity, relation, and contextual records.

The results establish a foundation for further development,
evaluation, and deployment as a research decision-support prototype.
