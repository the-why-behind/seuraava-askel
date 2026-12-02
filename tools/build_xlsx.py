"""Luo hakemustaulukot / Builds the application trackers:
assets/hakemukset.xlsx (suomi) ja assets/job_applications.xlsx (English).
Ajo / Run: python tools/build_xlsx.py (vaatii openpyxl / needs openpyxl)."""
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import content_en  # noqa: E402
import content_fi  # noqa: E402

ROWS = 200
COBALT, LILAC, INK = "2B44E0", "F1EFFF", "151834"
thin = Side(style="thin", color="DCD8F3")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
white = Side(style="thick", color="FFFFFF")
PILL = Border(left=white, right=white, top=white, bottom=white)
F = "Calibri"

# Vaiheiden värit (tausta, teksti) samassa järjestyksessä kuin vaiheet / stage colours (fill, font) in stage order
STAGE_COLOURS = [
    ("E8ECF4", "3A4660"),  # 0 kiinnostava / interesting
    ("FFF4C2", "6B5300"),  # 1 työn alla / preparing
    ("DCE6FF", "1F3FBF"),  # 2 lähetetty / sent
    ("EEEEEE", "555555"),  # 3 ei vastausta / no response
    ("ECE3FF", "5B3CC4"),  # 4 muistutus / follow-up
    ("D4F3EE", "0E6B5C"),  # 5 yhteydenotto / contacted
    ("E9DDFB", "6A2FB8"),  # 6 ennakkotehtävä / pre-assignment
    ("DDF4DF", "1E7A33"),  # 7 1. haastattelu / first interview
    ("BFE8C5", "145C25"),  # 8 jatkohaastattelu / follow-up interview
    ("C5E8E6", "0D5552"),  # 9 soveltuvuusarviointi / assessment
    ("DDE5DD", "3D4F40"),  # 10 päätös odottaa / awaiting decision
    ("7DD891", "0B3D17"),  # 11 työtarjous / offer
    ("2E8B4E", "FFFFFF"),  # 12 otin vastaan / accepted
    ("F8D3D0", "9B1C14"),  # 13 kielteinen / rejected
    ("E2E2E2", "666666"),  # 14 vetäydyin / withdrew
    ("E2E2E2", "666666"),  # 15 haku peruttu / cancelled
]
NOT_SENT = (0, 1)              # ei vielä lähetetty / not yet sent
RESPONSE = range(5, 13)        # vastaus saatu / got a response
INTERVIEW = range(7, 13)       # haastatteluvaihe / interview stage
OFFER = (11, 12)
CLOSED = (13, 14, 15)          # päättyneet / closed

