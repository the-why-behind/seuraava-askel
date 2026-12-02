"""Tulostaa seurantavihkot PDF:ksi / Prints the progress journals to PDF:
tools/tracker_fi.html -> assets/tyonhaun_seuranta.pdf, tools/tracker_en.html -> assets/job_search_tracker.pdf.
Vaatii / needs: pip install playwright && playwright install chromium"""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
FILES = {"fi": "tyonhaun_seuranta.pdf", "en": "job_search_tracker.pdf"}

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    for lang, out in FILES.items():
        pg.goto((ROOT / "tools" / f"tracker_{lang}.html").as_uri())
        pg.wait_for_timeout(500)
        pg.pdf(path=str(ROOT / "assets" / out), format="A4", print_background=True, prefer_css_page_size=True)
        print("saved", out)
    b.close()
