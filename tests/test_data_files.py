"""Consistency checks for the data files shipped in the repository."""
import json
from collections import Counter

from src.config import RADIOLOGY_DIR, XRAY_DIR
from src.styles import build_css


def test_report_summary_has_3677_reports():
    data = json.loads((RADIOLOGY_DIR / "report_level_summary.json").read_text(encoding="utf-8"))
    assert len(data) == 3677
    assert len({r["uid"] for r in data}) == 3677
    assert Counter(r["report_label"] for r in data) == {"normal": 2570, "abnormal": 1107}


def test_structured_findings_status_counts():
    data = json.loads((RADIOLOGY_DIR / "structured_findings.json").read_text(encoding="utf-8"))
    assert Counter(r["finding_status"] for r in data) == {
        "PRESENT": 26977, "NEGATED": 18208, "UNCERTAIN": 425, "NEGATED_AND_UNCERTAIN": 110}


def test_xray_config_has_14_labels_with_thresholds():
    cfg = json.loads((XRAY_DIR / "config.json").read_text())
    assert len(cfg["labels"]) == 14
    assert len(cfg["thresholds"]) == 14
    assert all(0 < v < 1 for v in cfg["thresholds"].values()) if isinstance(cfg["thresholds"], dict) \
        else all(0 < v < 1 for v in cfg["thresholds"])


def test_build_css_rtl_only_for_arabic():
    assert "direction" in build_css("ar").lower()
    assert build_css("ar") != build_css("en")
