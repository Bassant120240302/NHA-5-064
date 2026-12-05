"""Pure text helpers: Arabic cleaning, name translation and report-summary wording.

Nothing here imports Streamlit, torch or model files, so it is fast to import and easy to test.
"""
import re
from html import escape

import pandas as pd

from .i18n import (AR_DISEASE, AR_XRAY, RAD_AR, SIZE_AR, SIDE_AR, IGNORE_W)

def norm(s):
    return re.sub(r"[^a-z]", "", str(s).lower())


def disease_name(name, lang):
    if lang != "ar":
        return name
    n = norm(name)
    for key, ar in AR_DISEASE:
        if key in n:
            return f"{ar} ({name})"
    return name


def xray_name(name, lang):
    if lang != "ar":
        return name
    ar = AR_XRAY.get(norm(name))
    return f"{ar} ({name})" if ar else name


def clean_arabic_text(text):
    """Same cleaning used when MARBERT was trained."""
    text = str(text)
    text = re.sub(r"[\u064B-\u065F\u0670]", "", text)
    text = text.replace("ـ", "")
    text = re.sub(r"[أإآ]", "ا", text)
    text = text.replace("ى", "ي")
    return re.sub(r"\s+", " ", text).strip()


def finding_text(name, lang):
    raw = " ".join(str(name).split())
    if lang != "ar":
        return escape(raw)
    words = re.findall(r"[a-z]+", raw.lower())
    hit = None
    for n in (3, 2, 1):
        for i in range(len(words) - n + 1):
            key = " ".join(words[i:i + n])
            if key in RAD_AR:
                hit = (i, n, RAD_AR[key])
                break
        if hit:
            break
    if not hit:
        return "<bdi>%s</bdi>" % escape(raw)
    i, n, (noun, gender) = hit
    k = 0 if gender == "m" else 1
    parts = [noun]
    parts += [SIZE_AR[w][k] for w in words if w in SIZE_AR]
    parts += [SIDE_AR[w][k] for w in words if w in SIDE_AR]
    out = " ".join(parts)
    rest = [w for j, w in enumerate(words)
            if not (i <= j < i + n) and w not in SIZE_AR and w not in SIDE_AR and w not in IGNORE_W]
    if rest:
        out += " <bdi>(%s)</bdi>" % escape(raw)
    return out


def join_items(items, lang):
    if len(items) == 1:
        return items[0]
    if lang == "ar":
        head = "، ".join(items[:-2] + [items[-2]]) if len(items) > 2 else items[0]
        return head + (" و" if len(items) == 2 else "، و") + items[-1]
    return ", ".join(items[:-1]) + " and " + items[-1]


def as_list(v):
    if isinstance(v, list):
        return v
    return [] if v in (None, "") or (isinstance(v, float) and pd.isna(v)) else [str(v)]
