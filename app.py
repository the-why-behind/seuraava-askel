"""Seuraava askel / Next Step – työnhaun apuri / job search helper.
Streamlit, ei tekoälyä eikä tallennusta / no AI and no data storage."""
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
_, lang_col = st.columns([4, 1])
lang_name = lang_col.selectbox(UI["fi"]["lang_label"], list(LANG_OPTIONS), key="ui_lang")
L = LANG_OPTIONS[lang_name]
T = UI[L]
C = content_fi if L == "fi" else content_en

st.markdown(f"""
<style>
.block-container{{padding-top:1.2rem;max-width:1100px}}
.hero{{background:#2b44e0;color:#fff;border-radius:18px;padding:28px 30px;margin-bottom:8px}}
.hero h1{{color:#fff;font-size:2.4rem;margin:0 0 6px;line-height:1.1}}
.hero p{{color:#dfe3ff;margin:0;font-size:1.05rem;max-width:60ch}}
.note{{background:#fff1e3;border-left:4px solid #ff8a1f;border-radius:10px;padding:12px 16px;margin:8px 0 16px;color:#151834}}
.ais{{display:flex;flex-wrap:wrap;gap:8px;margin:-4px 0 12px}}
.ai{{border:1px solid #c9c2ff;border-radius:999px;padding:6px 14px;text-decoration:none!important;font-weight:600;font-size:.9rem;color:#2b44e0!important}}
.ai:hover{{background:#f1efff}}
.step{{color:#2b44e0;font-weight:700;font-size:.85rem;margin-bottom:-6px}}
</style>
<div class="hero"><h1>{T["title"]}</h1><p>{T["subtitle"]}</p></div>
""", unsafe_allow_html=True)
st.caption(T["privacy"])


def ai_buttons():
    links = "".join(f'<a class="ai" href="{url}" target="_blank" rel="noopener">{T["open"]} {name} ↗</a>'
                    for name, url in AI_LINKS)
    st.markdown(f'<div class="ais">{links}</div>', unsafe_allow_html=True)


def show_prompt(title: str, text: str):
    st.markdown(f"**{title}**")
    st.caption(T["copy_hint"])
    st.code(text, language=None, wrap_lines=True)
    ai_buttons()


def show_template(title: str, text: str, count: bool = False):
    st.markdown(f"**{title}**" + (f" · {len(text)} {T['chars']}" if count else ""))
    st.code(text, language=None, wrap_lines=True)


def note(html: str):
    st.markdown(f'<div class="note">{html}</div>', unsafe_allow_html=True)


tab_cv, tab_vac, tab_li, tab_apps, tab_theory, tab_prog = st.tabs(T["tabs"])

# ------------------------------------------------------------------ ANSIOLUETTELO / CV
with tab_cv:
    st.header(T["cv_header"])
    st.write(T["cv_intro"])
    note(T["cv_note"])
    c1, c2 = st.columns([3, 1])
    resume = c1.text_area(T["cv_text"], height=220, key="resume", placeholder=T["cv_ph"])
    cv_lang = c2.selectbox(T["cv_lang"], list(C.LANGS), key=f"cv_lang_{L}")
    st.markdown(f'<p class="step">{T["step1"]}</p>', unsafe_allow_html=True)
    show_prompt(T["cv_prompt"], C.prompt_resume(resume, cv_lang))
    st.divider()
    st.markdown(f'<p class="step">{T["step2"]}</p>', unsafe_allow_html=True)
    wish = st.text_input(T["wish"], key="wish", placeholder=T["wish_ph"])
    show_prompt(T["refine_prompt"], C.prompt_resume_refine(wish))

# ------------------------------------------------------------------ TYÖPAIKKAILMOITUS / JOB AD
with tab_vac:
    st.header(T["vac_header"])
    st.write(T["vac_intro"])
    c1, c2 = st.columns(2)
    vacancy = c1.text_area(T["vac_text"], height=240, key="vacancy", placeholder=T["vac_ph"])
    v_resume = c2.text_area(T["vac_cv"], height=240, key="v_resume", value=st.session_state.get("resume", ""))
    s1, s2, s3 = st.tabs(T["vac_tabs"])
    with s1:
        st.write(T["kw_intro"])
        show_prompt(T["kw_prompt"], C.prompt_keywords(vacancy, v_resume))
    with s2:
        same_key = list(C.LANGS)[-1]
        l_lang = st.selectbox(T["letter_lang"], list(C.LANGS), key=f"l_lang_{L}",
                              format_func=lambda x: T["same_as_ad"] if x == same_key else x)
        st.write(T["letter_intro"])
        show_prompt(T["letter_prompt"], C.prompt_letter(vacancy, v_resume, l_lang))
    with s3:
        st.write(T["int_intro"])
        show_prompt(T["int_prompt"], C.prompt_interview(vacancy))

# ------------------------------------------------------------------ LINKEDIN
with tab_li:
    st.header(T["li_header"])
    st.write(T["li_intro"])
    p_tab, posts_tab, conn_tab, reco_tab, ref_tab = st.tabs(T["li_tabs"])
    with p_tab:
        st.markdown(C.PROFILE_GUIDE)
        st.divider()
        c1, c2 = st.columns([3, 1])
        li_cv = c1.text_area(T["li_cv"], height=160, key="li_cv", value=st.session_state.get("resume", ""))
        target = c2.text_input(T["li_target"], key="li_target", placeholder=T["li_target_ph"])
        show_prompt(T["li_profile_prompt"], C.prompt_profile(li_cv, target))
    with posts_tab:
        st.markdown(C.POSTS_GUIDE)
        st.divider()
        c1, c2 = st.columns(2)
        role = c1.text_input(T["li_role"], key="li_role", value=st.session_state.get("li_target", ""))
        topic = c2.text_input(T["li_topic"], key="li_topic", placeholder=T["li_topic_ph"])
        show_prompt(T["li_posts_prompt"], C.prompt_posts(role, topic))
    with conn_tab:
        st.markdown(C.CONNECT_GUIDE)
        st.subheader(T["templates"])
        st.caption(T["copy_hint_msg"])
        for title, text in C.CONNECT_TEMPLATES:
            show_template(title, text, count=True)
        show_template(*C.FOLLOWUP_TEMPLATE)
    with reco_tab:
        st.markdown(C.RECO_GUIDE)
        st.subheader(T["templates"])
        st.caption(T["copy_hint_msg"])
        show_template(*C.RECO_TEMPLATE)
    with ref_tab:
        st.markdown(C.REFERRAL_GUIDE)
        st.subheader(T["templates"])
        st.caption(T["copy_hint_msg"])
        for title, text in C.REFERRAL_TEMPLATES:
            show_template(title, text)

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
    st.write(T["support_intro"])
    feeling = st.text_area(T["feeling"], key="feeling", height=100)
    show_prompt(T["support_prompt"], C.prompt_support(feeling, applied, interviews))

st.divider()
st.caption(T["footer"])
