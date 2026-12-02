"""Luo Harvard-mallin esimerkkikuvat / Builds the Harvard CV example images:
assets/harvard_fi.png ja assets/harvard_en.png. Henkilö ja tiedot ovat keksittyjä / fictional person.
Vaatii / needs: pip install playwright && playwright install chromium"""
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent

CSS = """
*{box-sizing:border-box}body{margin:0;background:#fff}
.page{width:780px;padding:40px 46px 36px;font:13.5px/1.32 'Liberation Serif','Times New Roman',Times,serif;color:#000}
h1{font-size:27px;text-align:center;margin:0;font-weight:700}
.contact{text-align:center;font-size:13px;margin:2px 0 0}
.contact a{color:#1a4fd6;text-decoration:underline}
h2{font-size:14.5px;font-weight:700;text-transform:uppercase;border-bottom:1.3px solid #000;padding-bottom:1px;margin:14px 0 4px}
.row{display:flex;justify-content:space-between;gap:12px}
.org b{font-weight:700}.org i,.role{font-style:italic}.date{font-weight:700}
ul{margin:1px 0 5px;padding-left:30px}li{margin:0;padding-left:4px}
p{margin:0}.grid{display:grid;grid-template-columns:1fr 1fr;column-gap:24px}
.k{font-weight:700}.v{font-style:italic}
"""

DATA = {
    "fi": dict(
        name="Aino Virtanen",
        contact="040 123 xxxx | <a>aino.virtanen@esimerkki.fi</a> | Tampere",
        contact2="LinkedIn: <a>ainovirtanen</a>",
        profile_title="Profiili",
        profile="Data-analyytikko, jolla on viiden vuoden kokemus myynnin raportoinnista ja asiakasdatan hyödyntämisestä. Teen datasta selkeitä raportteja, joiden pohjalta tiimit tekevät parempia päätöksiä.",
        sections=[
            ("Työkokemus", [
                ("Lumikide Analytics Oy", "Tampere", "", "Data-analyytikko", "03/2021–nyt", [
                    "Kehitin myynnin raportointimallin, joka lyhensi kuukausiraportin tekoaikaa kolmesta päivästä neljään tuntiin.",
                    "Automatisoin asiakasdatan puhdistuksen Pythonilla, mikä vähensi käsin tehtyjä virheitä noin 60 %.",
                    "Koulutin 12 myyjää käyttämään Power BI -raportteja itsenäisesti."]),
                ("Kuusikko Oy", "Helsinki", "", "Myyntikoordinaattori", "08/2018–02/2021", [
                    "Koordinoin 40 asiakasprojektin aikataulut ja pidin toimitusvarmuuden yli 95 prosentissa.",
                    "Otin käyttöön uuden CRM-järjestelmän, joka nopeutti tarjousten käsittelyä viikolla."]),
            ]),
            ("Koulutus", [
                ("Tampereen yliopisto", "Tampere", "Pro gradu 5/5", "Kauppatieteiden maisteri, tietojohtaminen", "2016–2018", []),
                ("Tampereen ammattikorkeakoulu", "Tampere", "", "Tradenomi (AMK), liiketalous", "2012–2016", []),
            ]),
            ("Vapaaehtoistoiminta", [
                ("Tampereen Data Women ry", "Tampere", "", "Hallituksen jäsen", "2022–nyt", [
                    "Järjestin kuusi työpajaa, joihin osallistui yhteensä yli 200 henkilöä."]),
            ]),
        ],
        skills_title="Taidot ja kielet",
        skills=[("Tekniset taidot", "Python, SQL, Power BI, Excel"), ("Kielet", "suomi (äidinkieli), englanti (sujuva), ruotsi (hyvä)"),
                ("Työkalut", "Jira, Figma, Microsoft 365"), ("Kiinnostuksen kohteet", "polkujuoksu, kuorolaulu")],
    ),
    "en": dict(
        name="Aino Virtanen",
        contact="+358 40 123 xxxx | <a>aino.virtanen@example.com</a> | Tampere, Finland",
        contact2="LinkedIn: <a>ainovirtanen</a>",
        profile_title="Profile",
        profile="Data analyst with five years of experience in sales reporting and customer data. I turn data into clear reports that help teams make better decisions.",
        sections=[
            ("Experience", [
                ("Lumikide Analytics Oy", "Tampere, Finland", "", "Data Analyst", "Mar 2021–Present", [
                    "Developed a sales reporting model that cut monthly report preparation from three days to four hours.",
                    "Automated customer data cleaning in Python, reducing manual errors by about 60%.",
                    "Trained 12 sales representatives to use Power BI reports independently."]),
                ("Kuusikko Oy", "Helsinki, Finland", "", "Sales Coordinator", "Aug 2018–Feb 2021", [
                    "Coordinated schedules for 40 client projects and kept on-time delivery above 95%.",
                    "Implemented a new CRM system that shortened quote processing by one week."]),
            ]),
            ("Education", [
                ("Tampere University", "Tampere, Finland", "Thesis grade 5/5", "M.Sc. in Economics and Business, Knowledge Management", "2016–2018", []),
                ("Tampere University of Applied Sciences", "Tampere, Finland", "", "Bachelor of Business Administration", "2012–2016", []),
            ]),
            ("Volunteering", [
                ("Tampere Data Women", "Tampere, Finland", "", "Board Member", "2022–Present", [
                    "Organised six workshops with more than 200 participants in total."]),
            ]),
        ],
        skills_title="Skills & Languages",
        skills=[("Technical", "Python, SQL, Power BI, Excel"), ("Languages", "Finnish (native), English (fluent), Swedish (good)"),
                ("Tools", "Jira, Figma, Microsoft 365"), ("Interests", "trail running, choir singing")],
    ),
}


def html(d):
    out = [f"<h1>{d['name']}</h1><p class='contact'>{d['contact']}</p><p class='contact'>{d['contact2']}</p>"]
    out.append(f"<h2>{d['profile_title']}</h2><p>{d['profile']}</p>")
    for title, entries in d["sections"]:
        out.append(f"<h2>{title}</h2>")
        for org, place, extra, role, dates, bullets in entries:
            out.append(f"<div class='row'><span class='org'><b>{org}</b>, <i>{place}</i></span><span>{extra}</span></div>")
            out.append(f"<div class='row'><span class='role'>{role}</span><span class='date'>{dates}</span></div>")
            if bullets:
                out.append("<ul>" + "".join(f"<li>{b}</li>" for b in bullets) + "</ul>")
    out.append(f"<h2>{d['skills_title']}</h2><div class='grid'>")
    out += [f"<p><span class='k'>{k}:</span> <span class='v'>{v}</span></p>" for k, v in d["skills"]]
    out.append("</div>")
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='page'>{''.join(out)}</div></body></html>"


if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 780, "height": 600}, device_scale_factor=2)
        for lang, d in DATA.items():
            pg.set_content(html(d))
            pg.wait_for_timeout(200)
            pg.locator(".page").screenshot(path=str(ROOT / "assets" / f"harvard_{lang}.png"))
            print("saved", lang)
        b.close()
