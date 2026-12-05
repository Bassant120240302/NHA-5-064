"""Unit tests for src/text_utils.py and src/i18n.py (pure helpers, no models needed)."""
import re

from src.i18n import AR_DISEASE, AR_XRAY, T
from src.text_utils import (as_list, clean_arabic_text, disease_name, finding_text,
                            join_items, norm, xray_name)


# ---------- clean_arabic_text ----------
def test_clean_removes_diacritics_and_tatweel():
    assert clean_arabic_text("عَنْدِي صُـداع") == "عندي صداع"


def test_clean_unifies_alef_and_yaa():
    assert clean_arabic_text("أنا إيمان آسف على") == "انا ايمان اسف علي"


def test_clean_trims_spaces():
    assert clean_arabic_text("  عندي    صداع  ") == "عندي صداع"


# ---------- norm / names ----------
def test_norm_keeps_lowercase_letters_only():
    assert norm("Peptic ulcer diseae-1") == "pepticulcerdiseae"


def test_disease_name_english_unchanged():
    assert disease_name("Malaria", "en") == "Malaria"


def test_disease_name_arabic_translation():
    assert disease_name("Malaria", "ar") == "الملاريا (Malaria)"


def test_disease_name_unknown_falls_back():
    assert disease_name("Unknownitis", "ar") == "Unknownitis"


def test_hepatitis_variants_are_distinct():
    assert "A" in disease_name("hepatitis A", "ar")
    assert "B" in disease_name("Hepatitis B", "ar")


def test_xray_name_arabic():
    assert xray_name("Pleural_Thickening", "ar").startswith("سماكة جنبية")
    assert xray_name("Hernia", "en") == "Hernia"


# ---------- report text helpers ----------
def test_finding_text_english_is_escaped():
    assert finding_text("small <b> effusion", "en") == "small &lt;b&gt; effusion"


def test_finding_text_arabic_gender_agreement():
    out = finding_text("small left pleural effusion", "ar")
    assert out.startswith("انصباب جنبي")
    assert "صغير" in out and "أيسر" in out


def test_finding_text_unknown_term_kept_in_bdi():
    assert finding_text("zzz finding", "ar") == "<bdi>zzz finding</bdi>"


def test_join_items_english():
    assert join_items(["a"], "en") == "a"
    assert join_items(["a", "b"], "en") == "a and b"
    assert join_items(["a", "b", "c"], "en") == "a, b and c"


def test_as_list_handles_none_and_scalars():
    assert as_list(None) == [] and as_list("") == [] and as_list("x") == ["x"]
    assert as_list(["x", "y"]) == ["x", "y"]


# ---------- translation tables ----------
def test_every_ml_disease_keyword_is_lowercase_letters():
    for key, _ in AR_DISEASE:
        assert re.fullmatch(r"[a-z]+", key)


def test_xray_translation_table_covers_14_labels():
    assert len(AR_XRAY) == 14


def test_ui_languages_have_identical_keys():
    assert set(T["en"]) == set(T["ar"])


def test_disclaimer_defined_in_both_languages():
    assert T["en"]["disclaimer"] and T["ar"]["disclaimer"]
