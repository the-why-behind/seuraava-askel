"""Sovelluksen suomenkieliset tekstit: kehotteet, teoria, tsemppilauseet sekä LinkedIn ja verkostot."""

LANGS = {
    "Suomi": "suomeksi",
    "Englanti": "englanniksi",
    "Ruotsi": "ruotsiksi",
    "Sama kuin alkuperäisessä": None,
}


def _lang(key: str, source: str) -> str:
    return LANGS[key] or f"samalla kielellä kuin {source}"


def _fill(text: str, placeholder: str) -> str:
    text = (text or "").strip()
    return text if text else placeholder


# ---------------------------------------------------------------- ANSIOLUETTELO

def prompt_resume(resume: str, lang_key: str) -> str:
    lang = _lang(lang_key, "alkuperäinen ansioluettelo")
    body = _fill(resume, "[LIITÄ TÄHÄN ANSIOLUETTELOSI TEKSTI TAI LIITÄ TIEDOSTO KESKUSTELUUN]")
    return f"""Olet kokenut urakonsultti. Auta minua parantamaan ansioluetteloani. Edetään kolmessa vaiheessa – älä hyppää edelle.

VAIHE 1. ARVIOINTI
Arvioi ansioluetteloni asteikolla 0–100. Kerro:
- yleisarvio yhdellä tai kahdella virkkeellä
- 3–5 vahvuutta
- 3–6 konkreettista kehityskohdetta (esimerkiksi tehtävien luettelointi tulosten sijaan, puuttuvat luvut, heikot verbit, turha tieto, ulkoasu).

VAIHE 2. TARKENTAVAT KYSYMYKSET XYZ-KAAVAN AVULLA
Esitä minulle 5–8 kysymystä, joiden avulla saavutukseni voidaan kirjoittaa uudelleen XYZ-kaavalla: ”Saavutin [X], mitattuna [Y], tekemällä [Z]”.
Kysy konkreettisista tuloksista, luvuista ja mittakaavasta (ihmiset, raha, aikataulut, prosentit) sekä käyttämistäni työkaluista ja menetelmistä. Liitä jokainen kysymys tiettyyn työpaikkaan tai ansioluettelon kohtaan. Anna jokaiseen kysymykseen lyhyt esimerkkivastaus.
Kun olet esittänyt kysymykset, PYSÄHDY ja odota vastauksiani.

VAIHE 3. UUSI ANSIOLUETTELO HARVARD-MALLIN MUKAAN
Kun olen vastannut, kirjoita ansioluetteloni uudelleen {lang} Harvard-mallin (Harvard resume template) mukaisesti:
- otsikko: nimi ja sen alla yhdellä rivillä yhteystiedot (paikkakunta · puhelin · sähköposti · LinkedIn)
- osiot: Koulutus → Työkokemus → Luottamustehtävät ja aktiviteetit (jos niitä on) → Taidot ja kiinnostuksen kohteet; jos minulla on yli kolmen vuoden työkokemus, Työkokemus tulee ensimmäiseksi
- jokaisesta tehtävästä: organisaatio ja paikkakunta, seuraavalla rivillä tehtävänimike ja ajankohta, niiden alla 2–5 kohtaa
- jokainen kohta alkaa vahvalla, toimintaa kuvaavalla verbillä ilman minä-pronominia; käytä XYZ-kaavaa aina, kun tiedot riittävät
- käänteinen aikajärjestys, kaikki yhdelle sivulle, ei kuvaa, ikää eikä siviilisäätyä
- ÄLÄ keksi faktoja tai lukuja. Käytä vain ansioluetteloani ja vastauksiani. Jos lukua ei ole, muotoile kohta ilman sitä.
Luettele lopuksi, mitä minun kannattaa vielä tarkistaa tai täydentää itse.

ANSIOLUETTELONI:
\"\"\"
{body}
\"\"\""""


def prompt_resume_refine(wish: str) -> str:
    w = _fill(wish, "[KIRJOITA, MITÄ HALUAT MUUTTAA – esimerkiksi tiivistä yhdelle sivulle tai korosta projektinhallintaa]")
    return f"""Muokkaa juuri kirjoittamaasi ansioluetteloa: {w}.
Säilytä Harvard-malli, ansioluettelon kieli ja samat periaatteet: kohdat alkavat toimintaa kuvaavalla verbillä, ei keksittyjä faktoja tai lukuja, pituus enintään yksi sivu."""


# ---------------------------------------------------------------- TYÖPAIKKAILMOITUS

