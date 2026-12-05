"""Unit tests for the pure helper functions of app.py.

app.py builds a Streamlit page when imported, so these tests load only the
helper functions and constant tables from its source using `ast`
(no Streamlit, torch or model files are needed).
Run from the repository root:  pytest tests/ -v
"""
import ast
import re
from pathlib import Path

import pytest

APP = Path(__file__).resolve().parents[1] / "app.py"
WANTED_FUNCS = {"norm", "disease_name", "xray_name", "clean_arabic_text",
                "finding_text", "join_items", "as_list"}
WANTED_VARS = {"AR_DISEASE", "AR_XRAY", "RAD_AR", "SIZE_AR", "SIDE_AR", "IGNORE_W", "DROP_W"}


def _load_helpers():
    tree = ast.parse(APP.read_text(encoding="utf-8"))
    body = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in WANTED_FUNCS:
            body.append(node)
        elif isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id in WANTED_VARS for t in node.targets):
            body.append(node)
    ns = {"re": re}
    import pandas as pd  # used by as_list
    ns["pd"] = pd
    exec(compile(ast.Module(body=body, type_ignores=[]), str(APP), "exec"), ns)
    return ns


H = _load_helpers()


# ---------- clean_arabic_text ----------
def test_clean_removes_diacritics_and_tatweel():
    assert H["clean_arabic_text"]("عَنْدِي صُـداع") == "عندي صداع"


def test_clean_unifies_alef_and_yaa():
    assert H["clean_arabic_text"]("أنا إيمان آسف على") == "انا ايمان اسف علي"


def test_clean_trims_spaces():
    assert H["clean_arabic_text"]("  عندي    صداع  ") == "عندي صداع"


# ---------- norm / names ----------
def test_norm_keeps_lowercase_letters_only():
    assert H["norm"]("Peptic ulcer diseae-1") == "pepticulcerdiseae"


def test_disease_name_english_unchanged():
    assert H["disease_name"]("Malaria", "en") == "Malaria"


def test_disease_name_arabic_translation():
    assert H["disease_name"]("Malaria", "ar") == "الملاريا (Malaria)"


def test_disease_name_unknown_falls_back():
    assert H["disease_name"]("Unknownitis", "ar") == "Unknownitis"


def test_hepatitis_variants_are_distinct():
    assert "A" in H["disease_name"]("hepatitis A", "ar")
    assert "B" in H["disease_name"]("Hepatitis B", "ar")


def test_xray_name_arabic():
    assert H["xray_name"]("Pleural_Thickening", "ar").startswith("سماكة جنبية")
    assert H["xray_name"]("Hernia", "en") == "Hernia"


# ---------- report text helpers ----------
def test_finding_text_english_is_escaped():
    assert H["finding_text"]("small <b> effusion", "en") == "small &lt;b&gt; effusion"


def test_finding_text_arabic_gender_agreement():
    out = H["finding_text"]("small left pleural effusion", "ar")
    assert out.startswith("انصباب جنبي")          # masculine noun
    assert "صغير" in out and "أيسر" in out        # masculine adjectives


def test_finding_text_unknown_term_kept_in_bdi():
    assert H["finding_text"]("zzz finding", "ar") == "<bdi>zzz finding</bdi>"


def test_join_items_english():
    j = H["join_items"]
    assert j(["a"], "en") == "a"
    assert j(["a", "b"], "en") == "a and b"
    assert j(["a", "b", "c"], "en") == "a, b and c"


def test_as_list_handles_none_and_scalars():
    a = H["as_list"]
    assert a(None) == [] and a("") == [] and a("x") == ["x"] and a(["x", "y"]) == ["x", "y"]


def test_every_ml_disease_keyword_is_lowercase_letters():
    for key, _ in H["AR_DISEASE"]:
        assert re.fullmatch(r"[a-z]+", key)


def test_xray_translation_table_covers_14_labels():
    assert len(H["AR_XRAY"]) == 14
