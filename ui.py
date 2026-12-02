"""Käyttöliittymän tekstit / User interface texts."""

UI = {
    "fi": {
        "lang_label": "Kieli / Language",
        "site_name": "Seuraava askel",
        "title": "Työnhaun työkalupakki",
        "tagline": "Askel kerrallaan kohti uutta työtä",
        "subtitle": "Kaikki työnhaun tärkeimmät työkalut yhdessä paikassa: työnhakupalvelut, vinkit ansioluetteloon, työhakemukseen ja haastatteluun, apua LinkedIn-profiiliin, viestipohjat, hakemustaulukko, työnhaun teoriaa sekä edistymisen seuranta.",
        "privacy": "Sovellus ei kerää eikä tallenna tietojasi. Tekoälyä käytät omalla tililläsi.",
        "ai_caption": "Voit käyttää mitä tahansa tekoälyä omalla tililläsi. Ilmainen versio riittää hyvin. Esimerkiksi:",
        "open": "Avaa",
        "copy_hint": "Kopioi kehote oikean yläkulman kuvakkeesta.",
        "copy_hint_msg": "Kopioi viesti oikean yläkulman kuvakkeesta ja täydennä hakasulkeissa olevat kohdat.",
        "tabs": ["🔍 Avoimet työpaikat", "📄 Ansioluettelo", "✉️ Hakemus ja haastattelu", "💼 LinkedIn ja verkostot", "🗂️ Portfolio", "📊 Hakemusten seuranta", "📚 Teoria", "⭐ Edistyminen"],
        # Mistä töitä
        "jobs_header": "Mistä löydän avoimia työpaikkoja?",
        "jobs_intro": "Avoimia työpaikkoja on monessa paikassa, eikä mikään palvelu näytä niitä kaikkia. Tällä sivulla esittelemme tärkeimmät työnhakupalvelut, kerromme, miten saat sopivia työpaikkoja suoraan itsellesi, ja annamme vinkit piilotyöpaikkojen löytämiseen.",
        "jobs_platforms_h": "Työnhakupalvelut",
        "jobs_profiles_h": "Anna sopivien töiden löytää sinut",
        "jobs_hidden_h": "Piilotyöpaikat",
        "jobs_routine_h": "Vinkit tehokkaaseen hakuun",
        "jobs_ai_h": "Tekoäly avuksi",
        "jobs_ai_intro": "Kaksi kehotetta, joista on apua työpaikkojen etsimisessä.",
        # Ansioluettelo
        "cv_header": "Ansioluettelo kuntoon",
        "cv_lead": "Hyvä ansioluettelo on työnhaun tärkein työkalu. Tällä sivulla kerromme, miksi suosittelemme Harvard-mallia, ja autamme sinua kirjoittamaan ansioluettelosi uudelleen tekoälyn avulla.",
        "harvard_h": "Miksi Harvard-malli?",
        "ai_h": "Paranna ansioluetteloasi tekoälyn avulla",
        "cv_intro": "Kolme kehotetta, jotka liität samaan tekoälykeskusteluun yksi kerrallaan. Ensin tekoäly arvioi ansioluettelosi, sitten se kysyy saavutuksistasi ja lopuksi kirjoittaa uuden version Harvard-mallin mukaan.",
        "refine_header": "Viimeistely (vapaaehtoinen)",
        # Työpaikkailmoitus
        "vac_header": "Räätälöi hakemuksesi",
        "vac_intro": "Jokainen työpaikka etsii hieman erilaista osaajaa. Kun muokkaat ansioluettelon ja hakemuksen juuri tähän ilmoitukseen sopiviksi, rekrytoija näkee heti, miksi olet hyvä valinta, ja hakemuksesi pääsee helpommin läpi rekrytointijärjestelmistä. Tekoäly auttaa sinua kolmessa vaiheessa: se poimii ilmoituksesta tärkeimmät avainsanat, kirjoittaa kanssasi työhakemuksen ja valmentaa sinut haastatteluun.",
        "vac_tabs": ["1. Avainsanat", "2. Työhakemus", "3. Haastatteluharjoitus"],
        # LinkedIn
        "li_header": "LinkedIn ja verkostot",
        "li_intro": "Moni työpaikka löytyy LinkedInin ja tuttavien kautta. Tällä sivulla opit tekemään profiilistasi helposti löydettävän, kirjoittamaan julkaisuja ja ottamaan yhteyttä oikeisiin ihmisiin. Mukana on valmiita viestipohjia ja kehotteita.",
        "li_tabs": ["Profiili", "Julkaisut", "Yhteyspyynnöt", "Suositukset", "Referral"],
        "templates": "Viestipohjat",
        "chars": "merkkiä",
        # Portfolio
        "pf_header": "Näytä osaamisesi portfoliolla",
        "pf_intro": "Portfolio on kokoelma töitäsi, joka tekee osaamisestasi näkyvää. Tällä sivulla kerromme, millaisia portfolioita on, mitä niihin kannattaa laittaa ja miten teet oman portfoliosi askel kerrallaan tekoälyn avulla.",
        "pf_who_h": "Kuka tarvitsee portfolion?",
        "pf_types_h": "Portfolion muodot",
        "pf_field_h": "Mitä portfolioon kannattaa laittaa?",
        "pf_steps_h": "Näin teet portfolion",
        "pf_case_h": "Hyvän case-kuvauksen rakenne",
        "pf_mistakes_h": "Vältä näitä",
        "pf_ai_h": "Tee portfolio tekoälyn avulla",
        "pf_ai_intro": "Kolme kehotetta, jotka liität samaan tekoälykeskusteluun yksi kerrallaan.",
        "pf_field_col": ("Ala", "Esimerkkejä työnäytteistä"),
        # Hakemukset
        "apps_header": "Hakemustaulukko",
        "apps_intro": "Lataa taulukko ja pidä siinä kirjaa hakemuksistasi: mihin ja milloin hait, missä vaiheessa haku on ja milloin kannattaa muistuttaa itsestäsi.",
        "apps_list": """
**Excel-tiedoston sisältö**
- **Hakemukset**-välilehdellä on tilaa 200 hakemukselle: yritys, tehtävä, linkki, päivämäärä, vaihe, yhteyshenkilö, seuraava askel, palkka ja muistiinpanot.
- Vaihe valitaan pudotusvalikosta: klikkaa harmaata *Valitse vaihe* -kenttää ja valitse yksi 16 vaiheesta. Jokaisella vaiheella on oma värinsä.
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
        "pr_intro": "Työnhaku on usein pitkä matka. Kun seuraat edistymistäsi, näet, kuinka paljon olet jo tehnyt, ja jaksat paremmin. Täältä löydät tulostettavan seurantavihkon, leimalaskurin sekä tukea ja neuvoja hankaliin hetkiin.",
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
        "support_h": "Kaipaatko tukea tai neuvoja?",
        "footer": "Tehty välittäen kaikille työnhakijoille. Sovellus ei tallenna eikä välitä tietojasi eteenpäin.",
    },
    "en": {
        "lang_label": "Kieli / Language",
        "site_name": "Next Step",
        "title": "Job search toolkit",
        "tagline": "One step at a time towards a new job",
        "subtitle": "All the key job search tools in one place: tips for your CV, cover letter and interviews, help with your LinkedIn profile, message templates, an application tracker, job search know-how and progress tracking.",
        "privacy": "This app doesn't collect or store your data. You use AI with your own account.",
        "ai_caption": "You can use any AI tool with your own account. The free version works fine. For example:",
        "open": "Open",
        "copy_hint": "Copy the prompt with the icon in the top-right corner.",
        "copy_hint_msg": "Copy the message with the icon in the top-right corner and fill in the parts in square brackets.",
        "tabs": ["🔍 Open jobs", "📄 CV", "✉️ Application & interview", "💼 LinkedIn & networking", "🗂️ Portfolio", "📊 Application tracker", "📚 Know-how", "⭐ Progress"],
        "jobs_header": "Where can I find open jobs?",
        "jobs_intro": "Open positions are spread across many places, and no single service shows them all. On this page we introduce the main job search services, explain how to get matching jobs sent straight to you and share tips for finding hidden jobs.",
        "jobs_platforms_h": "Job search services",
        "jobs_profiles_h": "Let the right jobs find you",
        "jobs_hidden_h": "Hidden jobs",
        "jobs_routine_h": "Tips for an efficient search",
        "jobs_ai_h": "Let AI help",
        "jobs_ai_intro": "Two prompts that help you find jobs.",
        "cv_header": "Get your CV in shape",
        "cv_lead": "A good CV is your most important job search tool. On this page we explain why we recommend the Harvard format and help you rewrite your CV with AI.",
        "harvard_h": "Why the Harvard format?",
        "ai_h": "Improve your CV with AI",
        "cv_intro": "Three prompts to paste into the same AI chat, one at a time. First the AI assesses your CV, then it asks about your achievements, and finally it writes a new version in the Harvard format.",
        "refine_header": "Final polish (optional)",
        "vac_header": "Tailor your application",
        "vac_intro": "Every employer is looking for a slightly different person. When you tailor your CV and cover letter to a specific ad, the recruiter sees right away why you're a good fit, and your application gets through applicant tracking systems more easily. The AI helps you in three steps: it picks out the key words from the ad, writes a cover letter with you and coaches you for the interview.",
        "vac_tabs": ["1. Keywords", "2. Cover letter", "3. Interview practice"],
        "li_header": "LinkedIn & networking",
        "li_intro": "Many jobs are found through LinkedIn and personal contacts. On this page you'll learn how to make your profile easy to find, write posts and reach out to the right people. Includes ready-made message templates and prompts.",
        "li_tabs": ["Profile", "Posts", "Connection requests", "Recommendations", "Referrals"],
        "templates": "Message templates",
        "chars": "characters",
        "pf_header": "Show your skills with a portfolio",
        "pf_intro": "A portfolio is a collection of your work that makes your skills visible. On this page we explain the different kinds of portfolio, what to put in one and how to build your own step by step with AI.",
        "pf_who_h": "Who needs a portfolio?",
        "pf_types_h": "Portfolio formats",
        "pf_field_h": "What should you include?",
        "pf_steps_h": "How to build a portfolio",
        "pf_case_h": "How to structure a case description",
        "pf_mistakes_h": "Avoid",
        "pf_ai_h": "Build your portfolio with AI",
        "pf_ai_intro": "Three prompts to paste into the same AI chat, one at a time.",
        "pf_field_col": ("Field", "Examples of work samples"),
        "apps_header": "Application tracker",
        "apps_intro": "Download the spreadsheet and keep track of your applications: where and when you applied, what stage each one is at and when to follow up.",
        "apps_list": """
**What's in the Excel file**
- The **Applications** sheet has room for 200 applications: company, role, link, date, stage, contact, next step, salary and notes.
- You pick the stage from a drop-down list: click the grey *Choose stage* field and pick one of 16 stages. Each stage has its own colour.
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
        "pr_intro": "A job search is often a long journey. Tracking your progress shows you how much you've already done and helps you keep going. Here you'll find a printable progress journal, a stamp counter, and support and advice for the tough moments.",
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
        "support_h": "Need support or advice?",
        "footer": "Made with care for everyone looking for work. This app doesn't store or share your data.",
    },
}