def prompt_keywords(vacancy: str, resume: str) -> str:
    vac = _fill(vacancy, "[LIITÄ TÄHÄN KOKO TYÖPAIKKAILMOITUS]")
    cv = (resume or "").strip()
    cv_block = f"\n\nANSIOLUETTELONI:\n\"\"\"\n{cv}\n\"\"\"" if cv else ""
    items = [
        "Ketä tehtävään oikeasti haetaan: 1–2 virkettä.",
        "Ammatilliset taidot ja osaaminen – merkitse, onko kyse vaatimuksesta vai eduksi luettavasta.",
        "Työkalut, teknologiat ja sertifikaatit – samoin merkinnöin.",
        "Vuorovaikutus- ja muut yleiset taidot.",
        "Ilmoituksen täsmälliset ilmaukset, jotka kannattaa toistaa ansioluettelossa sellaisenaan, jotta hakemus läpäisee rekrytointijärjestelmän (ATS) suodatuksen.",
    ]
    if cv:
        items.append("Vertaa ilmoitusta ansioluetteloni kanssa: mitkä avainsanat siinä jo ovat, mitkä puuttuvat "
                     "ja mihin ne voi totuudenmukaisesti lisätä.")
    items.append("3–4 vinkkiä, miten muokkaan ansioluetteloni juuri tähän tehtävään.")
    task = "\n".join(f"{i}. {t}" for i, t in enumerate(items, 1))
    return f"""Olet rekrytoija ja urakonsultti. Analysoi alla oleva työpaikkailmoitus ja auta minua muokkaamaan ansioluetteloni sen mukaiseksi.

{task}

Kirjoita termit samassa muodossa kuin ilmoituksessa. Kirjoita selitykset suomeksi.

TYÖPAIKKAILMOITUS:
\"\"\"
{vac}
\"\"\"{cv_block}"""


def prompt_letter(vacancy: str, resume: str, lang_key: str) -> str:
    vac = _fill(vacancy, "[LIITÄ TÄHÄN KOKO TYÖPAIKKAILMOITUS]")
    cv = (resume or "").strip()
    cv_block = f"\n\nANSIOLUETTELONI:\n\"\"\"\n{cv}\n\"\"\"" if cv else ""
    lang = _lang(lang_key, "työpaikkailmoitus")
    skip = "\nÄlä kysy asioita, jotka käyvät jo ilmi ansioluettelostani – tarkenna niitä." if cv else ""
    return f"""Olet urakonsultti. Auta minua kirjoittamaan työhakemus alla olevaan työpaikkailmoitukseen. Edetään kahdessa vaiheessa.

VAIHE 1. KYSYMYKSET
Esitä minulle ensin 5–7 kysymystä. Kysy ainakin:
- miksi juuri tämä yritys ja tehtävä kiinnostavat minua (motivaatio)
- missä olen työskennellyt aiemmin ja mitä tein siellä
- mitä ilmoituksessa mainituista taidoista minulla on, konkreettisten esimerkkien kera
- millaisia tuloksia tai mitä hyötyä voin tuoda yritykselle
- 1–2 kysymystä juuri tämän tehtävän erityispiirteistä.{skip}
Kun olet esittänyt kysymykset, PYSÄHDY ja odota vastauksiani.

VAIHE 2. HAKEMUS
Kirjoita vastausteni pohjalta työhakemus {lang}, pituudeltaan 220–350 sanaa:
- tervehdys (jos rekrytoijan nimeä ei tiedetä, käytä neutraalia tervehdystä)
- koukku: mitä tehtävää haen ja mikä juuri tässä yrityksessä vetoaa minuun
- 2–3 näyttöä sopivasta kokemuksesta tuloksineen, mieluiten lukuina, ja kytke ne ilmoituksen vaatimuksiin
- mitä hyötyä tuon yritykselle
- lopetus, jossa ehdotan keskustelua, ja allekirjoitus.
Sävy on elävä ja itsevarma, ei kankea eikä mielistelevä. Käytä ilmoituksen avainsanoja luontevasti.
ÄLÄ keksi faktoja. Jos jotain puuttuu, jätä paikkamerkki [hakasulkeisiin].

TYÖPAIKKAILMOITUS:
\"\"\"
{vac}
\"\"\"{cv_block}"""


def prompt_interview(vacancy: str) -> str:
    vac = _fill(vacancy, "[LIITÄ TÄHÄN KOKO TYÖPAIKKAILMOITUS]")
    return f"""Auta minua valmistautumaan työhaastatteluun alla olevaan tehtävään.
1. Laadi 8–10 todennäköistä haastattelukysymystä: motivaatiosta, kokemuksesta, ammattitaidosta sekä käyttäytymiseen liittyviä kysymyksiä (”Kerro tilanteesta, jossa…”).
2. Harjoitellaan yhdessä: esitä yksi kysymys kerrallaan, odota vastaustani ja anna sitten lyhyt palaute (mikä oli hyvää, mitä voisi parantaa ja miten vastata STAR-menetelmällä). Siirry sen jälkeen seuraavaan kysymykseen.
3. Ehdota lopuksi viisi hyvää kysymystä, jotka voin itse esittää työnantajalle.

TYÖPAIKKAILMOITUS:
\"\"\"
{vac}
\"\"\""""


