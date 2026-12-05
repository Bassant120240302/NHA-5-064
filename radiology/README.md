# radiology/

Pre-computed results of the report-understanding layer (RadGraph + medSpaCy) on 3,677 Indiana chest X-ray reports.

| File | Content |
|---|---|
| `report_level_summary.json` | One row per report: `radgraph_report_id`, `uid`, `report_label`, `total_entities`, and lists of present / uncertain / negated / negated-and-uncertain findings |
| `structured_findings.json` | 45,720 finding rows with `finding_status`, `is_negated`, `is_uncertain`, `context_modifiers` |
