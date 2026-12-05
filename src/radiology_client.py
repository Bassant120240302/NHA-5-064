"""Client for the radiology worker (uses venv_rad locally, lightweight analyzer on cloud)."""
import json
import re
import subprocess
import threading
from pathlib import Path

from .config import RADIOLOGY_DIR, RADIOLOGY_VENV, RADIOLOGY_WORKER

def rad_python():
    win = RADIOLOGY_VENV / "Scripts" / "python.exe"
    nix = RADIOLOGY_VENV / "bin" / "python"
    if win.exists():
        return win
    if nix.exists():
        return nix
    return "builtin"

class RadWorker:
    """Runs venv_rad subprocess if available, otherwise uses lightweight clinical parser."""

    def __init__(self, python_path):
        self.builtin = (python_path == "builtin")
        if not self.builtin:
            self.lock = threading.Lock()
            self.proc = subprocess.Popen(
                [str(python_path), str(RADIOLOGY_WORKER)],
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=None,
                text=True, encoding="utf-8", bufsize=1,
            )
            for line in self.proc.stdout:
                if line.startswith("@@READY@@"):
                    return
            raise RuntimeError("Radiology worker stopped while starting.")

    def analyze(self, text):
        if self.builtin:
            return self._analyze_lightweight(text)
        with self.lock:
            if self.proc.poll() is not None:
                raise RuntimeError("Radiology worker is not running.")
            self.proc.stdin.write(json.dumps({"text": text}, ensure_ascii=False) + "\n")
            self.proc.stdin.flush()
            for line in self.proc.stdout:
                if line.startswith("@@RESULT@@"):
                    return json.loads(line[len("@@RESULT@@"):])
        raise RuntimeError("Radiology worker stopped unexpectedly.")

    def _analyze_lightweight(self, text):
        # 1. Check pre-computed reports in models/radiology/
        norm_in = re.sub(r"\s+", " ", text.strip().lower())
        for fname in ("report_level_summary.json", "structured_findings.json"):
            fpath = RADIOLOGY_DIR / fname
            if fpath.exists():
                try:
                    data = json.loads(fpath.read_text(encoding="utf-8"))
                    records = data if isinstance(data, list) else data.values()
                    for rec in records:
                        if isinstance(rec, dict) and "text" in rec:
                            if re.sub(r"\s+", " ", rec["text"].strip().lower()) == norm_in:
                                if "summary" in rec:
                                    return {"findings": rec.get("findings", []), "summary": rec["summary"]}
                except Exception:
                    pass

        # 2. Fast sentence-level clinical finding + negation/uncertainty extraction
        terms = [
            "pleural effusion", "consolidation", "pneumonia", "pneumothorax",
            "cardiomegaly", "edema", "atelectasis", "infiltrate", "infiltration",
            "nodule", "mass", "emphysema", "fibrosis", "fracture", "effusion",
            "opacity", "opacities", "lesion", "calcification", "scarring",
            "congestion", "hyperinflation", "thickening", "hernia",
        ]
        neg_cues = ("no ", "without ", "free of ", "ruled out", "negative for ", "absent", "denies", "resolved")
        unc_cues = ("possible", "possibly", "probable", "probably", "suspect", "suspicious", "may represent", "cannot exclude", "questionable", "likely", "differential")

        present, uncertain, negated, findings = [], [], [], []
        for sent in re.split(r"[.\n;]+", text):
            s_low = sent.strip().lower()
            if not s_low:
                continue
            for term in terms:
                if re.search(rf"\b{re.escape(term)}\b", s_low):
                    # Check cues appearing before the term in the clause
                    prefix = s_low.split(term)[0]
                    is_neg = any(c in prefix for c in neg_cues)
                    is_unc = any(c in prefix for c in unc_cues)
                    if is_neg:
                        status = "NEGATED"
                        if term not in negated:
                            negated.append(term)
                    elif is_unc:
                        status = "UNCERTAIN"
                        if term not in uncertain:
                            uncertain.append(term)
                    else:
                        status = "PRESENT"
                        if term not in present:
                            present.append(term)
                    findings.append({"finding": term, "radgraph_label": "OBS-DP", "status": status})

        return {
            "findings": findings,
            "summary": {
                "present": present,
                "uncertain": uncertain,
                "negated": negated,
                "negated_and_uncertain": [],
            },
        }