def prompt_support(feeling: str, applied: int, interviews: int) -> str:
    f = _fill(feeling, "[KERRO, MITEN VOIT JA MIKÄ TUNTUU NYT VAIKEIMMALTA]")
    return f"""Olet lämmin, rauhallinen ja rehellinen urakoutsi. Etsin töitä.
Tähänastinen edistymiseni: lähetettyjä hakemuksia {applied}, työhaastatteluja {interviews}.
Vastaa minulle suomeksi ja sinutellen, 100–170 sanaa. Tunnista tunteeni dramatisoimatta ja ilman kliseitä, nosta esiin todellinen edistymiseni ja ehdota 1–3 pientä, helposti toteutettavaa askelta tälle päivälle.

Näin voin nyt: {f}"""


# ---------------------------------------------------------------- TEORIA

THEORY = [
    ("XYZ-kaava: näin kirjoitat saavutuksistasi", """
Kaavaa on tehnyt tunnetuksi Googlen entinen henkilöstöjohtaja Laszlo Bock: **”Saavutin [X], mitattuna [Y], tekemällä [Z]”**. X on tulos, Y mitattava osoitin ja Z se, mitä teit.

> ❌ Vastasin yrityksen sosiaalisesta mediasta.
> ✅ Kasvatin Instagram-tilin tavoittavuutta 40 % puolessa vuodessa lanseeraamalla viikoittaiset sisältösarjat ja yhteistyöt mikrovaikuttajien kanssa.

> ❌ Työskentelin asiakkaiden kanssa.
> ✅ Lyhensin asiakkaiden vasteaikaa 24 tunnista 4 tuntiin ottamalla käyttöön vastauspohjat ja tikettijonon Zendeskissä.

**Mistä luvut löytyvät:** raha (säästit, toit tuloja), aika (nopeammin, etuajassa), määrä (asiakkaat, tilaukset, tiimin koko), laatu (vähemmän virheitä, parempi arvosana), sijoitus (paras N:stä).

Arvioitu luku on parempi kuin ei lukua lainkaan, mutta sen täytyy olla rehellinen – haastattelussa sitä voidaan pyytää perustelemaan.
"""),
    ("Harvard-mallin ansioluettelo", """
Selkeä, yhden sivun ansioluettelomalli, jota Harvardin yliopiston urapalvelut suosittelevat opiskelijoille ja vastavalmistuneille. Sitä arvostetaan luettavuuden vuoksi: rekrytoija löytää olennaisen muutamassa sekunnissa.

- **Otsikko:** nimi keskitettynä ja sen alla yhdellä rivillä yhteystiedot: paikkakunta, puhelin, sähköposti, LinkedIn.
- **Osiot:** Koulutus → Työkokemus → Luottamustehtävät ja aktiviteetit → Taidot ja kiinnostuksen kohteet. Jos työkokemusta on paljon, se tulee ensimmäiseksi.
- **Jokainen tehtävä:** organisaatio ja paikkakunta samalla rivillä, tehtävänimike ja ajankohta seuraavalla, niiden alla 2–5 kohtaa.
- **Kohdat** alkavat toimintaa kuvaavalla verbillä ilman minä-pronominia. Aiemmista työpaikoista kirjoitetaan menneessä aikamuodossa.
- **Ulkoasu:** yksi fontti, koko 10–12 pt, ei taulukoita, kuvakkeita tai palstoja, käänteinen aikajärjestys.
- **Jätetään pois:** kuva, ikä ja siviilisääty. Tämä on yhdysvaltalainen käytäntö. Suomessa kuva on ansioluettelossa melko yleinen, mutta se ei ole pakollinen.
"""),
    ("Vahvat toimintaverbit", """
Kohdan alussa oleva verbi kertoo roolistasi. Heikot ilmaukset, kuten ”osallistuin”, ”vastasin” tai ”avustin”, piilottavat tuloksen.

- **Johtaminen:** johdin, käynnistin, organisoin, koordinoin, mentoroin / *led, launched, directed, mentored*
- **Tulokset:** kasvatin, vähensin, nopeutin, säästin, ylitin / *increased, reduced, accelerated, saved, exceeded*
- **Kehittäminen:** kehitin, suunnittelin, otin käyttöön, automatisoin / *built, designed, implemented, automated*
- **Analyysi:** tutkin, arvioin, tunnistin, ennustin / *analyzed, assessed, identified, forecasted*
- **Viestintä:** neuvottelin, esittelin, koulutin, vakuutin / *negotiated, presented, trained, persuaded*
"""),
    ("Avainsanat ja rekrytointijärjestelmät (ATS)", """
Monet yritykset käsittelevät hakemukset rekrytointijärjestelmässä (ATS, Applicant Tracking System). Järjestelmä etsii vastaavuuksia ilmoituksen vaatimuksiin, ja rekrytoija hakee usein ehdokkaita itsekin avainsanoilla.

- Toista ilmoituksen sanamuodot sellaisinaan, jos ne pitävät paikkansa: ”projektinhallinta” eikä ”vedin projekteja”, ”Excel” eikä ”taulukot”.
- Avaa lyhenteet ainakin kerran: ”hakukoneoptimointi (SEO)”.
- Pidä ulkoasu yksinkertaisena: ei taulukoita, palstoja, tekstiä kuvissa tai ylä- ja alatunnisteissa. Sopivia muotoja ovat .docx tai tekstipohjainen PDF.
- Käytä vakiintuneita osioiden nimiä: ”Työkokemus”, ”Koulutus”, ”Taidot”.
- Älä listaa avainsanoja pelkän suodattimen takia – lopulta ansioluettelosi lukee ihminen.
"""),
    ("Työhakemus", """
Hakemus vastaa kysymykseen ”miksi juuri sinä ja miksi juuri tänne” – se ei toista ansioluetteloa.

1. **Koukku:** mitä tehtävää haet ja mikä yrityksessä konkreettisesti kiinnostaa (tuote, missio, tuore uutinen).
2. **Näytöt:** 2–3 saavutusta, jotka liittyvät suoraan vaatimuksiin, mieluiten lukuina.
3. **Hyöty:** mitä teet heidän hyväkseen ensimmäisten kuukausien aikana.
4. **Lopetus:** valmius keskusteluun, kiitos ja yhteystiedot.

Sopiva pituus on 250–400 sanaa, enintään yksi sivu. Puhuttele vastaanottajaa nimeltä, jos nimi löytyy. Kirjoita jokaiseen paikkaan oma versio – yleispätevän hakemuksen tunnistaa heti.
"""),
    ("Yleisimmät virheet ansioluettelossa", """
- Tehtävien luettelointi tulosten sijaan (”vastasin…”).
- Yli kaksi sivua tai vanhaa, epäolennaista kokemusta liian yksityiskohtaisesti.
- Kirjoitusvirheet ja vaihtelevat päivämäärämuodot. Lue teksti ääneen tai pyydä ystävää tarkistamaan se.
- Epäasiallinen sähköpostiosoite tai toimimattomat linkit.
- Sama ansioluettelo kaikkiin hakuihin. Muokkaa ainakin profiilitekstiä ja kohtien järjestystä.
- Yleiset adjektiivit ilman näyttöä: ”paineensietokykyinen, sosiaalinen”.
- Valheet: ne paljastuvat nopeammin kuin luulisi.
"""),
    ("Työhaastattelu: STAR-menetelmä", """
Vastaa käyttäytymiseen liittyviin kysymyksiin (”Kerro tilanteesta, jossa…”) STAR-rakenteella:

- **S – Situation (tilanne):** taustan lyhyt kuvaus.
- **T – Task (tehtävä):** mikä oli sinun tehtäväsi.
- **A – Action (toiminta):** mitä sinä itse teit. Tämä on vastauksen tärkein osa.
- **R – Result (tulos):** miten asia päättyi, mieluiten lukuina, ja mitä opit.

Valmistele etukäteen 5–6 tarinaa: onnistuminen, epäonnistuminen, ristiriitatilanne, johtaminen, vaikea tehtävä ja nopea oppiminen. Sama tarina sopii usein useampaan kysymykseen.

Valmistele myös omat kysymyksesi: ”Miltä onnistuminen tässä tehtävässä näyttää puolen vuoden päästä?”, ”Millaisia haasteita tiimillä on juuri nyt?”, ”Mitkä ovat rekrytoinnin seuraavat vaiheet?”.
"""),
    ("Hakusuppilo ja muistutukset", """
- Työnhaku on suppilo: monista hakemuksista vain osa johtaa haastatteluun. Säännöllisyys on tärkeämpää kuin täydellisyys.
- Aseta viikkotavoitteet asioille, joihin voit itse vaikuttaa (”8 hakemusta, 2 viestiä tutuille”), ei lopputuloksille (”saan työtarjouksen”).
- Jos vastausta ei ole kuulunut 7–10 päivään, voit muistuttaa itsestäsi lyhyesti rekrytoijalle. Merkitse päivämäärä hakemustaulukon sarakkeeseen ”Seuraava askel”.
- Verkostoidu: merkittävä osa paikoista täytetään suositusten kautta. Ota yhteyttä entisiin kollegoihin ja oman oppilaitoksesi alumneihin LinkedInissä.
- Lähetä haastattelun jälkeen kiitosviesti vuorokauden kuluessa.
"""),
    ("Kun kielteisiä vastauksia tulee", """
Kielteiset vastaukset kuuluvat työnhakuun, myös erittäin vahvoilla hakijoilla. Usein syy ei ole sinussa lainkaan: paikka täytettiin sisäisesti, budjetti muuttui tai valituksi tuli henkilö, jolla oli harvinaista kokemusta.

- Erota itsesi ja lopputulos: kielteinen vastaus koskee yhteensopivuutta juuri tähän tehtävään, ei arvoasi.
- Jos pääsit haastatteluun, pyydä kohteliaasti palautetta.
- Seuraa asioita, joihin voit vaikuttaa: lähetetyt hakemukset, valmistautuminen, uudet kontaktit.
- Pidä taukoja. Työnhaussa voi uupua, ja lepo on osa strategiaa.
- Puhu jonkun kanssa: ystävän, mentorin tai tekoälyn (tukikehote löytyy Edistyminen-välilehdeltä).
"""),
]

