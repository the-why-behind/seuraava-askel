# Seuraava askel · Next Step

**FI:** Maksuton, kaksikielinen (suomi / englanti) työnhaun apuri, joka on tehty Pythonilla ja Streamlitillä. Sovellus ei tallenna tietoja eikä käytä tekoälyä itse: se kokoaa valmiita kehotteita, jotka käyttäjä liittää omaan ChatGPT-, Claude- tai Gemini-keskusteluunsa. Kielen voi vaihtaa sivun oikeasta yläkulmasta.

**EN:** A free, bilingual (Finnish / English) job search helper built with Python and Streamlit. The app stores no data and uses no AI itself: it assembles ready-made prompts that people paste into their own ChatGPT, Claude or Gemini chat. The language can be switched in the top-right corner.

## Välilehdet / Tabs

| FI | EN | Sisältö / Contents |
|---|---|---|
| 🔍 Mistä töitä? | 🔍 Where to find jobs | Job boards, Duunitori and Työmarkkinatori profiles, EURES, hidden jobs, search prompts |
| 📄 Ansioluettelo | 📄 CV | Prompt: assessment → XYZ questions → Harvard-format CV, plus a polish prompt |
| 🔎 Työpaikkailmoitus | 🔎 Job ad | Prompts: keywords, cover letter (questions first), interview practice |
| 💼 LinkedIn ja verkostot | 💼 LinkedIn & networking | Profile guide, posts, connection notes (≤ 200 chars), recommendations, referrals – with message templates and prompts |
| 📊 Hakemukset | 📊 Applications | Downloadable Excel tracker with drop-downs, highlights and an automatic Progress sheet |
| 📚 Teoria | 📚 Know-how | Nine cheat sheets: XYZ, Harvard format, verbs, ATS, cover letter, mistakes, STAR, funnel, rejections |
| ⭐ Edistyminen | ⭐ Progress | Printable 4-page PDF journal, stamp counter and a support prompt |

## Rakenne / Structure

```
app.py                 – sovellus / the app
ui.py                  – käyttöliittymän tekstit / UI texts (fi + en)
content_fi.py          – suomenkieliset sisällöt / Finnish content
content_en.py          – englanninkieliset sisällöt / English content
assets/                – ladattavat tiedostot ja esikatselut / downloads and previews
.streamlit/config.toml – värit / colours
requirements.txt       – vain streamlit / streamlit only
tools/                 – assets-tiedostojen luontiskriptit / scripts that build the assets
```

Tekstejä muokataan tiedostoissa `ui.py`, `content_fi.py` ja `content_en.py`. / Edit texts in `ui.py`, `content_fi.py` and `content_en.py`.

## Käynnistys / Run locally

```
pip install -r requirements.txt
streamlit run app.py
```
Avaa / open `http://localhost:8501`.

## Julkaisu / Publish for free (Streamlit Community Cloud)

1. Luo julkinen GitHub-repositorio ja lataa sinne kaikki tiedostot, myös kansiot `.streamlit`, `assets` ja `tools`. / Create a public GitHub repository and upload all files, including the `.streamlit`, `assets` and `tools` folders.
2. Kirjaudu osoitteessa share.streamlit.io GitHub-tunnuksilla. / Sign in at share.streamlit.io with GitHub.
3. **Create app → Deploy a public app from GitHub** → valitse repositorio, haara `main` ja tiedosto `app.py` / choose the repo, branch `main` and file `app.py`.
4. Valitse osoite ja paina **Deploy**. / Pick an address and press **Deploy**.

Sovellus päivittyy automaattisesti, kun muutat tiedostoja GitHubissa. Jos sitä ei käytetä noin 12 tuntiin, se menee lepotilaan ja herää ensimmäisen kävijän painalluksesta. / The app updates automatically when you change files on GitHub. After about 12 hours without visitors it goes to sleep and wakes up when the next visitor clicks the button.

## Ladattavien tiedostojen uudelleenluonti / Rebuilding the downloads

- Excel: `pip install openpyxl` → `python tools/build_xlsx.py` (luo / builds `hakemukset.xlsx` + `job_applications.xlsx`)
- PDF: muokkaa / edit `tools/tracker_fi.html` ja / and `tools/tracker_en.html` → `pip install playwright && playwright install chromium` → `python tools/build_pdf.py`
- Harvard-esimerkit / Harvard examples: `python tools/build_harvard.py` (luo / builds `assets/harvard_fi.png` + `assets/harvard_en.png`)
- Esikatselukuvat / previews: `assets/preview_fi_1.png`, `preview_fi_2.png`, `preview_en_1.png`, `preview_en_2.png` (sivut 1–2 PDF:stä / pages 1–2 of each PDF)