TEXTS = {
    "fi": dict(
        out="hakemukset.xlsx", support=content_fi.SUPPORT, placeholder="Valitse vaihe ▾", date_fmt="D.M.YYYY",
        sheet1="Hakemukset", sheet2="Edistyminen", sheet3="Listat",
        stages=["Kiinnostava paikka", "Hakemus työn alla", "Hakemus lähetetty", "Ei vastausta",
                "Muistutus lähetetty", "Yhteydenotto", "Ennakkotehtävä", "Ensimmäinen haastattelu",
                "Jatkohaastattelu", "Soveltuvuusarviointi", "Päätös odottaa", "Työtarjous",
                "Otin paikan vastaan", "Kielteinen vastaus", "Vetäydyin hausta", "Haku peruttu"],
        sources=["LinkedIn", "Duunitori", "Työmarkkinatori", "Yrityksen sivut", "Suositus tai verkosto",
                 "Rekrytointiyritys", "Avoin hakemus", "Muu"],
        contracts=["Vakituinen", "Määräaikainen", "Osa-aikainen", "Harjoittelu", "Keikkatyö"],
        modes=["Paikan päällä", "Hybridi", "Etätyö"],
        interest=["★", "★★", "★★★"],
        cols=["Nro", "Yritys", "Tehtävä", "Linkki ilmoitukseen", "Hakupäivä", "Vaihe",
              "Yhteyshenkilö (nimi, sähköposti)", "Seuraava askel (pvm)", "Palkka", "Muistiinpanot"],
        err_list=("Valitse luettelosta", "Valitse vaihtoehto pudotusvalikosta."),
        err_date=("Päivämäärä", "Anna päivämäärä, esimerkiksi 2.12.2026"),
        title="Työnhakuni edistyminen",
        sub="Tämä välilehti päivittyy itsestään. Pidä vain kirjaa hakemuksistasi Hakemukset-välilehdellä.",
        word="Päivän sana", numbers="Luvut", stamps="Leimat",
        stats=["Lähetetyt hakemukset", "Viimeisen 7 päivän aikana", "Yhteydenotot", "Haastattelut", "Työtarjoukset"],
        hdr=["Saavutus", "Miten saavutetaan", "Tila", "Sinulle"],
        done="★ saavutettu", left="jäljellä ",
        ms=[("Ensimmäinen hakemus", "1 lähetetty hakemus", "Ensimmäinen hakemus on lähetetty! Nyt olet virallisesti mukana."),
            ("Viisi hakemusta", "5 hakemusta", "Viisi hakemusta ja hyvä rytmi. Jatka samaan malliin!"),
            ("Kymmenen hakemusta", "10 hakemusta", "Hienoa, olet lähettänyt jo 10 hakemusta! Jokainen uusi hakemus parantaa mahdollisuuksiasi."),
            ("25 hakemusta", "25 hakemusta", "Takanasi on 25 hakemusta, paljon työtä ja sinnikkyyttä."),
            ("Puolisataa", "50 hakemusta", "50 hakemusta. Tällainen sitkeys palkitaan vielä."),
            ("Viikon rytmi", "5 hakemusta 7 päivässä", "Upea tahti! Muista myös levätä."),
            ("Sinut huomattiin", "ensimmäinen yhteydenotto", "Työnantaja otti yhteyttä. Ansioluettelosi toimii!"),
            ("Ensimmäinen haastattelu", "kutsu haastatteluun", "Sinut kutsuttiin haastatteluun! Valmistele pari tarinaa STAR-menetelmällä."),
            ("Työtarjous!", "työtarjous", "Onnittelut työtarjouksesta! Kaikki työ kannatti.")],
        footer="Kielteiset vastaukset kuuluvat työnhakuun. Seuraa asioita, joihin voit itse vaikuttaa: hakemuksia, valmistautumista ja uusia kontakteja.",
    ),
    "en": dict(
        out="job_applications.xlsx", support=content_en.SUPPORT, placeholder="Choose stage ▾", date_fmt="D MMM YYYY",
        sheet1="Applications", sheet2="Progress", sheet3="Lists",
        stages=["Interesting role", "Preparing application", "Application sent", "No response",
                "Follow-up sent", "Contacted", "Pre-assignment", "First interview",
                "Follow-up interview", "Aptitude assessment", "Awaiting decision", "Job offer",
                "Accepted offer", "Rejected", "Withdrew", "Hiring cancelled"],
        sources=["LinkedIn", "Duunitori", "Työmarkkinatori", "Company website", "Referral or network",
                 "Recruitment agency", "Open application", "Other"],
        contracts=["Permanent", "Fixed-term", "Part-time", "Internship", "Gig work"],
        modes=["On-site", "Hybrid", "Remote"],
        interest=["★", "★★", "★★★"],
        cols=["No.", "Company", "Role", "Link to job ad", "Date applied", "Stage",
              "Contact (name, email)", "Next step (date)", "Salary", "Notes"],
        err_list=("Choose from the list", "Pick an option from the drop-down list."),
        err_date=("Date", "Enter a date, for example 2 Dec 2026"),
        title="My job search progress",
        sub="This sheet updates itself. Just keep track of your applications on the Applications sheet.",
        word="Word of the day", numbers="Numbers", stamps="Stamps",
        stats=["Applications sent", "In the last 7 days", "Responses", "Interviews", "Offers"],
        hdr=["Achievement", "How to earn it", "Status", "For you"],
        done="★ earned", left="to go: ",
        ms=[("First application", "1 application sent", "Your first application is out! You're officially in the game."),
            ("Five applications", "5 applications", "Five applications and a good rhythm. Keep it up!"),
            ("Ten applications", "10 applications", "Well done, you've sent 10 applications! Every new one improves your chances."),
            ("25 applications", "25 applications", "25 applications is serious work and real persistence."),
            ("Fifty", "50 applications", "50 applications. Persistence like this will pay off."),
            ("Weekly rhythm", "5 applications in 7 days", "Great pace! Remember to rest too."),
            ("You got noticed", "first response from an employer", "An employer got in touch. Your CV works!"),
            ("First interview", "an interview invitation", "You've been invited to an interview! Prepare a couple of STAR stories."),
            ("Job offer!", "a job offer", "Congratulations on your offer! All that work paid off.")],
        footer="Rejections are part of job searching. Count the steps you control: applications, preparation and new contacts.",
    ),
}