# ---------------------------------------------------------------- TSEMPPI

SUPPORT = [
    "Jokainen hakemus on askel eteenpäin, vaikka vastausta ei olisi vielä tullut.",
    "Kielteinen vastaus kertoo yhteensopivuudesta, ei sinun arvostasi.",
    "Teet enemmän kuin huomaatkaan. Katso, kuinka monta ruutua on jo väritetty.",
    "Pieni askel tänään on parempi kuin täydellinen suunnitelma huomenna.",
    "Lepo on osa strategiaa. Saat pitää tauon ja jatkaa myöhemmin.",
    "Vahvatkin hakijat saavat kielteisiä vastauksia. Olet mukana, ja se on tärkeintä.",
    "Vertaa itseäsi vain eiliseen itseesi.",
    "Sinnikkyytesi on jo itsessään saavutus.",
]


# ================================================================ LINKEDIN JA VERKOSTOT

# ---------------------------------------------------------------- PROFIILI

PROFILE_GUIDE = """
Rekrytoijat etsivät ehdokkaita LinkedInistä hakusanoilla, joten profiili toimii kuin aina auki oleva ansioluettelo. Käy nämä kohdat läpi järjestyksessä.

**1. Profiilikuva ja taustakuva**
- Selkeä, valoisa kuva kasvoista, ystävällinen ilme ja rauhallinen tausta. Kuva saa olla arkinen, kunhan se on tarkka.
- Taustakuvaksi sopii alaasi liittyvä kuva tai yksinkertainen grafiikka, jossa on ammattinimikkeesi ja erikoisosaamisesi.

**2. Otsikko (Headline)**
Otsikko näkyy hakutuloksissa nimesi alla, joten se on profiilin tärkein rivi. Pelkkä ”Työnhakija” tai ”Open to work” ei kerro, mitä osaat.
- Kaava: **rooli | erikoisosaaminen | hyöty, jonka tuot**
- Esimerkki: *Riskienhallinnan asiantuntija | Luottoriskit ja sääntelyraportointi | Teen riskeistä ymmärrettäviä päätöksenteon tueksi*
- Käytä sanoja, joilla rekrytoija hakisi kaltaistasi ihmistä.

**3. Tietoja (About)**
3–5 lyhyttä kappaletta. Toisin kuin ansioluettelossa, täällä kirjoitetaan minä-muodossa.
1. Kuka olet ja millä alalla toimit.
2. Mitä osaat. Sisällytä tärkeimmät avainsanat luontevasti.
3. 2–3 saavutusta lukuina (XYZ-kaava toimii tässäkin).
4. Mitä etsit seuraavaksi.
5. Kutsu ottaa yhteyttä ja sähköpostiosoite.

**4. Työkokemus**
- Käytä samoja tuloksellisia kohtia kuin ansioluettelossa.
- Kirjoita tehtävänimike siinä muodossa, jolla sitä haetaan (esimerkiksi *Data Analyst* eikä yrityksen sisäinen titteli).
- Liitä työpaikka yrityksen LinkedIn-sivuun, jolloin logo näkyy profiilissa.

**5. Taidot (Skills)**
- Lisää taidot, jotka toistuvat tavoittelemiesi tehtävien ilmoituksissa, ja nosta tärkeimmät kärkeen.
- Pyydä kollegoita vahvistamaan (endorse) keskeisimmät taitosi.

**6. Open to Work**
Asetuksessa on kaksi näkyvyysvaihtoehtoa:
- **Vain rekrytoijat:** huomaamaton vaihtoehto. Muut jäsenet eivät näe kehystä, ja LinkedIn pyrkii piilottamaan tiedon nykyisen työnantajasi rekrytoijilta.
- **Kaikki LinkedIn-jäsenet:** profiilikuvaan tulee vihreä #OpenToWork-kehys. LinkedInin oman, vuonna 2020 julkaistun datan mukaan kehystä käyttävät saivat keskimäärin 40 % enemmän InMail-viestejä rekrytoijilta.

Täytä myös tavoitetehtävät, sijainti, työn muoto (paikan päällä, hybridi, etä) ja aloitusaika.

**7. Muut yksityiskohdat**
- Muokkaa profiilin osoite muotoon *linkedin.com/in/etunimi-sukunimi* ja lisää se ansioluetteloon.
- Sijainti: kaupunki tai alue, koska rekrytoijat suodattavat hakuja sijainnin mukaan.
- Kielitaito, sertifikaatit ja koulutukset.
- **Esittely (Featured):** portfolio, artikkeli, esitys tai projektisi tulos.
- **Toinen kieli:** voit luoda profiilistasi version toisella kielellä. Suomessa moni rekrytoija toimii englanniksi, joten englanninkielinen versio on usein hyödyllinen. Suositukset näkyvät kuitenkin vain profiilin ensisijaisella kielellä.
- **Suositukset:** 2–3 suositusta esihenkilöiltä tai kollegoilta lisäävät profiilin uskottavuutta (katso Suositukset-välilehti).
"""


