"""Seuraava askel / Next Step: työnhaun työkalupakki / job search toolkit.
Streamlit, ei tekoälyä eikä tallennusta / no built-in AI and no data storage."""
import random
from pathlib import Path

import streamlit as st

import content_en
import content_fi
from ui import UI

ASSETS = Path(__file__).parent / "assets"
AI_LINKS = [("Claude", "https://claude.ai"), ("ChatGPT", "https://chatgpt.com"), ("Gemini", "https://gemini.google.com")]
LANG_OPTIONS = {"Suomi": "fi", "English": "en"}

st.set_page_config(page_title="Seuraava askel · Next Step", page_icon="🧭", layout="wide")

# ------------------------------------------------------------------ kieli / language
name_col, lang_col = st.columns([4, 1])
lang_name = lang_col.selectbox(UI["fi"]["lang_label"], list(LANG_OPTIONS), key="ui_lang")
L = LANG_OPTIONS[lang_name]
T = UI[L]
C = content_fi if L == "fi" else content_en

st.markdown("""
<style>
.block-container{padding-top:4.5rem;max-width:1100px}
.site{font-weight:700;color:#2b44e0;letter-spacing:.02em;font-size:1.05rem;padding-top:2.1rem}
.stTabs [data-baseweb="tab-highlight"]{background-color:#2b44e0!important}
.stTabs button[aria-selected="true"] p{color:#2b44e0!important}
.hero{background:#2b44e0;color:#fff;border-radius:18px;padding:28px 30px;margin-bottom:8px}
.hero h1{color:#fff;font-size:2.5rem;margin:0;line-height:1.1;padding:0}
.hero h2{color:#ffd0a3;font-size:1.35rem;font-weight:600;margin:6px 0 14px;padding:0}
.hero p{color:#dfe3ff;margin:0;font-size:1.05rem;max-width:62ch}
.note{background:#fff1e3;border-left:4px solid #ff8a1f;border-radius:10px;padding:12px 16px;margin:8px 0 16px;color:#151834}
.aicap{color:#585c7e;font-size:.9rem;margin:-6px 0 6px}
.ais{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
.ai{border:1px solid #c9c2ff;border-radius:999px;padding:6px 14px;text-decoration:none!important;font-weight:600;font-size:.9rem;color:#2b44e0!important}
.ai:hover{background:#f1efff}
.step{color:#2b44e0;font-weight:700;font-size:1.05rem;margin:18px 0 2px}
</style>
""", unsafe_allow_html=True)
name_col.markdown(f'<div class="site">🧭 {T["site_name"]}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="hero"><h1>{T["title"]}</h1><h2>{T["tagline"]}</h2><p>{T["subtitle"]}</p></div>',
            unsafe_allow_html=True)
st.caption(T["privacy"])


def ai_buttons():
    links = "".join(f'<a class="ai" href="{url}" target="_blank" rel="noopener">{T["open"]} {name} ↗</a>'
                    for name, url in AI_LINKS)
    st.markdown(f'<p class="aicap">{T["ai_caption"]}</p><div class="ais">{links}</div>', unsafe_allow_html=True)


def prompt_block(title: str, explanation: str, prompt: str, tip: str = ""):
    st.markdown(f'<p class="step">{title}</p>', unsafe_allow_html=True)
    st.write(explanation)
    st.caption(T["copy_hint"])
    st.code(prompt, language=None, wrap_lines=True)
    if tip:
        st.caption(tip)
    ai_buttons()


def template(title: str, text: str, count: bool = False):
    st.markdown(f"**{title}**" + (f" · {len(text)} {T['chars']}" if count else ""))
    st.code(text, language=None, wrap_lines=True)


def note(html: str):
    st.markdown(f'<div class="note">{html}</div>', unsafe_allow_html=True)


tab_cv, tab_vac, tab_li, tab_apps, tab_theory, tab_prog = st.tabs(T["tabs"])

# ------------------------------------------------------------------ ANSIOLUETTELO / CV
with tab_cv:
    st.header(T["cv_header"])
    st.write(T["cv_intro"])
    for i, (title, expl, prompt) in enumerate(C.CV_STEPS):
        prompt_block(title, expl, prompt, C.CV_LANG_TIP if i == len(C.CV_STEPS) - 1 else "")
    st.divider()
    st.subheader(T["refine_header"])
    st.write(C.REFINE_INTRO)
    for ex in C.REFINE_EXAMPLES:
        st.code(ex, language=None, wrap_lines=True)

