"""CSS and inline SVG assets for the Streamlit page."""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&family=Inter:wght@400;600;700&display=swap');
html, body, .stApp, .stApp * {font-family: 'Cairo','Inter','Segoe UI',sans-serif;}
span[data-testid="stIconMaterial"], .material-icons, .material-symbols-rounded,
[class*="material-symbols"], [data-testid="stIconMaterial"] * {
    font-family: 'Material Symbols Rounded','Material Icons' !important;
    direction: ltr !important; letter-spacing: normal !important;
}
[data-testid="stFileUploader"], [data-testid="stFileUploaderDropzone"] {direction:ltr; text-align:left;}
[data-testid="stFileUploaderDropzone"] {gap:12px; flex-wrap:wrap;}
[data-testid="stFileUploaderDropzone"] button {white-space:nowrap; flex-shrink:0;}
[data-testid="stExpander"] summary {display:flex; align-items:center; gap:10px;}
[data-testid="stExpander"] summary p {margin:0;}
.stApp {background:#F3F7FC;}
html, body, .stApp {color-scheme: light !important;}
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {background:#F3F7FC !important; color:#14284A;}
.stApp p, .stApp label, .stApp li, .stApp h1, .stApp h2, .stApp h3, .stApp h4,
[data-testid="stWidgetLabel"] *, [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * {color:#14284A;}
[data-testid="stHeader"] *, [data-testid="stToolbar"] * {color:#14284A !important;}
textarea, input, [data-baseweb="select"] > div, [data-baseweb="textarea"], [data-baseweb="base-input"] {
    background:#fff !important; color:#14284A !important; -webkit-text-fill-color:#14284A;}
[data-baseweb="tag"] {background:#E8F0FA !important;}
[data-baseweb="tag"] * {color:#14284A !important;}
[data-baseweb="popover"] [data-baseweb="menu"], [data-baseweb="popover"] ul {background:#fff !important;}
[data-baseweb="popover"] li, [data-baseweb="popover"] li * {color:#14284A !important;}
[data-testid="stFileUploaderDropzone"] {background:#F3F7FC !important;}
[data-testid="stFileUploaderDropzone"] * {color:#14284A;}
[data-testid="stFileUploaderDropzone"] button {background:#1E4C8F !important; border:0 !important;
    border-radius:12px !important; padding:.45rem 1.2rem !important;}
[data-testid="stFileUploaderDropzone"] button:hover {background:#163A6E !important;}
[data-testid="stFileUploaderDropzone"] button, [data-testid="stFileUploaderDropzone"] button * {
    color:#fff !important; -webkit-text-fill-color:#fff !important;}
[data-testid="stFileUploaderFile"], [data-testid="stFileUploaderFile"] * {color:#14284A !important;}
[data-testid="stExpander"] details {background:#fff !important; border-color:#D6E0EE !important;}
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary * {color:#14284A !important;}
.stRadio label, .stRadio label * {color:#14284A !important;}
[data-testid="stHeader"] {background:transparent;}
.block-container {padding-top:4.5rem; max-width:1150px;}
.logo {display:flex; align-items:center; gap:10px; font-size:22px; font-weight:700; color:#14284A;}
.logo .mark {width:38px; height:38px; border-radius:10px; background:#1E4C8F; display:flex;
             align-items:center; justify-content:center;}
.hero {background:#1E4C8F; border-radius:24px; padding:38px 48px; display:flex; align-items:center;
       justify-content:space-between; gap:28px; flex-wrap:wrap; margin:10px 0 18px;}
.hero h1 {margin:0 0 10px; font-size:34px; line-height:1.35; color:#fff; max-width:560px;}
.hero p {margin:0; font-size:18px; color:#CFE0F5;}
.stTabs [data-baseweb="tab-list"] {gap:18px; background:transparent; border-bottom:1px solid #D6E0EE;}
.stTabs [data-baseweb="tab"] {background:transparent; height:auto; padding:8px 6px;}
.stTabs [data-baseweb="tab"] p {color:#4B5E7C; font-weight:600; font-size:17px;}
.stTabs [aria-selected="true"] p {color:#1E4C8F; font-weight:700;}
.stTabs [data-baseweb="tab-highlight"] {background:#1E4C8F; height:3px;}
.stTabs [data-baseweb="tab-border"] {display:none;}
.stTabs [data-baseweb="tab-panel"] {background:#fff; border-radius:20px; padding:22px 28px;
       margin-top:14px; box-shadow:0 10px 30px rgba(10,30,50,.10);}
.stButton > button {border-radius:12px; font-weight:700; font-size:16px; padding:.55rem 1.6rem;
       background:#fff; color:#1E4C8F; border:1px solid #1E4C8F;}
.stButton > button:hover {background:#E8F0FA; color:#163A6E; border-color:#163A6E;}
.stButton > button[kind="primary"], .stButton > button[data-testid="stBaseButton-primary"] {
       background:#1E4C8F; color:#fff; border:0;}
.stButton > button[kind="primary"]:hover, .stButton > button[data-testid="stBaseButton-primary"]:hover {
       background:#163A6E; color:#fff;}
.st-key-b_ar button, .st-key-b_en button {border-radius:999px; padding:.25rem 1.1rem; font-size:14px;}
.stButton > button[kind="secondary"], .stButton > button[data-testid="stBaseButton-secondary"] {
    background:#fff !important; color:#1E4C8F !important; border:1px solid #1E4C8F !important;}
.stButton > button[kind="secondary"]:hover, .stButton > button[data-testid="stBaseButton-secondary"]:hover {
    background:#E8F0FA !important; color:#163A6E !important;}
.stButton > button[kind="primary"], .stButton > button[data-testid="stBaseButton-primary"] {
    background:#1E4C8F !important; color:#fff !important; border:0 !important;}
.stButton > button[kind="primary"]:hover, .stButton > button[data-testid="stBaseButton-primary"]:hover {
    background:#163A6E !important; color:#fff !important;}
.stButton > button p, .stButton > button span, .stButton > button div {color:inherit !important;}
.card {background:#E8F0FA; border-radius:16px; padding:18px 24px; margin:12px 0;}
.card .k {font-size:15px; color:#4B5E7C;}
.card .v {font-size:28px; font-weight:700; color:#1E4C8F;}
.ill {display:flex; align-items:center; gap:14px; margin:4px 0 12px;}
.ill .ico {width:54px; height:54px; border-radius:14px; background:#E8F0FA; display:flex;
           align-items:center; justify-content:center;}
.ill .t {font-size:21px; font-weight:700; color:#14284A;}
.chip {display:inline-block; padding:6px 14px; border-radius:999px; margin:3px; font-size:15px;}
.c-present {background:#1E4C8F; color:#fff;}
.c-unc {background:#C5D7EE; color:#14284A;}
.c-neg {background:#E8F0FA; color:#14284A; border:1px solid #C5D7EE;}
.colh {font-weight:700; color:#163A6E; margin:8px 0 4px;}
.para {font-size:18px; line-height:2; color:#14284A; margin-top:6px;}
[data-testid="stDataFrame"] {direction:ltr;}
.st-key-rad_text textarea {direction:ltr; text-align:left;}
</style>
"""

RTL_CSS = """
<style>
.stApp, [data-testid="stAppViewContainer"], .block-container {direction:rtl; text-align:right;}
textarea, input {direction:rtl; text-align:right;}
.stTabs [data-baseweb="tab-list"] {direction:rtl;}
</style>
"""

LUNG = ('<svg width="250" height="195" viewBox="0 0 270 210" role="img" aria-label="Lungs and heartbeat">'
        '<circle cx="135" cy="100" r="92" fill="#8FB3E0" opacity=".18"/>'
        '<path d="M128 40C100 40 66 82 66 138c0 22 14 32 36 28 22-4 28-22 28-44z" fill="#CFE0F5" opacity=".92"/>'
        '<path d="M142 40c28 0 62 42 62 98 0 22-14 32-36 28-22-4-28-22-28-44z" fill="#CFE0F5" opacity=".92"/>'
        '<rect x="131" y="26" width="8" height="132" rx="4" fill="#8FB3E0"/>'
        '<path d="M20 186h62l12-30 18 54 16-40 12 16h110" stroke="#8FB3E0" stroke-width="4" fill="none" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>')

def _icon(path, label):
    return ('<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#1E4C8F" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="%s"><path d="%s"/></svg>'
            % (label, path))

ICON_SYM = _icon("M4 5h16v11H9l-5 4zM7 11h2l1.5-3 2 6 1.5-3H17", "Symptoms")

ICON_XR = _icon("M5 3h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM12 6v12M8 9c-2 2-2 6 0 8M16 9c2 2 2 6 0 8", "X-ray")

ICON_REP = _icon("M6 3h9l4 4v14H6zM14 3v5h5M9 13h7M9 17h7", "Report")

MARK = ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" '
        'stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>')


def build_css(lang):
    """Return the full <style> block for the selected language ("ar" adds right-to-left rules)."""
    active = "b_ar" if lang == "ar" else "b_en"
    active_css = ("<style>html body .stApp .st-key-%s button, html body .stApp .st-key-%s button:hover "
                  "{background:#1E4C8F !important; color:#fff !important; border:0 !important;}</style>"
                  % (active, active))
    return CSS + active_css + (RTL_CSS if lang == "ar" else "")