def prompt_profile(cv: str, target: str) -> str:
    c = _fill(cv, "[LIITÄ TÄHÄN ANSIOLUETTELOSI TAI NYKYISEN LINKEDIN-PROFIILISI TEKSTIT]")
    t = _fill(target, "[KIRJOITA TAVOITETEHTÄVÄ, esimerkiksi riskienhallinnan asiantuntija]")
    return f"""Olet LinkedIn-asiantuntija ja urakonsultti. Auta minua parantamaan LinkedIn-profiiliani niin, että rekrytoijat löytävät minut. Tavoitetehtäväni: {t}.

Tee seuraavat:
1. Kolme vaihtoehtoa profiilin otsikoksi (Headline) kaavalla ”rooli | erikoisosaaminen | hyöty”. Käytä hakusanoja, joilla rekrytoija etsisi kaltaistani ihmistä.
2. Tietoja-osio (About) minä-muodossa, 3–5 lyhyttä kappaletta: kuka olen, mitä osaan, 2–3 saavutusta lukuina, mitä etsin ja kutsu ottaa yhteyttä.
3. Jokaisesta työpaikasta 3–4 tuloksellista kohtaa (XYZ-kaava: ”Saavutin [X], mitattuna [Y], tekemällä [Z]”).
4. Lista 15 taidosta (Skills), jotka minun kannattaa lisätä. Merkitse viisi tärkeintä.
5. Kolme ideaa Esittely-osioon (Featured).
ÄLÄ keksi faktoja tai lukuja. Jos tietoa puuttuu, kysy minulta tai jätä paikkamerkki [hakasulkeisiin].
Kirjoita profiilitekstit samalla kielellä kuin alla oleva aineisto, ellen pyydä muuta.

AINEISTO:
\"\"\"
{c}
\"\"\""""


