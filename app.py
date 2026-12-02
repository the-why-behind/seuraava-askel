"""Seuraava askel / Next Step: työnhaun työkalupakki / job search toolkit.
Streamlit, ei tekoälyä eikä tallennusta / no built-in AI and no data storage."""
import random
import re
from pathlib import Path

import streamlit as st

import content_en
import content_fi
from ui import UI

ASSETS = Path(__file__).parent / "assets"
AI_LINKS = [("Claude", "https://claude.ai"), ("ChatGPT", "https://chatgpt.com"), ("Gemini", "https://gemini.google.com")]
LANG_OPTIONS = {"Suomi": "fi", "English": "en"}
BLUE = "#2b44e0"

st.set_page_config(page_title="Seuraava askel · Next Step", page_icon="🧭", layout="wide")

# ------------------------------------------------------------------ tyylit / styles
# Välistysasteikko / spacing scale: 8 · 16 · 24 · 32 · 56 px
st.markdown(f"""
<style>
.block-container{{padding-top:4rem;padding-bottom:4rem;max-width:1100px}}
.hero{{background:{BLUE};color:#fff;border-radius:18px;padding:32px 34px;margin:8px 0 8px}}
.hero h1{{color:#fff;font-size:2.6rem;margin:0;line-height:1.1;padding:0}}
.hero h2{{color:#c9d0ff;font-size:1.3rem;font-weight:500;margin:8px 0 0;padding:0}}
.hero .bar{{width:64px;height:4px;border-radius:4px;background:#c9d0ff;margin:18px 0 18px}}
.hero p{{color:#e6e9ff;margin:0;font-size:1.05rem;max-width:none;line-height:1.6}}
.note{{background:#fff1e3;border-left:4px solid #ff8a1f;border-radius:10px;padding:12px 16px;margin:0 0 8px;color:#151834}}
.aicap{{color:#585c7e;font-size:.9rem;margin:8px 0 6px}}
.ais{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px}}
.ai{{border:1px solid #c9c2ff;border-radius:999px;padding:6px 14px;text-decoration:none!important;font-weight:600;font-size:.9rem;color:{BLUE}!important;background:#fff}}
.ai:hover{{background:#f1efff}}
.step{{color:{BLUE};font-weight:700;font-size:1.1rem;margin:0 0 4px}}
.stMarkdown p,.stMarkdown li,.hero p{{text-wrap:pretty}}
.lead{{font-size:1.08rem;line-height:1.65;max-width:760px;color:#2a2d45}}
.xyz{{border-top:1px solid #ecebf5;padding:12px 0 4px}}.xyz .who{{font-weight:700;color:#151834;margin-bottom:4px}}
.info{{background:#f4f3ff;border-radius:14px;padding:18px 22px 8px;margin:0 0 8px}}.info p{{margin:0 0 10px;line-height:1.6}}.info b{{color:#2b44e0;margin-right:.4em}}
.pfgrid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}}.pfc{{border:1px solid rgba(49,51,63,.2);border-radius:14px;padding:20px 22px 8px}}.pfc p{{margin:0 0 12px;line-height:1.6}}.pfc .t{{font-weight:700;font-size:1.05rem}}.pfc .s{{color:#6b6e86;font-size:.92rem}}.pfc a{{color:{BLUE};text-decoration:none;font-weight:600}}
@media (max-width:640px){{.pfgrid{{grid-template-columns:1fr}}}}
.pft{{width:100%;border-collapse:collapse;font-size:1rem}}.pft th{{text-align:left;background:{BLUE};color:#fff;padding:10px 14px}}.pft th:first-child{{border-radius:10px 0 0 0;width:30%}}.pft th:last-child{{border-radius:0 10px 0 0}}.pft td{{padding:12px 14px;border-bottom:1px solid #e6e4f5;vertical-align:top;line-height:1.55}}
.stMarkdown li>strong:first-child,.stMarkdown p>strong:first-child{{margin-right:.3em}}.xyz p{{margin:0 0 6px;line-height:1.5}}.xyz .bad{{color:#6b6e86}}.xyz .good{{color:#151834;font-weight:500}}
.sp8{{height:8px}}.sp16{{height:16px}}.sp24{{height:24px}}.sp32{{height:32px}}.sp56{{height:56px}}
/* välilehdet / tabs */
.stTabs [data-baseweb="tab-highlight"],.stTabs [data-testid="stTabsHighlight"]{{background-color:{BLUE}!important}}
.stTabs [role="tab"][aria-selected="true"],.stTabs [role="tab"][aria-selected="true"] *{{color:{BLUE}!important}}
.stTabs [role="tab"]:hover,.stTabs [role="tab"]:hover *{{color:{BLUE}!important}}
.stTabs [data-baseweb="tab-list"]{{gap:12px;flex-wrap:wrap}}
/* punainen alleviivaus pois, sininen tilalle / replace the red underline with blue */
.stTabs [role="tablist"]>div:not([role="tab"]):not(:has([role="tab"])){{display:none!important}}
.stTabs [role="tablist"]{{border-bottom:2px solid #e8e8ee}}
.stTabs div:empty{{background-color:transparent!important}}
.stTabs [role="tab"]{{border-bottom:3px solid transparent!important;margin-bottom:-2px}}
.stTabs [role="tab"][aria-selected="true"]{{border-bottom:3px solid {BLUE}!important}}
/* kortit / cards */
[data-testid="stVerticalBlockBorderWrapper"]{{border-radius:14px}}
[data-testid="stExpander"] details{{border-radius:12px}}
@media (max-width:640px){{.hero{{padding:24px 20px}}.hero h1{{font-size:2rem}}.block-container{{padding-top:3.5rem}}}}
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------ kieli / language
_, lang_col = st.columns([5, 1])
lang_name = lang_col.selectbox(UI["fi"]["lang_label"], list(LANG_OPTIONS), key="ui_lang")
L = LANG_OPTIONS[lang_name]
T = UI[L]
C = content_fi if L == "fi" else content_en


_SHORT = re.compile(r"(?<![\w-])(ja|tai|sekä|eli|kun|jos|ei|on|se|että|mutta|and|or|the|for|to|of|in|at|by|an|is|\w) ",
                    re.IGNORECASE)


def nb(text: str) -> str:
    """Estää lyhyiden sanojen jäämisen rivin loppuun / keeps short words from hanging at line ends."""
    return _SHORT.sub(lambda m: m.group(1) + "\u00a0", text)


def space(px: int):
    st.markdown(f'<div class="sp{px}"></div>', unsafe_allow_html=True)


def h1(text: str):
    st.header(text, anchor=False)


def h2(text: str):
    st.subheader(text, anchor=False)


def lead(text: str):
    st.markdown(f'<p class="lead">{nb(text)}</p>', unsafe_allow_html=True)


def ai_buttons():
    links = "".join(f'<a class="ai" href="{url}" target="_blank" rel="noopener">{T["open"]} {name} ↗</a>'
                    for name, url in AI_LINKS)
    st.markdown(f'<p class="aicap">{T["ai_caption"]}</p><div class="ais">{links}</div>', unsafe_allow_html=True)


def prompt_card(title: str, explanation: str, prompt: str, tip: str = ""):
    with st.container(border=True):
        st.markdown(f'<p class="step">{title}</p>', unsafe_allow_html=True)
        st.markdown(nb(explanation))
        st.caption(T["copy_hint"])
        st.code(prompt, language=None, wrap_lines=True)
        if tip:
            st.caption(nb(tip))
        ai_buttons()
    space(16)


def template(title: str, text: str, count: bool = False):
    with st.container(border=True):
        st.markdown(f"**{title}**" + (f" · {len(text)} {T['chars']}" if count else ""))
        st.code(text, language=None, wrap_lines=True)
        space(8)
    space(8)


def note(html: str):
    st.markdown(f'<div class="note">{nb(html)}</div>', unsafe_allow_html=True)


def info_box(rows):
    body = "".join(f"<p><b>{label}</b> {nb(text)}</p>" for label, text in rows)
    st.markdown(f'<div class="info">{body}</div>', unsafe_allow_html=True)
    space(16)


def tab_intro(header: str, text: str):
    space(16)
    h1(header)
    lead(text)
    space(16)


# ------------------------------------------------------------------ yläosa / hero
st.markdown(f'<div class="hero"><h1>{T["title"]}</h1><h2>{T["tagline"]}</h2><div class="bar"></div><p>{nb(T["subtitle"])}</p></div>',
            unsafe_allow_html=True)
st.caption(nb(T["privacy"]))
space(16)

tab_jobs, tab_cv, tab_vac, tab_li, tab_pf, tab_apps, tab_theory, tab_prog = st.tabs(T["tabs"])

# ------------------------------------------------------------------ MISTÄ TÖITÄ / WHERE TO FIND JOBS
with tab_jobs:
    tab_intro(T["jobs_header"], T["jobs_intro"])

    h2(T["jobs_platforms_h"])
    cards = ""
    for title, site, what, tip in C.JOBS_PLATFORMS:
        link = f'<a href="https://{site}" target="_blank">{site}</a>' if " " not in site else site
        cards += f'<div class="pfc"><p class="t">{title}</p><p class="s">{link}</p><p>{nb(what)}</p><p class="s">💡 {nb(tip)}</p></div>'
    st.markdown(f'<div class="pfgrid">{cards}</div>', unsafe_allow_html=True)
    space(56)

    h2(T["jobs_profiles_h"])
    lead(C.JOBS_PROFILES_INTRO)
    space(8)
    (d_t, d_b), (t_t, t_b), (e_t, e_b) = C.JOBS_PROFILES
    c1, c2 = st.columns(2, gap="medium")
    with c1:
        for t, b in ((d_t, d_b), (e_t, e_b)):
            with st.container(border=True):
                st.markdown(f"**{t}**")
                st.markdown(nb(b))
    with c2:
        with st.container(border=True):
            st.markdown(f"**{t_t}**")
            st.markdown(nb(t_b))
    space(56)

    c1, c2 = st.columns(2, gap="large")
    with c1:
        h2(T["jobs_hidden_h"])
        st.markdown(nb(C.JOBS_HIDDEN))
    with c2:
        h2(T["jobs_routine_h"])
        st.markdown(nb(C.JOBS_ROUTINE))
    space(56)

    h2(T["jobs_ai_h"])
    lead(T["jobs_ai_intro"])
    space(8)
    for step in C.JOBS_PROMPTS:
        prompt_card(*step)

# ------------------------------------------------------------------ ANSIOLUETTELO / CV
with tab_cv:
    tab_intro(T["cv_header"], T["cv_lead"])

    h2(T["harvard_h"])
    c1, c2 = st.columns([1, 1], gap="large")
    with c1:
        st.markdown(nb(C.HARVARD_INTRO))
        st.markdown(nb(C.HARVARD_POINTS))
    with c2:
        with st.container(border=True):
            st.image(str(ASSETS / f"harvard_{L}.png"))
        st.caption(nb(C.HARVARD_CAPTION))
    space(56)

    h2(C.XYZ_TITLE)
    c1, c2 = st.columns([1, 1], gap="large")
    with c1:
        st.markdown(nb(C.XYZ_BODY))
    with c2:
        with st.container(border=True):
            st.markdown(f"**{C.XYZ_EXAMPLES_TITLE}**")
            for who, before, after in C.XYZ_EXAMPLES:
                st.markdown(f'<div class="xyz"><p class="who">{who}</p><p class="bad">❌ {nb(before)}</p><p class="good">✅ {nb(after)}</p></div>',
                            unsafe_allow_html=True)
            space(8)
    space(56)

    h2(T["ai_h"])
    lead(T["cv_intro"])
    space(8)
    for i, (title, expl, prompt) in enumerate(C.CV_STEPS):
        prompt_card(title, expl, prompt, C.CV_LANG_TIP if i == len(C.CV_STEPS) - 1 else "")
    space(32)

    h2(T["refine_header"])
    lead(C.REFINE_INTRO)
    with st.container(border=True):
        for ex in C.REFINE_EXAMPLES:
            st.code(ex, language=None, wrap_lines=True)
        ai_buttons()

# ------------------------------------------------------------------ TYÖPAIKKAILMOITUS / JOB AD
with tab_vac:
    tab_intro(T["vac_header"], T["vac_intro"])
    s1, s2, s3 = st.tabs(T["vac_tabs"])
    with s1:
        space(16)
        info_box(C.VAC_INFO["kw"])
        prompt_card(*C.KEYWORDS)
    with s2:
        space(16)
        info_box(C.VAC_INFO["letter"])
        for i, step in enumerate(C.LETTER_STEPS):
            prompt_card(*step, tip=C.LETTER_LANG_TIP if i == len(C.LETTER_STEPS) - 1 else "")
    with s3:
        space(16)
        info_box(C.VAC_INFO["interview"])
        for step in C.INTERVIEW_STEPS:
            prompt_card(*step)

# ------------------------------------------------------------------ LINKEDIN
with tab_li:
    tab_intro(T["li_header"], T["li_intro"])
    p_tab, posts_tab, conn_tab, reco_tab, ref_tab = st.tabs(T["li_tabs"])
    with p_tab:
        space(16)
        st.markdown(nb(C.PROFILE_GUIDE))
        space(32)
        prompt_card(*C.PROFILE_PROMPT)
    with posts_tab:
        space(16)
        st.markdown(nb(C.POSTS_GUIDE))
        space(32)
        prompt_card(*C.POSTS_PROMPT)
    with conn_tab:
        space(16)
        st.markdown(nb(C.CONNECT_GUIDE))
        space(32)
        h2(T["templates"])
        st.caption(T["copy_hint_msg"])
        for title, text in C.CONNECT_TEMPLATES:
            template(title, text, count=True)
        template(*C.FOLLOWUP_TEMPLATE)
    with reco_tab:
        space(16)
        st.markdown(nb(C.RECO_GUIDE))
        space(32)
        h2(T["templates"])
        st.caption(T["copy_hint_msg"])
        template(*C.RECO_TEMPLATE)
    with ref_tab:
        space(16)
        st.markdown(nb(C.REFERRAL_GUIDE))
        space(32)
        h2(T["templates"])
        st.caption(T["copy_hint_msg"])
        for title, text in C.REFERRAL_TEMPLATES:
            template(title, text)

# ------------------------------------------------------------------ PORTFOLIO
with tab_pf:
    tab_intro(T["pf_header"], T["pf_intro"])

    h2(T["pf_who_h"])
    st.markdown(nb(C.PF_WHO))
    space(56)

    h2(T["pf_types_h"])
    cards = "".join(
        f'<div class="pfc"><p class="t">{title}</p><p>{nb(what)}</p><p class="s">{nb(fit)}</p><p class="s">{nb(tools)}</p></div>'
        for title, what, fit, tools in C.PF_TYPES)
    st.markdown(f'<div class="pfgrid">{cards}</div>', unsafe_allow_html=True)
    space(56)

    h2(T["pf_field_h"])
    rows = "".join(f"<tr><td><b>{field}</b></td><td>{nb(ex)}</td></tr>" for field, ex in C.PF_BY_FIELD)
    head = "".join(f"<th>{h}</th>" for h in T["pf_field_col"])
    st.markdown(f'<table class="pft"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>', unsafe_allow_html=True)
    space(56)

    c1, c2 = st.columns(2, gap="large")
    with c1:
        h2(T["pf_steps_h"])
        st.markdown(nb(C.PF_STEPS))
    with c2:
        h2(T["pf_case_h"])
        st.markdown(nb(C.PF_CASE))
        h2(T["pf_mistakes_h"])
        st.markdown(nb(C.PF_MISTAKES))
    space(56)

    h2(T["pf_ai_h"])
    lead(T["pf_ai_intro"])
    space(8)
    for step in C.PF_PROMPTS:
        prompt_card(*step)

# ------------------------------------------------------------------ HAKEMUKSET / APPLICATIONS
with tab_apps:
    tab_intro(T["apps_header"], T["apps_intro"])
    c1, c2 = st.columns(2, gap="large")
    c1.markdown(nb(T["apps_list"]))
    with c2:
        with st.container(border=True):
            st.download_button(T["apps_btn"], (ASSETS / T["xlsx"]).read_bytes(), file_name=T["xlsx"],
                               type="primary", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
            st.caption(T["apps_info"])
            space(8)

# ------------------------------------------------------------------ TEORIA / KNOW-HOW
with tab_theory:
    tab_intro(T["th_header"], T["th_intro"])
    for title, body in C.THEORY:
        with st.expander(title):
            st.markdown(nb(body))

# ------------------------------------------------------------------ EDISTYMINEN / PROGRESS
with tab_prog:
    tab_intro(T["pr_header"], T["pr_intro"])
    if "phrase_idx" not in st.session_state:
        st.session_state.phrase_idx = random.randrange(len(C.SUPPORT))
    note(f'<b>{T["for_you"]}</b> {C.SUPPORT[st.session_state.phrase_idx]}')
    space(32)

    c1, c2 = st.columns(2, gap="large")
    with c1:
        st.markdown(nb(T["pr_list"]))
        st.download_button(T["pdf_btn"], (ASSETS / T["pdf"]).read_bytes(), file_name=T["pdf"],
                           mime="application/pdf", type="primary")
    with c2:
        p1, p2 = st.columns(2)
        p1.image(str(ASSETS / f"preview_{L}_1.png"))
        p2.image(str(ASSETS / f"preview_{L}_2.png"))
    space(56)

    h2(T["where"])
    with st.container(border=True):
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
    space(56)

    h2(T["support_h"])
    lead(C.SUPPORT_INTRO)
    space(8)
    for group_title, group_note, items in C.SUPPORT_GROUPS:
        st.markdown(f"**{group_title}**")
        if group_note:
            st.caption(nb(group_note))
        for title, prompt in items:
            with st.expander(title):
                if title in C.SUPPORT_ASKS_FIRST:
                    st.write(nb(C.SUPPORT_ASKS_NOTE))
                st.caption(T["copy_hint"])
                st.code(prompt, language=None, wrap_lines=True)
                ai_buttons()
        space(24)

space(32)
st.divider()
st.caption(T["footer"])
