"""Smart Clinic - Streamlit application (entry point).

Run:  streamlit run app.py

Three tabs: Symptoms (Arabic NLP + disease model), Chest X-ray (CNN ensemble) and
Reports (RadGraph + medSpaCy worker running in its own virtual environment).
All reusable logic lives in the `src/` package; this file only builds the page.
"""
import os
os.environ["USE_TORCH"] = "0"
os.environ["USE_TF"] = "1"

import gc
import json
import re
import subprocess
import sys
import tempfile

import joblib
import pandas as pd
import streamlit as st
from PIL import Image

from src.config import DISEASE_MODEL, RADIOLOGY_DIR
from src.i18n import DROP_W, SAMPLE_REPORT, T
from src.radiology_client import RadWorker, rad_python
from src.styles import ICON_REP, ICON_SYM, ICON_XR, LUNG, MARK, build_css
from src.text_utils import (as_list, clean_arabic_text, disease_name, finding_text,
                            join_items, xray_name)

st.set_page_config(page_title="Smart Clinic", page_icon="🩺", layout="wide")

# ====================== language switch + style ======================
st.session_state.setdefault("lang", "ar")


def set_lang(code):
    st.session_state["lang"] = code


lang = st.session_state["lang"]


def t(k, **kw):
    return T[lang][k].format(**kw) if kw else T[lang][k]


st.markdown(build_css(lang), unsafe_allow_html=True)

# ---------- illustrations (inline SVG) ----------


def ill(icon, text):
    st.markdown('<div class="ill"><span class="ico">%s</span><span class="t">%s</span></div>' % (icon, text),
                unsafe_allow_html=True)


def result_card(key, value):
    st.markdown('<div class="card"><div class="k">%s</div><div class="v">%s</div></div>' % (key, value),
                unsafe_allow_html=True)


def chips(label, items, cls):
    inner = "".join('<span class="chip %s">%s</span>' % (cls, i) for i in items) if items else "-"
    st.markdown('<div class="colh">%s</div>%s' % (label, inner), unsafe_allow_html=True)


# ---------- header: logo + language buttons ----------
c_logo, c_ar, c_en = st.columns([6, 1, 1])
with c_logo:
    st.markdown('<div class="logo"><span class="mark">%s</span><span>%s</span></div>' % (MARK, t("title")),
                unsafe_allow_html=True)
with c_ar:
    st.button("عربي", key="b_ar", on_click=set_lang, args=("ar",))
with c_en:
    st.button("EN", key="b_en", on_click=set_lang, args=("en",))

st.markdown('<div class="hero"><div><h1>%s</h1><p>%s</p></div>%s</div>'
            % (t("hero_h"), t("hero_p"), LUNG), unsafe_allow_html=True)
st.caption(t("disclaimer"))

# ====================== cached resources and loaders ======================


@st.cache_resource
def load_disease_bundle():
    return joblib.load(DISEASE_MODEL)


@st.cache_data
def load_json(name):
    return json.loads((RADIOLOGY_DIR / name).read_text(encoding="utf-8"))


def disease_from_vector(vector, bundle):
    feats = bundle["feature_names"]
    x = pd.DataFrame([list(vector)], columns=feats)
    enc = bundle["label_encoder"]
    return enc.inverse_transform(bundle["model"].predict(x))[0]


def show_probs(vector, bundle, k=3):
    """Small caption with the model's top-k probabilities (helps to see if it is stuck)."""
    try:
        model = bundle["model"]
        x = pd.DataFrame([list(vector)], columns=bundle["feature_names"])
        p = model.predict_proba(x)[0]
        enc = bundle["label_encoder"]
        top = p.argsort()[::-1][:k]
        names = [enc.inverse_transform([model.classes_[i]])[0] for i in top]
    except Exception:
        return
    label = "الاحتمالات" if lang == "ar" else "Probabilities"
    st.caption(label + ": " + " | ".join("%s %.0f%%" % (disease_name(n, lang), p[i] * 100)
                                          for n, i in zip(names, top)))