# ---------------------------------------------------------------- JULKAISUT

POSTS_GUIDE = """
Säännöllinen julkaiseminen ja kommentointi pitävät sinut verkostosi näkyvillä ja näyttävät osaamisesi käytännössä. Yksi julkaisu viikossa riittää hyvin.

**Seitsemän julkaisuideaa**
1. **Kerro, että etsit työtä:** mitä osaat, millaista roolia etsit, millä alueella ja miten muut voivat auttaa. Pyydä jakamaan julkaisua.
2. **Projektitarina:** ongelma → mitä teit → tulos lukuina → mitä opit.
3. **Mitä opin:** kurssi, sertifikaatti tai kirja ja siitä kolme konkreettista oppia.
4. **Näkemys alan uutiseen:** lyhyt tiivistelmä ja oma, perusteltu mielipiteesi.
5. **Kiitos:** nosta esiin kollega, mentori tai tiimi ja kerro, mitä opit heiltä.
6. **Työnhaun matka:** rehellinen ja rakentava havainto, esimerkiksi mitä haastattelut ovat opettaneet.
7. **Vinkkilista omalta alaltasi:** ”5 asiaa, jotka toivoisin tienneeni aloittaessani”.

**Näin julkaisu toimii**
- Kaksi ensimmäistä riviä ratkaisevat, koska ne näkyvät ennen ”…lisää”-linkkiä. Aloita kiinnostavalla väitteellä, luvulla tai kysymyksellä.
- Kirjoita lyhyitä kappaleita ja jätä niiden väliin tyhjä rivi.
- Lopeta kysymykseen, joka kutsuu kommentoimaan.
- 3–5 osuvaa aihetunnistetta (#riskienhallinta, #data, #työnhaku).
- Kuva, kaavio tai PDF-diaesitys lisää huomiota.
- Kommentoi muiden julkaisuja asiantuntevasti. Se on helpoin tapa tulla huomatuksi myös silloin, kun et itse julkaise.

**Vältä**
- entisten työnantajien tai rekrytointiprosessien arvostelua
- pitkiä tekstejä ilman rakennetta
- luottamuksellisia tietoja työpaikoistasi.
"""


def prompt_posts(role: str, topic: str) -> str:
    r = _fill(role, "[AMMATTISI TAI TAVOITETEHTÄVÄSI]")
    t = _fill(topic, "[AIHE TAI KOKEMUS, JOSTA HALUAT KIRJOITTAA – tai jätä tyhjäksi]")
    return f"""Olet LinkedIn-sisällön asiantuntija. Olen {r} ja etsin uutta työtä.
1. Ehdota minulle seitsemän julkaisuideaa, jotka näyttävät osaamiseni ja auttavat rekrytoijia löytämään minut. Merkitse jokaiseen idean tavoite.
2. Kirjoita sen jälkeen valmis julkaisu aiheesta: {t}.
Julkaisun vaatimukset: 120–200 sanaa, kaksi ensimmäistä riviä herättävät kiinnostuksen, lyhyet kappaleet, loppuun kysymys lukijoille ja 3–5 aihetunnistetta.
Sävy on asiantunteva ja aito, ei mainosmainen. Älä keksi faktoja: jos tarvitset yksityiskohtia, kysy minulta ensin."""


# ---------------------------------------------------------------- YHTEYSPYYNNÖT