# ------------------------------------------------------------------ TYÖPAIKKAILMOITUS / JOB AD
with tab_vac:
    st.header(T["vac_header"])
    st.write(T["vac_intro"])
    s1, s2, s3 = st.tabs(T["vac_tabs"])
    with s1:
        prompt_block(*C.KEYWORDS)
    with s2:
        for i, step in enumerate(C.LETTER_STEPS):
            prompt_block(*step, tip=C.LETTER_LANG_TIP if i == len(C.LETTER_STEPS) - 1 else "")
    with s3:
        for step in C.INTERVIEW_STEPS:
            prompt_block(*step)

# ------------------------------------------------------------------ LINKEDIN
with tab_li:
    st.header(T["li_header"])
    st.write(T["li_intro"])
    p_tab, posts_tab, conn_tab, reco_tab, ref_tab = st.tabs(T["li_tabs"])
    with p_tab:
        st.markdown(C.PROFILE_GUIDE)
        st.divider()
        prompt_block(*C.PROFILE_PROMPT)
    with posts_tab:
        st.markdown(C.POSTS_GUIDE)
        st.divider()
        prompt_block(*C.POSTS_PROMPT)
    with conn_tab:
        st.markdown(C.CONNECT_GUIDE)
        st.subheader(T["templates"])
        st.caption(T["copy_hint_msg"])
        for title, text in C.CONNECT_TEMPLATES:
            template(title, text, count=True)
        template(*C.FOLLOWUP_TEMPLATE)
    with reco_tab:
        st.markdown(C.RECO_GUIDE)
        st.subheader(T["templates"])
        st.caption(T["copy_hint_msg"])
        template(*C.RECO_TEMPLATE)
    with ref_tab:
        st.markdown(C.REFERRAL_GUIDE)
        st.subheader(T["templates"])
        st.caption(T["copy_hint_msg"])
        for title, text in C.REFERRAL_TEMPLATES:
            template(title, text)

# ------------------------------------------------------------------ HAKEMUKSET / APPLICATIONS
with tab_apps:
    st.header(T["apps_header"])
    st.write(T["apps_intro"])
    c1, c2 = st.columns(2)
    c1.markdown(T["apps_list"])
    with c2:
        st.download_button(T["apps_btn"], (ASSETS / T["xlsx"]).read_bytes(), file_name=T["xlsx"], type="primary",
                           mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        st.info(T["apps_info"])

# ------------------------------------------------------------------ TEORIA / KNOW-HOW
with tab_theory:
    st.header(T["th_header"])
    st.write(T["th_intro"])
    for title, body in C.THEORY:
        with st.expander(title):
            st.markdown(body)

# ------------------------------------------------------------------ EDISTYMINEN / PROGRESS
with tab_prog:
    st.header(T["pr_header"])
    if "phrase_idx" not in st.session_state:
        st.session_state.phrase_idx = random.randrange(len(C.SUPPORT))
    note(f'<b>{T["for_you"]}</b> {C.SUPPORT[st.session_state.phrase_idx]}')

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(T["pr_list"])
        st.download_button(T["pdf_btn"], (ASSETS / T["pdf"]).read_bytes(), file_name=T["pdf"],
                           mime="application/pdf", type="primary")
    with c2:
        p1, p2 = st.columns(2)
        p1.image(str(ASSETS / f"preview_{L}_1.png"))
        p2.image(str(ASSETS / f"preview_{L}_2.png"))

    st.divider()
    st.subheader(T["where"])
    c1, c2 = st.columns(2)
    applied = c1.number_input(T["applied_q"], min_value=0, max_value=1000, step=1, key="applied")
    interviews = c2.number_input(T["interviews_q"], min_value=0, max_value=200, step=1, key="interviews")
    ms = T["milestones"]
    got = [m for m in ms if applied >= m[0]]
    nxt = next((m for m in ms if applied < m[0]), None)
    if got:
        _, title, msg = got[-1]
        st.success(f"⭐ **{title}.** {msg}")
    if nxt:
        prev = got[-1][0] if got else 0
        st.progress((applied - prev) / (nxt[0] - prev), text=T["to_next"].format(name=nxt[1], n=nxt[0] - applied))
    else:
        st.success(T["all_done"])
    if interviews:
        st.info(T["int_info"])
    if st.button(T["celebrate"]) and applied:
        st.balloons()

    st.divider()
    st.subheader(T["support_h"])
    st.write(C.SUPPORT_INTRO)
    for title, prompt in C.SUPPORT_PROMPTS:
        with st.expander(title):
            st.caption(T["copy_hint"])
            st.code(prompt, language=None, wrap_lines=True)
            ai_buttons()

st.divider()
st.caption(T["footer"])