# Sarakkeet / columns: (leveys / width, tyyppi / kind)
COLS = [(10, "nro"), (24, "text"), (26, "text"), (30, "text"), (17, "date"), (26, "stage"),
        (30, "text"), (21, "date"), (14, "text"), (40, "notes")]
COL = {kind: i + 1 for i, (_, kind) in enumerate(COLS) if kind not in ("text", "date")}
DATE_COL, STAGE_COL, NEXT_COL = 5, 6, 8


def fill(c):
    return PatternFill("solid", start_color=c, end_color=c)


def build(lang: str) -> Path:
    t = TEXTS[lang]
    st, last = t["stages"], ROWS + 1
    q = lambda s: f'"{s}"'  # noqa: E731
    letter = get_column_letter
    SL, DL, NL = letter(STAGE_COL), letter(DATE_COL), letter(NEXT_COL)
    wb = Workbook()

    # ------------------------------------------------ hakemukset / applications
    ws = wb.active
    ws.title = t["sheet1"]
    for i, (name, (w, kind)) in enumerate(zip(t["cols"], COLS), 1):
        c = ws.cell(row=1, column=i, value=name)
        c.font = Font(name=F, bold=True, color="FFFFFF", size=11)
        c.fill = fill(COBALT)
        c.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[letter(i)].width = w
    ws.row_dimensions[1].height = 34
    for r in range(2, ROWS + 2):
        ws.row_dimensions[r].height = 22
    for r in range(2, last + 1):
        ws.cell(row=r, column=1, value=r - 1).font = Font(name=F, color="8A8DAA")
        for col, (_, kind) in enumerate(COLS, 1):
            cell = ws.cell(row=r, column=col)
            cell.border = BOX
            cell.alignment = Alignment(vertical="top", wrap_text=kind == "notes", horizontal="center" if kind == "interest" else None)
            if col != 1:
                cell.font = Font(name=F, color=INK)
            if kind == "date":
                cell.number_format = t["date_fmt"]
            if kind == "stage":
                cell.value = t["placeholder"]
                cell.border = PILL
                cell.alignment = Alignment(vertical="center", indent=1)
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = f"A1:{letter(len(COLS))}{last}"

    # ------------------------------------------------ listat / lists (piilotettu / hidden)
    ls = wb.create_sheet(t["sheet3"])
    lists = [("stage", st)]
    for j, (kind, values) in enumerate(lists, 1):
        for i, v in enumerate(values, 1):
            ls.cell(row=i, column=j, value=v)
        col = letter(COL[kind])
        ref = f"'{t['sheet3']}'!${letter(j)}$1:${letter(j)}${len(values)}"
        dv = DataValidation(type="list", formula1=ref, allow_blank=True, showErrorMessage=True,
                            errorTitle=t["err_list"][0], error=t["err_list"][1])
        dv.add(f"{col}2:{col}{last}")
        ws.add_data_validation(dv)
    ls.sheet_state = "hidden"

    dd = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True, showErrorMessage=True,
                        errorTitle=t["err_date"][0], error=t["err_date"][1])
    dd.add(f"{DL}2:{DL}{last}")
    dd.add(f"{NL}2:{NL}{last}")
    ws.add_data_validation(dd)

    # ------------------------------------------------ värit / colours
    full = f"A2:{letter(len(COLS))}{last}"
    closed = ",".join(f"${SL}2={q(st[i])}" for i in CLOSED)
    not_stage = f"A2:{letter(STAGE_COL - 1)}{last} {letter(STAGE_COL + 1)}2:{letter(len(COLS))}{last}"
    ws.conditional_formatting.add(not_stage, FormulaRule(formula=[f"OR({closed})"], font=Font(color="9A9DB5")))
    ws.conditional_formatting.add(f"{SL}2:{SL}{last}", FormulaRule(
        formula=[f"${SL}2={q(t['placeholder'])}"], fill=fill("EEEEF2"), font=Font(color="8A8DAA"), stopIfTrue=True))
    for i, (bg, fg) in enumerate(STAGE_COLOURS):
        ws.conditional_formatting.add(f"{SL}2:{SL}{last}", FormulaRule(
            formula=[f"${SL}2={q(st[i])}"], fill=fill(bg), font=Font(bold=True, color=fg), stopIfTrue=True))
    done_stages = ",".join(f"${SL}2<>{q(st[i])}" for i in (*OFFER, *CLOSED))
    ws.conditional_formatting.add(f"{NL}2:{NL}{last}", FormulaRule(
        formula=[f'AND(${NL}2<>"",${NL}2<=TODAY(),{done_stages})'], fill=fill("FFE3C7"), font=Font(bold=True, color="8A3B00")))

    # ------------------------------------------------ edistyminen / progress
    ps = wb.create_sheet(t["sheet2"], 1)
    ps.sheet_view.showGridLines = False
    for col, w in zip("ABCDE", (4, 30, 34, 18, 58)):
        ps.column_dimensions[col].width = w
    S = f"'{t['sheet1']}'!${SL}$2:${SL}${last}"
    D = f"'{t['sheet1']}'!${DL}$2:${DL}${last}"

    ps["B2"] = t["title"]
    ps["B2"].font = Font(name=F, size=22, bold=True, color=COBALT)
    ps["B3"] = t["sub"]
    ps["B3"].font = Font(name=F, italic=True, color="585C7E")

    sup = t["support"]
    ps["B5"] = t["word"]
    ps["B5"].font = Font(name=F, bold=True, color="8A3B00")
    ps.merge_cells("C5:E5")
    ps["C5"] = f'=INDEX($H$2:$H${len(sup) + 1},MOD(TODAY(),{len(sup)})+1)'
    ps["C5"].font = Font(name=F, size=13, italic=True, color=INK)
    for c in ("B5", "C5", "D5", "E5"):
        ps[c].fill = fill("FFF1E3")
    ps.row_dimensions[5].height = 30
    ps["C5"].alignment = Alignment(vertical="center", wrap_text=True)
    ps["B5"].alignment = Alignment(vertical="center", indent=1)
    for i, s in enumerate(sup, 2):
        ps.cell(row=i, column=8, value=s)
    ps.column_dimensions["H"].hidden = True

    def count(idx):
        return "SUM(COUNTIF(" + S + ",{" + ",".join(q(st[i]) for i in idx) + "}))"

    applied = f'(COUNTIF({S},"?*")-{count(NOT_SENT)}-COUNTIF({S},{q(t["placeholder"])}))'
    week = (f'=COUNTIFS({D},">="&(TODAY()-6),{D},"<="&TODAY(),{S},"?*")'
            f'-COUNTIFS({D},">="&(TODAY()-6),{D},"<="&TODAY(),{S},{q(st[0])})'
            f'-COUNTIFS({D},">="&(TODAY()-6),{D},"<="&TODAY(),{S},{q(st[1])})'
            f'-COUNTIFS({D},">="&(TODAY()-6),{D},"<="&TODAY(),{S},{q(t["placeholder"])})')
    formulas = [f"={applied}", week, f"={count(RESPONSE)}", f"={count(INTERVIEW)}", f"={count(OFFER)}"]
    ps["B7"] = t["numbers"]
    ps["B7"].font = Font(name=F, size=14, bold=True, color=INK)
    for i, (label, formula) in enumerate(zip(t["stats"], formulas), 8):
        a, b = ps.cell(row=i, column=2, value=label), ps.cell(row=i, column=3, value=formula)
        a.font = Font(name=F, color="585C7E")
        b.font = Font(name=F, size=16, bold=True, color=COBALT)
        b.alignment = Alignment(horizontal="left")
        for c in (a, b):
            c.fill = fill(LILAC)
            c.border = Border(bottom=Side(style="thin", color="FFFFFF"))
        ps.row_dimensions[i].height = 24
    r_applied, r_week, r_reply, r_inter, r_offer = 8, 9, 10, 11, 12

    ps["B14"] = t["stamps"]
    ps["B14"].font = Font(name=F, size=14, bold=True, color=INK)
    for j, h in enumerate(t["hdr"], 2):
        c = ps.cell(row=15, column=j, value=h)
        c.font = Font(name=F, bold=True, color="FFFFFF")
        c.fill = fill(COBALT)

    sources = [(r_applied, 1), (r_applied, 5), (r_applied, 10), (r_applied, 25), (r_applied, 50),
               (r_week, 5), (r_reply, 1), (r_inter, 1), (r_offer, 1)]
    for i, ((name, how, msg), (src, n)) in enumerate(zip(t["ms"], sources), 16):
        ps.cell(row=i, column=2, value=name).font = Font(name=F, bold=True, color=INK)
        ps.cell(row=i, column=3, value=how).font = Font(name=F, color="585C7E")
        ps.cell(row=i, column=4, value=f'=IF($C${src}>={n},"{t["done"]}","{t["left"]}"&({n}-$C${src}))')
        ps.cell(row=i, column=5, value=f'=IF($C${src}>={n},"{msg}","")')
        ps.cell(row=i, column=5).alignment = Alignment(wrap_text=True, vertical="center")
        for j in range(2, 6):
            ps.cell(row=i, column=j).border = Border(bottom=thin)
            if j < 5:
                ps.cell(row=i, column=j).alignment = Alignment(vertical="center")
        ps.row_dimensions[i].height = 32
    end = 16 + len(t["ms"]) - 1
    ps.conditional_formatting.add(f"B16:E{end}", FormulaRule(formula=['LEFT($D16,1)="★"'], fill=fill("FFE3C7")))
    ps.conditional_formatting.add(f"D16:D{end}", FormulaRule(formula=['LEFT($D16,1)="★"'], font=Font(bold=True, color="8A3B00")))
    ps.cell(row=end + 2, column=2, value=t["footer"]).font = Font(name=F, italic=True, color="585C7E")

    for sh in (ws, ps):
        sh.page_setup.orientation = "landscape" if sh is ws else "portrait"
        sh.page_setup.paperSize = sh.PAPERSIZE_A4
        sh.sheet_properties.pageSetUpPr.fitToPage = True
        sh.page_setup.fitToWidth = 1
        sh.page_setup.fitToHeight = 0
    ws.print_title_rows = "1:1"
    wb.active = 0
    out = ROOT / "assets" / t["out"]
    out.parent.mkdir(exist_ok=True)
    wb.save(out)
    return out


if __name__ == "__main__":
    for lang in TEXTS:
        print("saved", build(lang))