CONNECT_GUIDE = """
**Tärkeimmät rajoitukset:** yhteyspyynnön saateviestin enimmäispituus on 200 merkkiä. Ilmaisella tilillä voi lisäksi lähettää henkilökohtaisen viestin vain muutamaan yhteyspyyntöön kuukaudessa (LinkedInin ohjeissa mainitaan 3–5). Käytä ne siis tärkeimpiin ihmisiin.

**Muille toimii kaksivaiheinen tapa:** lähetä yhteyspyyntö ilman viestiä ja kirjoita varsinainen viesti vasta, kun pyyntö on hyväksytty. Silloin pituusrajaa ei ole.

**Hyvä saateviesti**
- kertoo, miksi otat yhteyttä juuri tähän ihmiseen (yhteinen ala, julkaisu, tapahtuma, yritys)
- on lyhyt ja henkilökohtainen
- ei pyydä heti työtä tai suositusta.

Kaikki alla olevat pohjat mahtuvat 200 merkkiin, kun hakasulkeissa olevat kohdat on täytetty lyhyesti.
"""

CONNECT_TEMPLATES = [
    ("Saman alan ammattilaiselle",
     "Hei [Etunimi]! Työskentelen [ala]-alalla ja olen seurannut julkaisujasi aiheesta [aihe]. Olisi hienoa verkostoitua kanssasi."),
    ("Rekrytoijalle",
     "Hei [Etunimi]! Huomasin, että rekrytoit [Yritys]-yritykseen. Olen [rooli] ja avoin uusille mahdollisuuksille. Verkostoidutaanko?"),
    ("Kohdeyrityksen työntekijälle",
     "Hei [Etunimi]! [Yritys] kiinnostaa minua kovasti. Voisinko kysyä sinulta lyhyesti, millaista siellä on työskennellä?"),
    ("Tapahtuman jälkeen",
     "Hei [Etunimi]! Mukava tavata [tapahtuma]-tapahtumassa, ja kiitos keskustelusta aiheesta [aihe]. Pidetään yhteyttä!"),
    ("Saman oppilaitoksen alumnille",
     "Hei [Etunimi]! Huomasin, että olemme molemmat opiskelleet [oppilaitos]-oppilaitoksessa. Kiinnostaisi kuulla urapolustasi [ala]-alalla."),
]

FOLLOWUP_TEMPLATE = (
    "Viesti hyväksytyn yhteyspyynnön jälkeen",
    """Hei [Etunimi],

kiitos, että hyväksyit yhteyspyyntöni! Olen [rooli] ja kokemusta minulla on erityisesti [osaamisalue]. Etsin parhaillaan uutta tehtävää [ala/tehtävätyyppi]-puolelta.

Jos [Yritys]-yrityksessä on nyt tai tulevaisuudessa avoimia paikkoja, joihin osaamiseni voisi sopia, keskustelisin mielelläni lisää. Liitän ansioluetteloni tähän viestiin.

Ystävällisin terveisin
[Nimi]""",
)


# ---------------------------------------------------------------- SUOSITUKSET

RECO_GUIDE = """
LinkedIn-suositus on julkinen lausunto osaamisestasi, ja rekrytoija lukee sitä kuin ennakkoon annettua työtodistusta.

**Keneltä pyytää**
- ihmisiltä, jotka ovat nähneet työsi läheltä: esihenkilö, kollega, asiakas, yhteistyökumppani tai alaisesi
- mieluiten pian yhteisen projektin jälkeen, kun muistikuvat ovat tuoreita.

**Miten pyytää**
1. **Kysy ensin henkilökohtaisesti** viestillä tai kasvokkain, ja lähetä virallinen pyyntö LinkedInissä vasta myönteisen vastauksen jälkeen.
2. **Kerro, mitä toivot korostettavan:** 2–3 taitoa tai yksi konkreettinen projekti. Silloin suosituksen kirjoittaminen on helppoa ja tulos osuva.
3. **Tarjoa apua:** voit lähettää muutaman muistiinpanon yhteisistä projekteista.
4. **Tarjoudu kirjoittamaan suositus vastavuoroisesti.**
5. **Kiitä**, kun suositus on julkaistu.

**Näin se tehdään LinkedInissä:** avaa henkilön profiili → *Lisää* (More) → *Pyydä suositusta*. Valitse, miten tunnette toisenne ja mikä oli tehtäväsi tuolloin, ja lisää henkilökohtainen viesti. Samalta henkilöltä voi pyytää yhden suosituksen kutakin tehtävää kohden.

**Vinkki:** kirjoita ensin itse suositus jollekulle, jonka kanssa olet tehnyt hyvää yhteistyötä. Moni vastaa samalla mitalla.
"""

