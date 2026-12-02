"""Käyttöliittymän tekstit / User interface texts."""

UI = {
    "fi": {
        "lang_label": "Kieli / Language",
        "site_name": "Seuraava askel",
        "title": "Työnhaun työkalupakki",
        "tagline": "Askel kerrallaan kohti uutta työtä",
        "subtitle": "Valitse tehtävä, kopioi valmis kehote ja liitä se tekoälykeskusteluun. Tekoäly hoitaa loput. Lisäksi saat hakemustaulukon, LinkedIn-vinkit, teoriaa ja edistymisen seurannan.",
        "privacy": "Sovellus ei kerää eikä tallenna tietojasi. Tekoälyä käytät omalla tililläsi.",
        "ai_caption": "Voit käyttää mitä tahansa tekoälyä omalla tililläsi. Ilmainen versio riittää hyvin. Esimerkiksi:",
        "open": "Avaa",
        "copy_hint": "Kopioi kehote oikean yläkulman kuvakkeesta.",
        "copy_hint_msg": "Kopioi viesti oikean yläkulman kuvakkeesta ja täydennä hakasulkeissa olevat kohdat.",
        "tabs": ["📄 Ansioluettelo", "🔎 Työpaikkailmoitus", "💼 LinkedIn ja verkostot", "📊 Hakemukset", "📚 Teoria", "⭐ Edistyminen"],
        # Ansioluettelo
        "cv_header": "Vanhasta ansioluettelosta Harvard-malliin",
        "cv_intro": "Kolme kehotetta, jotka liität samaan tekoälykeskusteluun yksi kerrallaan. Ensin tekoäly arvioi ansioluettelosi, sitten se kysyy saavutuksistasi ja lopuksi kirjoittaa uuden version Harvard-mallin mukaan.",
        "refine_header": "Viimeistely (vapaaehtoinen)",
        # Työpaikkailmoitus
        "vac_header": "Työpaikkailmoituksesta avainsanoihin ja hakemukseen",
        "vac_intro": "Kopioi kehote ja liitä se tekoälykeskusteluun yhdessä työpaikkailmoituksen kanssa. Voit liittää mukaan myös ansioluettelosi.",
        "vac_tabs": ["1. Avainsanat", "2. Työhakemus", "3. Haastatteluharjoitus"],
        # LinkedIn
        "li_header": "LinkedIn ja verkostot",
        "li_intro": "Näin teet profiilistasi helposti löydettävän, kirjoitat julkaisuja, lähetät yhteyspyyntöjä ja pyydät suosituksia. Mukana on valmiita viestipohjia ja kehotteita.",
        "li_tabs": ["Profiili", "Julkaisut", "Yhteyspyynnöt", "Suositukset", "Referral"],
        "templates": "Viestipohjat",
        "chars": "merkkiä",
        # Hakemukset
        "apps_header": "Hakemustaulukko",
        "apps_intro": "Lataa taulukko ja pidä siinä kirjaa hakemuksistasi: mihin ja milloin hait, missä vaiheessa haku on ja milloin kannattaa muistuttaa itsestäsi.",
        "apps_list": """
**Excel-tiedoston sisältö**
- **Hakemukset**-välilehdellä on tilaa 200 hakemukselle: yritys, tehtävä, linkki, päivämäärä, vaihe, yhteyshenkilö, seuraava askel, palkka ja muistiinpanot.
- Vaihe valitaan pudotusvalikosta, ja haastattelut ja työtarjoukset näkyvät väreinä.
- *Seuraava askel* -päivämäärä muuttuu oranssiksi, kun on aika muistuttaa itsestäsi.
- **Edistyminen**-välilehti laskee kaiken itse: lähetetyt hakemukset, yhteydenotot ja haastattelut. Se myös antaa leimoja ja onnitteluja, esimerkiksi *Hienoa, olet lähettänyt jo 10 hakemusta!*
- Joka päivä näet uuden kannustavan lauseen.
""",
        "apps_btn": "⬇️ Lataa hakemustaulukko (.xlsx)",
        "apps_info": "Toimii Excelissä, Google Sheetsissä (Tiedosto > Tuo) ja LibreOfficessa. Tulostettava versio löytyy Edistyminen-välilehdeltä.",
        "xlsx": "hakemukset.xlsx",
        # Teoria
        "th_header": "Työnhaun teoriaa",
        "th_intro": "Lyhyitä muistilistoja siitä, miten kirjoitat ansioluettelon ja hakemuksen, pääset läpi rekrytointijärjestelmistä ja onnistut haastattelussa.",
        # Edistyminen
        "pr_header": "Edistymisen seuranta",
        "for_you": "Sinulle tänään:",
        "pr_list": """
**Tulostettava seurantavihko, 4 A4-sivua**
1. **Leimat:** 12 tavoitetta päivitetystä ansioluettelosta työtarjoukseen ja jokaiseen kannustava viesti.
2. **50 hakemusta:** väritä ruutu jokaisesta hakemuksesta. Kohdissa 10, 25 ja 50 odottavat tähti ja kehu. Mukana on myös viikkosuunnitelma.
3. **Hakemukseni:** taulukko, jonka voit täyttää käsin.
4. **Pienet voitot:** mitä tehdä, kun tuntuu raskaalta, ja tilaa omille vahvuuksillesi.

Voit tulostaa vihkon tai täyttää sitä tabletilla.
""",
        "pdf_btn": "⬇️ Lataa seurantavihko (PDF)",
        "pdf": "tyonhaun_seuranta.pdf",
        "where": "Missä mennään?",
        "applied_q": "Montako hakemusta olet jo lähettänyt?",
        "interviews_q": "Monessako työhaastattelussa olet ollut?",
        "milestones": [(1, "Ensimmäinen hakemus", "Nyt olet virallisesti mukana!"),
                       (5, "Viisi hakemusta", "Hyvä rytmi on löytynyt. Jatka samaan malliin!"),
                       (10, "Kymmenen hakemusta", "Hienoa, olet lähettänyt jo 10 hakemusta! Jokainen uusi hakemus parantaa mahdollisuuksiasi."),
                       (25, "25 hakemusta", "Takanasi on paljon työtä ja sinnikkyyttä."),
                       (50, "Puolisataa", "Tällainen sitkeys palkitaan vielä.")],
        "to_next": "Seuraavaan leimaan ”{name}” on jäljellä {n}",
        "all_done": "Olet kerännyt kaikki hakemusleimat. Sinnikkyytesi on uskomatonta!",
        "int_info": "🎤 Sinut on jo kutsuttu haastatteluun, joten ansioluettelosi toimii. Kertaa STAR-menetelmä Teoria-välilehdeltä.",
        "celebrate": "Juhlista edistymistäsi 🎉",
        "support_h": "Kaipaatko tukea?",
        "footer": "Tehty välittäen kaikille työnhakijoille. Sovellus ei tallenna eikä välitä tietojasi eteenpäin.",
    },
    "en": {
        "lang_label": "Kieli / Language",
        "site_name": "Next Step",
        "title": "Job search toolkit",
        "tagline": "One step at a time towards a new job",
        "subtitle": "Pick a task, copy a ready-made prompt and paste it into an AI chat. The AI does the rest. You also get an application tracker, LinkedIn tips, job search know-how and progress tracking.",
        "privacy": "This app doesn't collect or store your data. You use AI with your own account.",
        "ai_caption": "You can use any AI tool with your own account. The free version works fine. For example:",
        "open": "Open",
        "copy_hint": "Copy the prompt with the icon in the top-right corner.",
        "copy_hint_msg": "Copy the message with the icon in the top-right corner and fill in the parts in square brackets.",
        "tabs": ["📄 CV", "🔎 Job ad", "💼 LinkedIn & networking", "📊 Applications", "📚 Know-how", "⭐ Progress"],
        "cv_header": "From your old CV to the Harvard format",
        "cv_intro": "Three prompts to paste into the same AI chat, one at a time. First the AI assesses your CV, then it asks about your achievements, and finally it writes a new version in the Harvard format.",
        "refine_header": "Final polish (optional)",
        "vac_header": "From a job ad to keywords and a cover letter",
        "vac_intro": "Copy a prompt and paste it into an AI chat together with the job ad. You can include your CV as well.",
        "vac_tabs": ["1. Keywords", "2. Cover letter", "3. Interview practice"],
        "li_header": "LinkedIn & networking",
        "li_intro": "How to make your profile easy to find, write posts, send connection requests and ask for recommendations. Includes ready-made message templates and prompts.",
        "li_tabs": ["Profile", "Posts", "Connection requests", "Recommendations", "Referrals"],
        "templates": "Message templates",
        "chars": "characters",
        "apps_header": "Application tracker",
        "apps_intro": "Download the spreadsheet and keep track of your applications: where and when you applied, what stage each one is at and when to follow up.",
        "apps_list": """
**What's in the Excel file**
- The **Applications** sheet has room for 200 applications: company, role, link, date, stage, contact, next step, salary and notes.
- You pick the stage from a drop-down list, and interviews and offers are highlighted in colour.
- The *Next step* date turns orange when it's time to follow up.
- The **Progress** sheet does all the counting for you: applications sent, responses and interviews. It also awards stamps and congratulations, such as *Well done, you've sent 10 applications!*
- A new word of encouragement appears every day.
""",
        "apps_btn": "⬇️ Download the application tracker (.xlsx)",
        "apps_info": "Works in Excel, Google Sheets (File > Import) and LibreOffice. You'll find a printable version on the Progress tab.",
        "xlsx": "job_applications.xlsx",
        "th_header": "Job search know-how",
        "th_intro": "Short cheat sheets on writing a CV and cover letter, getting through applicant tracking systems and succeeding in interviews.",
        "pr_header": "Progress tracker",
        "for_you": "For you today:",
        "pr_list": """
**Printable progress journal, 4 A4 pages**
1. **Stamps:** 12 goals from an updated CV to a job offer, each with a word of encouragement.
2. **50 applications:** colour in a box for every application. Stars and praise await at 10, 25 and 50. There's also a weekly plan.
3. **My applications:** a table to fill in by hand.
4. **Small wins:** what to do when things feel hard, and space for your strengths.

Print it or fill it in on a tablet.
""",
        "pdf_btn": "⬇️ Download the progress journal (PDF)",
        "pdf": "job_search_tracker.pdf",
        "where": "Where am I now?",
        "applied_q": "How many applications have you sent so far?",
        "interviews_q": "How many job interviews have you had?",
        "milestones": [(1, "First application", "You're officially in the game!"),
                       (5, "Five applications", "You've found a good rhythm. Keep it up!"),
                       (10, "Ten applications", "Well done, you've sent 10 applications! Every new one improves your chances."),
                       (25, "25 applications", "That's a lot of work and real persistence."),
                       (50, "Fifty", "Persistence like this will pay off.")],
        "to_next": "{n} to go until the next stamp, \"{name}\"",
        "all_done": "You've collected every application stamp. Your persistence is incredible!",
        "int_info": "🎤 You've already been invited to interviews, so your CV works. Brush up on the STAR method on the Know-how tab.",
        "celebrate": "Celebrate your progress 🎉",
        "support_h": "Need some support?",
        "footer": "Made with care for everyone looking for work. This app doesn't store or share your data.",
    },
}
