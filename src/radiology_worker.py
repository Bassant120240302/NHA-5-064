"""
Live radiology-report analysis (RadGraph + medSpaCy).

Runs in its OWN virtual environment (venv_rad) because RadGraph needs
transformers==4.43.4, which conflicts with the Arabic model's transformers.
The Streamlit app starts this file as a subprocess and talks to it through
stdin/stdout: one JSON line in -> one JSON line out.
"""
import os
os.environ["USE_TORCH"] = "1"
os.environ["USE_TF"] = "0"

import json
import re
import sys

OBS_LABELS = {"OBS-DP", "OBS-DA", "OBS-U"}


def clean_text(t):
    """Same conservative cleaning used in the NLP notebook."""
    t = str(t)
    t = re.sub(r"[ \t]{2,}", " ", t)
    t = re.sub(r"[ \t]+([.,;:])", r"\1", t)
    t = re.sub(r"\.{2,}", ".", t)
    t = re.sub(r"\n[ \t]*\n+", "\n\n", t)
    return t.strip()


def status_of(negated, uncertain):
    if negated and uncertain:
        return "NEGATED_AND_UNCERTAIN"
    if negated:
        return "NEGATED"
    if uncertain:
        return "UNCERTAIN"
    return "PRESENT"


def analyze(text, radgraph_fn, med_nlp):
    """Same logic as the notebook: RadGraph entities -> medSpaCy context."""
    from spacy.tokens import Doc, Span

    text = clean_text(text)
    if not text:
        return {"findings": [], "summary": {}}

    prediction = radgraph_fn([text])["0"]
    report_text = prediction["text"]

    # exactly the same tokenization as RadGraph
    doc = Doc(med_nlp.vocab, words=report_text.split())
    doc = med_nlp.get_pipe("medspacy_pyrush")(doc)

    spans, label_by_span = [], {}
    for ent in prediction["entities"].values():
        if ent["label"] not in OBS_LABELS:
            continue
        start, end = int(ent["start_ix"]), int(ent["end_ix"])
        span = doc[start:end + 1]
        if span.text != ent["tokens"]:
            continue
        spans.append(Span(doc, start, end + 1, label="FINDING"))
        label_by_span[(start, end + 1)] = ent["label"]

    # remove overlapping spans
    spans.sort(key=lambda s: (s.start, s.end))
    kept = []
    for s in spans:
        if kept and s.start < kept[-1].end:
            continue
        kept.append(s)
    doc.ents = kept

    doc = med_nlp.get_pipe("medspacy_context")(doc)

    findings = []
    for ent in doc.ents:
        findings.append({
            "finding": ent.text,
            "radgraph_label": label_by_span[(ent.start, ent.end)],
            "status": status_of(ent._.is_negated, ent._.is_uncertain),
        })

    def uniq(status):
        vals = [f["finding"] for f in findings if f["status"] == status]
        return list(dict.fromkeys(vals))

    summary = {
        "present": uniq("PRESENT"),
        "uncertain": uniq("UNCERTAIN"),
        "negated": uniq("NEGATED"),
        "negated_and_uncertain": uniq("NEGATED_AND_UNCERTAIN"),
    }
    return {"findings": findings, "summary": summary}


def main():
    # Libraries print to stdout; keep the real stdout only for our protocol.
    real_out = sys.stdout
    sys.stdout = sys.stderr

    import medspacy
    from radgraph import RadGraph

    radgraph = RadGraph(model_type="radgraph")
    med_nlp = medspacy.load()

    real_out.write("@@READY@@\n")
    real_out.flush()

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            text = json.loads(line)["text"]
            result = analyze(text, radgraph, med_nlp)
        except Exception as exc:  # report the error instead of dying
            result = {"error": f"{type(exc).__name__}: {exc}"}
        real_out.write("@@RESULT@@" + json.dumps(result, ensure_ascii=False) + "\n")
        real_out.flush()


if __name__ == "__main__":
    main()