tab1, tab2, tab3 = st.tabs([t("tab1"), t("tab2"), t("tab3")])

# ====================== Tab 1: symptoms ======================
with tab1:
    ill(ICON_SYM, t("ill1"))
    bundle = load_disease_bundle()
    feats = bundle["feature_names"]
    mode = st.radio("mode", ["sentence", "pick"], horizontal=True, label_visibility="collapsed",
                    format_func=lambda v: t(v), key="mode")

    if mode == "sentence":
        text = st.text_area(t("write_symptoms"), "عندي صداع وتعب وحرارة", key="ar_text")
        if st.button(t("predict"), key="ar", type="primary"):
            with st.spinner(t("loading_ar")):
                res_proc = subprocess.run(
                    [sys.executable, "scripts/arabic_worker.py", clean_arabic_text(text)],
                    capture_output=True,
                    text=True,
                )
                gc.collect()
                if res_proc.returncode != 0:
                    st.error(res_proc.stderr or res_proc.stdout)
                    st.stop()
                payload = None
                for line in res_proc.stdout.splitlines():
                    if line.startswith("@@VEC@@"):
                        payload = json.loads(line[len("@@VEC@@"):])
                        break
                if payload is None:
                    st.error("Failed to parse Arabic symptom prediction.")
                    st.stop()

            by_name = dict(zip(payload["labels"], payload["vec"]))
            ordered = [int(by_name.get(f, 0)) for f in feats]
            found = [f for f, v in zip(feats, ordered) if v]
            if len(found) > 15:
                st.error(t("unreliable", n=len(found)))
            elif not found:
                st.warning(t("none_detected"))
            else:
                result_card(t("pred_disease"), disease_name(disease_from_vector(ordered, bundle), lang))
    else:
        label_to_feat = {f.replace("_", " ").title(): f for f in feats}
        chosen = st.multiselect(t("symptoms_label"), sorted(label_to_feat))
        if st.button(t("predict"), key="pick", type="primary"):
            if not chosen:
                st.warning(t("select_one"))
            else:
                sel = {label_to_feat[c] for c in chosen}
                vec = [1 if f in sel else 0 for f in feats]
                pred = disease_from_vector(vec, bundle)
                result_card(t("pred_disease"), disease_name(pred, lang))


# ====================== Tab 2: X-ray ======================
with tab2:
    ill(ICON_XR, t("ill2"))
    up = st.file_uploader(t("upload_xray"), type=["png", "jpg", "jpeg"])
    if up is not None:
        img = Image.open(up)
        st.image(img, width=320)
        if st.button(t("analyze"), key="xr", type="primary"):
            with st.spinner(t("running")):
                with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
                    tmp_path = tmp.name
                    img.save(tmp_path)
                try:
                    res_proc = subprocess.run(
                        [sys.executable, "scripts/xray_worker.py", tmp_path],
                        capture_output=True,
                        text=True,
                    )
                    if res_proc.returncode != 0:
                        st.error(res_proc.stderr or res_proc.stdout)
                        st.stop()
                    flagged_raw = json.loads(res_proc.stdout)["flagged"]
                finally:
                    if os.path.exists(tmp_path):
                        os.remove(tmp_path)
                    gc.collect()
            flagged = [xray_name(x, lang) for x in flagged_raw]
            sep = "، " if lang == "ar" else ", "
            result_card(t("flagged_h"), sep.join(flagged) if flagged else t("nothing"))


# ====================== Tab 3: reports ======================


