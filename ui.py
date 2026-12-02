"""Käyttöliittymän tekstit / User interface texts."""

UI = {
    "fi": {
        "lang_label": "Kieli / Language",
        "title": "Seuraava askel",
        "subtitle": "Valmiit tekoälykehotteet, hakemustaulukko, LinkedIn-vinkit, teoriaa ja edistymisen seuranta – kaikki, mitä tarvitset rauhalliseen ja järjestelmälliseen työnhakuun.",
        "privacy": "Sovellus ei tallenna mitään: kaikki kirjoittamasi pysyy vain tässä selainvälilehdessä.",
        "open": "Avaa",
        "copy_hint": "Kopioi teksti oikean yläkulman kuvakkeesta ja liitä se tekoälykeskusteluun.",
        "copy_hint_msg": "Kopioi viesti oikean yläkulman kuvakkeesta ja täydennä [hakasulkeissa] olevat kohdat.",
        "tabs": ["📄 Ansioluettelo", "🔎 Työpaikkailmoitus", "💼 LinkedIn ja verkostot", "📊 Hakemukset", "📚 Teoria", "⭐ Edistyminen"],
        # CV
        "cv_header": "Vanha ansioluettelo → Harvard-malli",
        "cv_intro": "Liitä ansioluettelosi, niin sovellus kokoaa siitä kehotteen. Kopioi kehote mihin tahansa tekoälykeskusteluun: tekoäly arvioi ansioluettelosi, esittää XYZ-kaavaan perustuvia kysymyksiä ja kirjoittaa vastaustesi pohjalta uuden version Harvard-mallin mukaan.",
        "cv_note": "Tekstiä ei ole pakko liittää tähän – voit myös liittää ansioluettelotiedoston suoraan tekoälykeskusteluun. Jos et halua jakaa henkilötietojasi, korvaa puhelinnumero ja osoite merkinnällä ”[piilotettu]”.",
        "cv_text": "Ansioluettelon teksti (vapaaehtoinen)",
        "cv_ph": "Kopioi ansioluettelosi tähän",
        "cv_lang": "Uuden ansioluettelon kieli",
        "step1": "Vaihe 1",
        "step2": "Vaihe 2 (vapaaehtoinen)",
        "cv_prompt": "Kehote: arviointi, XYZ-kysymykset ja uusi ansioluettelo",
        "wish": "Mitä valmiissa ansioluettelossa pitäisi vielä muuttaa?",
        "wish_ph": "Esimerkiksi: tiivistä yhdelle sivulle tai korosta projektinhallintaa",
        "refine_prompt": "Kehote: viimeistely",
        # Vacancy
        "vac_header": "Työpaikkailmoitus → avainsanat ja hakemus",
        "vac_intro": "Liitä työpaikkailmoitus. Voit lisätä myös ansioluettelosi, jolloin tekoäly vertaa sitä ilmoitukseen.",
        "vac_text": "Työpaikkailmoituksen teksti",
        "vac_ph": "Kopioi koko ilmoitus tähän",
        "vac_cv": "Ansioluettelosi (vapaaehtoinen)",
        "vac_tabs": ["1. Avainsanat", "2. Työhakemus", "3. Haastatteluharjoitus"],
        "kw_intro": "Tekoäly poimii ilmoituksesta taidot, työkalut ja ilmaukset, jotka kannattaa nostaa esiin ansioluettelossa.",
        "kw_prompt": "Kehote: ilmoituksen analyysi",
        "letter_lang": "Hakemuksen kieli",
        "same_as_ad": "Sama kuin ilmoituksessa",
        "letter_intro": "Tekoäly kysyy ensin motivaatiostasi, aiemmasta kokemuksestasi, taidoistasi ja siitä, mitä voit tuoda yritykselle. Sen jälkeen se kirjoittaa vastaustesi pohjalta työhakemuksen.",
        "letter_prompt": "Kehote: työhakemus",
        "int_intro": "Tekoäly järjestää harjoitushaastattelun: se esittää kysymykset yksi kerrallaan ja antaa palautetta.",
        "int_prompt": "Kehote: haastatteluharjoitus",
        # LinkedIn
        "li_header": "LinkedIn ja verkostot",
        "li_intro": "Näin teet profiilistasi löydettävän, kirjoitat julkaisuja, lähetät yhteyspyyntöjä ja pyydät suosituksia. Mukana valmiit viestipohjat ja tekoälykehotteet.",
        "li_tabs": ["Profiili", "Julkaisut", "Yhteyspyynnöt", "Suositukset", "Referral"],
        "li_cv": "Ansioluettelosi tai nykyiset profiilitekstisi (vapaaehtoinen)",
        "li_target": "Tavoitetehtävä",
        "li_target_ph": "Esimerkiksi riskienhallinnan asiantuntija",
        "li_profile_prompt": "Kehote: LinkedIn-profiilin parantaminen",
        "li_role": "Ammattisi tai tavoitetehtäväsi",
        "li_topic": "Julkaisun aihe (vapaaehtoinen)",
        "li_topic_ph": "Esimerkiksi viimeisin projektisi tai kurssi, jonka suoritit",
        "li_posts_prompt": "Kehote: julkaisuideat ja valmis julkaisu",
        "templates": "Viestipohjat",
        "chars": "merkkiä",
        # Applications
        "apps_header": "Hakemustaulukko",
        "apps_intro": "Lataa taulukko ja pidä siinä kirjaa kaikista hakemuksistasi: mihin ja milloin hait, missä vaiheessa haku on ja milloin kannattaa muistuttaa itsestäsi.",
        "apps_list": """
**Excel-tiedoston sisältö**
- **Hakemukset**-välilehti 200 riville: yritys, tehtävä, linkki, päivämäärä, vaihe, yhteyshenkilö, seuraava askel, palkka ja muistiinpanot
- vaihe valitaan pudotusvalikosta, ja haastattelut sekä työtarjoukset korostuvat väreillä
- ”Seuraava askel” -päivämäärä muuttuu oranssiksi, kun on aika muistuttaa itsestäsi
- **Edistyminen**-välilehti laskee kaiken itse: lähetetyt hakemukset, yhteydenotot ja haastattelut. Se myös jakaa leimoja ja onnitteluja, esimerkiksi ”Hienoa, 10 hakemusta lähetetty!”
- joka päivä näkyy uusi tsemppilause.
""",
        "apps_btn": "⬇️ Lataa hakemustaulukko (.xlsx)",
        "apps_info": "Toimii Excelissä, Google Sheetsissä (Tiedosto → Tuo) ja LibreOfficessa. Haluatko paperiversion? Tulostettava versio löytyy Edistyminen-välilehdeltä.",
        "xlsx": "hakemukset.xlsx",
        # Theory
        "th_header": "Työnhaun teoriaa",
        "th_intro": "Lyhyet muistilistat: miten kirjoitat ansioluettelon ja hakemuksen, läpäiset rekrytointijärjestelmät ja onnistut haastattelussa.",
        # Progress
        "pr_header": "Edistymisen seuranta",
        "for_you": "Sinulle tänään:",
        "pr_list": """
**Tulostettava seurantavihko – 4 A4-sivua**
1. **Leimat:** 12 tavoitetta päivitetystä ansioluettelosta työtarjoukseen, ja jokaiseen kannustava viesti.
2. **50 hakemusta:** väritä ruutu jokaisesta hakemuksesta. Kohdissa 10, 25 ja 50 odottavat tähti ja kehu. Mukana myös viikkosuunnitelma.
3. **Hakemukseni:** taulukko käsin täytettäväksi.
4. **Pienet voitot:** mitä tehdä, kun tuntuu raskaalta, ja tila omille vahvuuksillesi.

Voit tulostaa vihkon tai täyttää sitä tabletilla.
""",
        "pdf_btn": "⬇️ Lataa seurantavihko (PDF)",
        "pdf": "tyonhaun_seuranta.pdf",
        "where": "Missä mennään?",
        "applied_q": "Montako hakemusta olet jo lähettänyt?",
        "interviews_q": "Montako työhaastattelua sinulla on ollut?",
        "milestones": [(1, "Ensimmäinen hakemus", "Olet nyt virallisesti mukana!"),
                       (5, "Viisi hakemusta", "Rytmi on löytynyt. Jatka samaan malliin!"),
                       (10, "Kymmenen hakemusta", "Hienoa, 10 hakemusta lähetetty! Jokainen uusi hakemus parantaa mahdollisuuksiasi."),
                       (25, "25 hakemusta", "Tämä on vakavasti otettavaa työtä ja sinnikkyyttä."),
                       (50, "Puolisataa", "Tällainen sitkeys palkitaan vielä.")],
        "to_next": "Seuraavaan leimaan ”{name}”: jäljellä {n}",
        "all_done": "Kaikki hakemusleimat on kerätty. Olet uskomattoman sinnikäs!",
        "int_info": "🎤 Sinut on jo kutsuttu haastatteluun – ansioluettelosi siis toimii. Kertaa STAR-menetelmä Teoria-välilehdeltä.",
        "celebrate": "Juhlista edistymistä 🎉",
        "support_h": "Kaipaatko tukea?",
        "support_intro": "Kerro, miten voit. Sovellus kokoaa kehotteen, ja tekoäly vastaa edistymisesi huomioiden ja ehdottaa pari pientä askelta.",
        "feeling": "Miten voit? Mikä tuntuu nyt vaikeimmalta?",
        "support_prompt": "Kehote: tuki ja kannustus",
        "footer": "Tehty välittäen kaikille työnhakijoille. Sovellus ei tallenna eikä välitä tietojasi.",
    },
    "en": {
        "lang_label": "Kieli / Language",
        "title": "Next Step",
        "subtitle": "Ready-made AI prompts, an application tracker, LinkedIn tips, job search know-how and progress tracking – everything you need for a calm, organised job search.",
        "privacy": "This app doesn't save anything: whatever you type stays only in this browser tab.",
        "open": "Open",
        "copy_hint": "Copy the text with the icon in the top-right corner and paste it into an AI chat.",
        "copy_hint_msg": "Copy the message with the icon in the top-right corner and fill in the parts in [square brackets].",
        "tabs": ["📄 CV", "🔎 Job ad", "💼 LinkedIn & networking", "📊 Applications", "📚 Know-how", "⭐ Progress"],
        "cv_header": "Old CV → Harvard format",
        "cv_intro": "Paste your CV and the app will turn it into a prompt. Copy the prompt into any AI chat: the AI will assess your CV, ask questions based on the XYZ formula and, using your answers, write a new version in the Harvard format.",
        "cv_note": "You don't have to paste the text here – you can also attach your CV file directly in the AI chat. If you'd rather not share personal details, replace your phone number and address with \"[hidden]\".",
        "cv_text": "CV text (optional)",
        "cv_ph": "Paste your CV here",
        "cv_lang": "Language of the new CV",
        "step1": "Step 1",
        "step2": "Step 2 (optional)",
        "cv_prompt": "Prompt: assessment, XYZ questions and a new CV",
        "wish": "What else should change in the finished CV?",
        "wish_ph": "For example: condense to one page or emphasise project management",
        "refine_prompt": "Prompt: final polish",
        "vac_header": "Job ad → keywords and cover letter",
        "vac_intro": "Paste the job ad. You can also add your CV so the AI can compare it with the ad.",
        "vac_text": "Job ad text",
        "vac_ph": "Paste the full ad here",
        "vac_cv": "Your CV (optional)",
        "vac_tabs": ["1. Keywords", "2. Cover letter", "3. Interview practice"],
        "kw_intro": "The AI picks out the skills, tools and phrases from the ad that you should highlight in your CV.",
        "kw_prompt": "Prompt: job ad analysis",
        "letter_lang": "Language of the letter",
        "same_as_ad": "Same as the job ad",
        "letter_intro": "The AI first asks about your motivation, past experience, skills and what you can bring to the company. Then it writes a cover letter based on your answers.",
        "letter_prompt": "Prompt: cover letter",
        "int_intro": "The AI runs a practice interview: it asks one question at a time and gives you feedback.",
        "int_prompt": "Prompt: interview practice",
        "li_header": "LinkedIn & networking",
        "li_intro": "How to make your profile easy to find, write posts, send connection requests and ask for recommendations. Includes ready-made message templates and AI prompts.",
        "li_tabs": ["Profile", "Posts", "Connection requests", "Recommendations", "Referrals"],
        "li_cv": "Your CV or current profile texts (optional)",
        "li_target": "Target role",
        "li_target_ph": "For example: risk management specialist",
        "li_profile_prompt": "Prompt: improve your LinkedIn profile",
        "li_role": "Your profession or target role",
        "li_topic": "Post topic (optional)",
        "li_topic_ph": "For example: your latest project or a course you completed",
        "li_posts_prompt": "Prompt: post ideas and a ready-to-publish post",
        "templates": "Message templates",
        "chars": "characters",
        "apps_header": "Application tracker",
        "apps_intro": "Download the spreadsheet and keep track of all your applications: where and when you applied, what stage each one is at and when to follow up.",
        "apps_list": """
**What's in the Excel file**
- an **Applications** sheet with 200 rows: company, role, link, date, stage, contact, next step, salary and notes
- the stage is picked from a drop-down list, and interviews and offers are highlighted in colour
- the "Next step" date turns orange when it's time to follow up
- a **Progress** sheet does all the counting for you: applications sent, responses and interviews. It also awards stamps and congratulations, such as "Well done, 10 applications sent!"
- a new word of encouragement appears every day.
""",
        "apps_btn": "⬇️ Download the application tracker (.xlsx)",
        "apps_info": "Works in Excel, Google Sheets (File → Import) and LibreOffice. Prefer paper? You'll find a printable version on the Progress tab.",
        "xlsx": "job_applications.xlsx",
        "th_header": "Job search know-how",
        "th_intro": "Short cheat sheets: how to write a CV and cover letter, get through applicant tracking systems and succeed in interviews.",
        "pr_header": "Progress tracker",
        "for_you": "For you today:",
        "pr_list": """
**Printable progress journal – 4 A4 pages**
1. **Stamps:** 12 goals from an updated CV to a job offer, each with a word of encouragement.
2. **50 applications:** colour in a box for every application. Stars and praise await at 10, 25 and 50. Plus a weekly plan.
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
                       (5, "Five applications", "You've found your rhythm. Keep it up!"),
                       (10, "Ten applications", "Well done, 10 applications sent! Every new one improves your chances."),
                       (25, "25 applications", "That's serious work and real persistence."),
                       (50, "Fifty", "Persistence like this will pay off.")],
        "to_next": "To the next stamp, \"{name}\": {n} to go",
        "all_done": "You've collected every application stamp. Your persistence is incredible!",
        "int_info": "🎤 You've already been invited to interviews – so your CV works. Brush up on the STAR method on the Know-how tab.",
        "celebrate": "Celebrate your progress 🎉",
        "support_h": "Need some support?",
        "support_intro": "Tell us how you're doing. The app builds a prompt, and the AI replies with your progress in mind and suggests a couple of small steps.",
        "feeling": "How are you? What feels hardest right now?",
        "support_prompt": "Prompt: support and encouragement",
        "footer": "Made with care for everyone looking for work. This app doesn't store or share your data.",
    },
}
