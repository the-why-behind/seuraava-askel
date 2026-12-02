"""Luo hakemustaulukot / Builds the application trackers:
assets/hakemukset.xlsx (suomi) ja assets/job_applications.xlsx (English).
Ajo / Run: python tools/build_xlsx.py (vaatii openpyxl / needs openpyxl)."""
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import content_en  # noqa: E402
import content_fi  # noqa: E402

ROWS = 200
COBALT, LILAC, INK = "2B44E0", "F1EFFF", "151834"
thin = Side(style="thin", color="DCD8F3")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
F = "Calibri"

# Vaiheiden järjestys / stage order:
# 0 want to apply, 1 applied, 2 no response, 3 response, 4 pre-assignment, 5 interview, 6 final, 7 offer, 8 rejected
TEXTS = {
    "fi": dict(
        out="hakemukset.xlsx", support=content_fi.SUPPORT, date_fmt="D.M.YYYY",
        sheet1="Hakemukset", sheet2="Edistyminen",
        stages=["Haluan hakea", "Haettu", "Ei vastausta", "Yhteydenotto", "Ennakkotehtävä",
                "Haastattelu", "Loppuvaihe", "Työtarjous", "Kielteinen"],
        cols=["Nro", "Yritys", "Tehtävä", "Linkki ilmoitukseen", "Hakupäivä", "Vaihe",
              "Yhteyshenkilö (nimi, sähköposti)", "Seuraava askel (pvm)", "Palkka", "Muistiinpanot"],
        err_stage=("Vaihe", "Valitse vaihe luettelosta"),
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
        out="job_applications.xlsx", support=content_en.SUPPORT, date_fmt="D MMM YYYY",
        sheet1="Applications", sheet2="Progress",
        stages=["Want to apply", "Applied", "No response", "Response", "Pre-assignment",
                "Interview", "Final stage", "Offer", "Rejected"],
        cols=["No.", "Company", "Role", "Link to job ad", "Date applied", "Stage",
              "Contact (name, email)", "Next step (date)", "Salary", "Notes"],
        err_stage=("Stage", "Choose a stage from the list"),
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


def fill(c):
    return PatternFill("solid", start_color=c, end_color=c)


def build(lang: str) -> Path:
    t = TEXTS[lang]
    st, last = t["stages"], ROWS + 1
    q = lambda s: f'"{s}"'  # noqa: E731
    wb = Workbook()

    # ------------------------------------------------ hakemukset / applications
    ws = wb.active
    ws.title = t["sheet1"]
    widths = [5, 24, 26, 30, 13, 17, 26, 15, 12, 40]
    for i, (name, w) in enumerate(zip(t["cols"], widths), 1):
        c = ws.cell(row=1, column=i, value=name)
        c.font = Font(name=F, bold=True, color="FFFFFF", size=11)
        c.fill = fill(COBALT)
        c.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[c.column_letter].width = w
    ws.row_dimensions[1].height = 30
    for r in range(2, last + 1):
        ws.cell(row=r, column=1, value=r - 1).font = Font(name=F, color="8A8DAA")
        for col in range(1, 11):
            cell = ws.cell(row=r, column=col)
            cell.border = BOX
            cell.alignment = Alignment(vertical="top", wrap_text=col == 10)
            if col != 1:
                cell.font = Font(name=F, color=INK)
        ws.cell(row=r, column=5).number_format = t["date_fmt"]
        ws.cell(row=r, column=8).number_format = t["date_fmt"]
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = f"A1:J{last}"

    dv = DataValidation(type="list", formula1='"' + ",".join(st) + '"', allow_blank=True, showErrorMessage=True,
                        errorTitle=t["err_stage"][0], error=t["err_stage"][1])
    dv.add(f"F2:F{last}")
    ws.add_data_validation(dv)
    dd = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True, showErrorMessage=True,
                        errorTitle=t["err_date"][0], error=t["err_date"][1])
    dd.add(f"E2:E{last}")
    dd.add(f"H2:H{last}")
    ws.add_data_validation(dd)

    rng = f"A2:J{last}"
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'$F2={q(st[7])}'], fill=fill("D7F5E5"), font=Font(bold=True, color="11784A")))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'$F2={q(st[8])}'], font=Font(color="9A9DB5")))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'OR($F2={q(st[5])},$F2={q(st[6])})'], fill=fill("E6E9FF")))
    ws.conditional_formatting.add(f"H2:H{last}", FormulaRule(
        formula=[f'AND($H2<>"",$H2<=TODAY(),$F2<>{q(st[7])},$F2<>{q(st[8])})'], fill=fill("FFE3C7"), font=Font(bold=True, color="8A3B00")))

    # ------------------------------------------------ edistyminen / progress
    ps = wb.create_sheet(t["sheet2"])
    ps.sheet_view.showGridLines = False
    for col, w in zip("ABCDE", (4, 30, 34, 18, 58)):
        ps.column_dimensions[col].width = w
    S = f"'{t['sheet1']}'!$F$2:$F${last}"
    D = f"'{t['sheet1']}'!$E$2:$E${last}"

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

    applied = f'(COUNTIF({S},"?*")-COUNTIF({S},{q(st[0])}))'
    reply = ",".join(q(s) for s in st[3:8])
    inter = ",".join(q(s) for s in st[5:8])
    formulas = [
        f"={applied}",
        f'=COUNTIFS({D},">="&(TODAY()-6),{D},"<="&TODAY(),{S},"<>{st[0]}",{S},"?*")',
        f'=SUM(COUNTIF({S},{{{reply}}}))',
        f'=SUM(COUNTIF({S},{{{inter}}}))',
        f'=COUNTIF({S},{q(st[7])})',
    ]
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