def show_buckets(present, uncertain, negated=None, neg_unc=None):
    """Paragraph summary of what the report states, considers possible, rules out, or doubts."""
    def prep(items):
        seen, out = set(), []
        for it in as_list(items):
            if all(w in DROP_W for w in re.findall(r"[a-z]+", str(it).lower())):
                continue
            txt = finding_text(it, lang)
            if txt not in seen:
                seen.add(txt)
                out.append(txt)
        return out
    pres, unc, neg, nu = prep(present), prep(uncertain), prep(negated), prep(neg_unc)
    sentences = []
    if pres:
        sentences.append(t("s_present", items=join_items(pres, lang)))
    elif not unc and (neg or nu):
        sentences.append(t("s_none"))
    if unc:
        sentences.append(t("s_unc" if pres else "s_unc_only", items=join_items(unc, lang)))
    if neg:
        sentences.append(t("s_neg", items=join_items(neg, lang)))
    if nu:
        sentences.append(t("s_negunc", items=join_items(nu, lang)))
    body = " ".join(sentences) if sentences else t("s_none")
    st.markdown('<div class="card"><div class="k">%s</div><div class="para">%s</div></div>'
                % (t("report_summary"), body), unsafe_allow_html=True)


with tab3:
    ill(ICON_REP, t("ill3"))
    st.subheader(t("report_h"))
    report = st.text_area(t("report_in"), SAMPLE_REPORT, height=190, key="rad_text")
    if st.button(t("analyze_report"), key="rad", type="primary"):
        if not report.strip():
            st.warning(t("paste_first"))
        else:
            try:
                with st.spinner(t("running")):
                    py = rad_python()
                    if py is None:
                        st.info("Radiology worker is unavailable.")
                        st.stop()
                    worker = RadWorker(py)
                    try:
                        out = worker.analyze(report)
                    finally:
                        if getattr(worker, "proc", None) is not None:
                            worker.proc.terminate()
                            worker.proc.wait(timeout=5)
                        gc.collect()

                if "error" in out:
                    st.error(out["error"])
                else:
                    s = out.get("summary", {})
                    show_buckets(
                        s.get("present"),
                        s.get("uncertain"),
                        s.get("negated"),
                        s.get("negated_and_uncertain"),
                    )

                    def clean_chips(items):
                        seen, res = set(), []
                        for it in as_list(items):
                            if all(w in DROP_W for w in re.findall(r"[a-z]+", str(it).lower())):
                                continue
                            txt = finding_text(it, lang)
                            if txt not in seen:
                                seen.add(txt)
                                res.append(txt)
                        return res

                    rows = [
                        (
                            T[lang].get("present", "الموجود" if lang == "ar" else "Present"),
                            clean_chips(s.get("present")),
                            "#e6f4ea",
                            "#137333",
                        ),
                        (
                            T[lang].get("uncertain", "غير مؤكد" if lang == "ar" else "Uncertain"),
                            clean_chips(s.get("uncertain")),
                            "#fef7e0",
                            "#b06000",
                        ),
                        (
                            T[lang].get("negated", "المنفي" if lang == "ar" else "Negated"),
                            clean_chips(s.get("negated")),
                            "#fce8e6",
                            "#c5221f",
                        ),
                    ]

                    html_rows = ""
                    for idx, (label, items, bg, fg) in enumerate(rows):
                        border = "border-bottom: 1px solid #e6ecf2;" if idx < len(rows) - 1 else ""
                        if items:
                            badges = "".join(
                                f'<span style="display:inline-block;background:{bg};color:{fg};'
                                f'padding:4px 12px;border-radius:999px;font-size:0.9rem;'
                                f'font-weight:600;margin:3px 4px;">{item}</span>'
                                for item in items
                            )
                        else:
                            badges = '<span style="color:#8899a6;font-size:0.9rem;">—</span>'

                        html_rows += (
                            f'<div style="display:flex;align-items:center;justify-content:space-between;'
                            f'padding:12px 4px;{border}gap:16px;flex-wrap:wrap;">'
                            f'<span style="font-weight:700;color:#1e293b;min-width:140px;">{label}</span>'
                            f'<div style="flex:1;">{badges}</div>'
                            f'</div>'
                        )

                    st.markdown(
                        f'<div class="card" style="margin-top:12px;padding:10px 20px;">{html_rows}</div>',
                        unsafe_allow_html=True,
                    )
            except Exception as e:
                st.error(f"Error analyzing report: {e}")