RECO_TEMPLATE = (
    "Suosituspyyntö",
    """Hei [Nimi]!

Toivottavasti sinulla on mennyt hyvin. Yhteistyömme [projekti]-projektissa on jäänyt minulle mieleen erityisen hyvänä kokemuksena – arvostin etenkin [mitä arvostit, esim. tapaasi ratkaista ongelmia].

Päivitän parhaillaan LinkedIn-profiiliani, ja suositus sinulta olisi minulle todella arvokas. Olisitko valmis kirjoittamaan lyhyen suosituksen? Siinä voisi nousta esiin esimerkiksi [taito 1] ja [taito 2] tai se, miten [konkreettinen tulos].

Kirjoitan mielelläni sinulle suosituksen vastavuoroisesti – kerro vain, mitä haluaisit siinä korostaa. Jos siitä on apua, voin myös lähettää muutaman muistiinpanon yhteisistä projekteistamme.

Kiitos jo etukäteen!
[Oma nimi]""",
)


# ---------------------------------------------------------------- REFERRAL

REFERRAL_GUIDE = """
Referral eli työntekijäsuositus tarkoittaa, että yrityksen työntekijä suosittelee sinua avoimeen tehtävään, yleensä yrityksen sisäisen järjestelmän tai suoraan rekrytoijalle lähetetyn viestin kautta.

**Miksi se kannattaa**
- Suositeltu hakemus erottuu joukosta: rekrytoija saa luotettavan lähteen vahvistuksen ja käy hakemuksen usein läpi tavallista aiemmin.
- Suomessa puhutaan **piilotyöpaikoista**: monia paikkoja täytetään verkostojen kautta ennen julkista ilmoitusta tai kokonaan ilman sitä.
- Monet yritykset maksavat työntekijöilleen suosittelupalkkion, joten pyyntösi voi hyödyttää myös suosittelijaa.

**Keneltä pyytää**
1. entisiltä kollegoilta ja esihenkilöiltä, jotka työskentelevät nyt kohdeyrityksessä
2. ystäviltä ja tutuilta, jotka ovat yrityksessä töissä
3. saman oppilaitoksen alumneilta
4. ihmisiltä, jotka työskentelevät samassa tiimissä tai roolissa kuin hakemasi paikka
5. toisen asteen kontakteilta: pyydä yhteistä tuttua esittelemään teidät.

**Mistä heidät löytää**
- LinkedIn: yrityksen sivu → *Ihmiset* (People). Suodata koulun, sijainnin tai tehtävän mukaan, ja katso ensin omat 1. ja 2. asteen kontaktisi.
- alumniverkostot, ammattiliitot ja alan yhdistykset
- alan tapahtumat, meetupit ja rekrytointimessut
- alan Slack-, Discord- ja muut verkkoyhteisöt.

**Näin pyydät**
1. **Valitse tietty avoin paikka** ja ota sen linkki valmiiksi. Yleinen ”suosittelisitko minua johonkin” on vaikea toteuttaa.
2. **Luo yhteys ennen pyyntöä,** jos ette tunne toisianne hyvin: kysy ensin lyhyttä, 15 minuutin keskustelua yrityksestä ja tiimistä.
3. **Tee pyynnöstä helppo:** lähetä linkki ilmoitukseen, ansioluettelosi ja 2–3 lauseen tiivistelmä siitä, miksi sovit tehtävään.
4. **Anna lupa kieltäytyä:** ”Ymmärrän täysin, jos tämä ei sovi sinulle.”
5. **Kiitä ja kerro lopputuloksesta,** vaikka et saisi paikkaa.

**Milloin**
Pyydä suositusta mieluiten ennen kuin haet itse. Monissa yrityksissä suosittelu kirjataan järjestelmään vain silloin, kun se tulee työntekijän kautta ennen hakijan omaa hakemusta.

**Vältä**
- pyytämästä suositusta täysin tuntemattomalta heti ensimmäisessä viestissä
- lähettämästä samaa viestiä kymmenille ihmisille
- painostamasta, jos vastausta ei kuulu. Yksi kohtelias muistutus viikon päästä riittää.
"""

REFERRAL_TEMPLATES = [
    ("Tutulle tai entiselle kollegalle",
     """Hei [Nimi]!

Huomasin, että [Yritys] hakee [tehtävä]-tehtävään: [linkki ilmoitukseen]. Tehtävä vaikuttaa sopivan minulle erinomaisesti, koska [1–2 lausetta: kokemuksesi ja osaamisesi, joka vastaa ilmoitusta].

Olisitko valmis suosittelemaan minua tehtävään? Liitän mukaan ansioluetteloni ja lyhyen tiivistelmän, jotta suosittelu olisi sinulle mahdollisimman helppoa.

Ymmärrän täysin, jos tämä ei sovi sinulle juuri nyt. Kiitos joka tapauksessa!
[Nimi]"""),
    ("Uudelle kontaktille: ensin keskustelu",
     """Hei [Etunimi]!

Kiitos, että hyväksyit yhteyspyyntöni. Olen kiinnostunut [Yritys]-yrityksestä ja erityisesti [tiimi/ala]-tiimin työstä. Olisiko sinulla aikaa 15 minuutin keskusteluun lähiaikoina? Kuulisin mielelläni, millaista teillä on työskennellä ja mitä tiimissä arvostetaan.

Ymmärrän hyvin, jos aikataulusi on kiireinen.
Ystävällisin terveisin
[Nimi]"""),
]
