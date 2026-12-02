"""Suomenkieliset sisällöt: kehotteet, teoria, tsemppilauseet sekä LinkedIn ja verkostot.
Jokainen kehote on valmis kopioitavaksi. Hakasulkeissa olevat kohdat käyttäjä täydentää itse tekoälykeskustelussa."""

CV = "[Liitä ansioluettelosi tähän tai lisää se tiedostona keskusteluun]"
AD = "[Liitä työpaikkailmoitus tähän]"
CV_OPTIONAL = "[Liitä ansioluettelosi tähän tai poista tämä kohta]"

# ================================================================ ANSIOLUETTELO
# (otsikko, selitys, kehote)

CV_STEPS = [
    ("Vaihe 1. Arviointi",
     "Aloita uusi keskustelu ja liitä tämä kehote. Tekoäly arvioi ansioluettelosi ja kertoo, mikä siinä toimii ja mitä kannattaa parantaa.",
     f"""Olet kokenut urakonsultti, ja autat minua parantamaan ansioluetteloani. Edetään vaihe kerrallaan.

Arvioi ensin ansioluetteloni asteikolla 0–100 ja kerro:
- lyhyt yleisarvio (1–2 virkettä)
- 3–5 vahvuutta
- 3–6 konkreettista kehityskohdetta, esimerkiksi luetellaanko tehtäviä tulosten sijaan, puuttuuko lukuja, ovatko verbit vaisuja tai onko mukana turhaa tietoa.

Älä vielä kirjoita ansioluetteloa uudelleen. Jatketaan siitä seuraavaksi.

Ansioluetteloni:
{CV}"""),
    ("Vaihe 2. Tarkentavat kysymykset",
     "Liitä tämä samaan keskusteluun. Tekoäly kysyy saavutuksistasi, jotta ne saadaan kirjoitettua XYZ-kaavalla. Mitä tarkemmin vastaat, sitä vahvemmaksi ansioluettelo muuttuu, eikä tekoälyn tarvitse keksiä mitään puolestasi. Vastaa omin sanoin. Arviotkin käyvät hyvin.",
     """Kysy seuraavaksi 5–8 kysymystä, joiden avulla saavutukseni saadaan kirjoitettua XYZ-kaavalla: ”Saavutin [X], mitattuna [Y], tekemällä [Z]”.

- Kysy konkreettisista tuloksista ja luvuista: ihmisistä, rahasta, aikatauluista ja prosenteista.
- Kysy myös, millaisia työkaluja ja menetelmiä käytin.
- Liitä jokainen kysymys tiettyyn työpaikkaan tai ansioluettelon kohtaan.
- Anna jokaiseen kysymykseen lyhyt esimerkkivastaus.

Odota vastauksiani ennen kuin jatkat."""),
    ("Vaihe 3. Uusi ansioluettelo",
     "Kun olet vastannut kysymyksiin, liitä tämä samaan keskusteluun. Tekoäly kirjoittaa ansioluettelosi uudelleen Harvard-mallin mukaan.",
     """Kirjoita nyt ansioluetteloni uudelleen Harvard-mallin mukaan. Käytä alkuperäistä ansioluetteloani ja vastauksiani.

Rakenne:
- Ylimpänä nimi keskitettynä ja sen alla yhteystiedot: puhelin, sähköposti, paikkakunta ja LinkedIn.
- Osiot tässä järjestyksessä: Profiili (2–3 virkettä), Työkokemus, Koulutus, Vapaaehtoistoiminta tai luottamustehtävät (jos niitä on) sekä Taidot ja kielet.
- Osioiden otsikot isoin kirjaimin ja niiden alla vaakaviiva.
- Jokaisesta tehtävästä ensimmäisellä rivillä organisaatio lihavoituna ja paikkakunta, seuraavalla rivillä tehtävänimike kursiivilla ja ajankohta oikeassa reunassa. Niiden alla 2–5 kohtaa.
- Koulutuksesta oppilaitos, paikkakunta, tutkinto ja ajankohta samalla tavalla.

Sisältö:
- Aloita jokainen kohta vahvalla verbillä, esimerkiksi johdin, kehitin tai kasvatin.
- Käytä XYZ-kaavaa aina, kun tiedot riittävät.
- Uusin tehtävä ensin jokaisessa osiossa. Pituus enintään kaksi sivua, mieluiten yksi.
- Älä lisää kuvaa, ikää tai siviilisäätyä.
- Älä keksi mitään. Jos jostakin kohdasta puuttuu luku, muotoile se ilman lukua.

Kirjoita ansioluettelo samalla kielellä kuin alkuperäinen. Luettele lopuksi asiat, jotka minun kannattaa vielä tarkistaa tai täydentää itse."""),
]

CV_LANG_TIP = "Haluatko ansioluettelon toisella kielellä? Lisää kehotteen loppuun esimerkiksi: *Kirjoita ansioluettelo englanniksi.*"

REFINE_INTRO = "Jos valmiissa ansioluettelossa on vielä korjattavaa, kopioi sopiva pyyntö samaan keskusteluun. Voit myös muokata pyyntöä tai kirjoittaa oman."

REFINE_EXAMPLES = [
    "Tiivistä ansioluettelo yhdelle sivulle.",
    "Nosta paremmin esiin kokemukseni johtamisesta ja projektinhallinnasta.",
    "Muokkaa ansioluettelo sopimaan tähän työpaikkailmoitukseen: [liitä ilmoitus tähän]",
    "Tiivistä profiiliteksti kahteen virkkeeseen.",
    "Käännä ansioluettelo englanniksi.",
    "Tee sanamuodoista napakampia ja karsi toistot.",
    "Tarkista kielioppi ja yhtenäistä päivämäärien muoto.",
    "Olen vaihtamassa alaa. Nosta esiin taidot, joista on hyötyä alalla [ala].",
    "Lisää avainsanoja, joilla rekrytoijat etsivät osaajia alalta [ala].",
    "Kirjoita kaksi versiota: tiivis ja laajempi.",
]

# ================================================================ TYÖPAIKKAILMOITUS

KEYWORDS = (
    "Avainsanat",
    "Tekoäly poimii ilmoituksesta taidot, työkalut ja sanamuodot, jotka kannattaa nostaa esiin ansioluettelossa. Jos liität mukaan myös ansioluettelosi, tekoäly vertaa sitä ilmoitukseen.",
    f"""Olet rekrytoija ja urakonsultti. Käy läpi alla oleva työpaikkailmoitus ja auta minua muokkaamaan ansioluetteloni siihen sopivaksi.

1. Ketä tehtävään oikeasti etsitään? Kerro 1–2 virkkeellä.
2. Listaa ammatilliset taidot ja merkitse, onko kyse vaatimuksesta vai eduksi luettavasta.
3. Listaa työkalut, ohjelmat ja sertifikaatit samalla tavalla.
4. Listaa vuorovaikutustaidot ja muut yleiset taidot.
5. Poimi ilmoituksesta sanamuodot, jotka kannattaa toistaa ansioluettelossa sellaisinaan. Niiden avulla hakemus menee läpi rekrytointijärjestelmän (ATS) suodatuksesta.
6. Anna 3–4 vinkkiä, miten muokkaan ansioluetteloni juuri tähän tehtävään.

Jos liitän mukaan myös ansioluetteloni, vertaa sitä ilmoitukseen: mitkä avainsanat siinä jo ovat, mitkä puuttuvat ja mihin ne voi lisätä totuudenmukaisesti.

Kirjoita termit samassa muodossa kuin ilmoituksessa ja selitykset suomeksi.

Työpaikkailmoitus:
{AD}

Ansioluetteloni (vapaaehtoinen):
{CV_OPTIONAL}""",
)

LETTER_STEPS = [
    ("Vaihe 1. Kysymykset",
     "Tekoäly kysyy ensin motivaatiostasi, kokemuksestasi, taidoistasi ja siitä, mitä voit tuoda yritykselle.",
     f"""Olet urakonsultti, ja autat minua kirjoittamaan työhakemuksen alla olevaan ilmoitukseen. Edetään kahdessa vaiheessa.

Kysy ensin 5–7 kysymystä. Kysy ainakin:
- miksi juuri tämä yritys ja tehtävä kiinnostavat minua
- missä olen työskennellyt aiemmin ja mitä tein siellä
- mitä ilmoituksessa mainituista taidoista minulla on, esimerkkien kanssa
- millaisia tuloksia voin tuoda yritykselle
- 1–2 kysymystä juuri tämän tehtävän erityispiirteistä.

Jos liitän mukaan ansioluetteloni, älä kysy asioita, jotka käyvät siitä jo ilmi.
Odota vastauksiani ennen kuin kirjoitat hakemuksen.

Työpaikkailmoitus:
{AD}

Ansioluetteloni (vapaaehtoinen):
{CV_OPTIONAL}"""),
    ("Vaihe 2. Työhakemus",
     "Kun olet vastannut kysymyksiin, liitä tämä samaan keskusteluun. Tekoäly kirjoittaa hakemuksen vastaustesi pohjalta.",
     """Kirjoita nyt vastausteni perusteella työhakemus, pituudeltaan 220–350 sanaa.

- Aloita tervehdyksellä. Jos rekrytoijan nimeä ei tiedetä, käytä neutraalia tervehdystä.
- Kerro heti alussa, mitä tehtävää haen ja miksi juuri tämä yritys kiinnostaa minua.
- Anna 2–3 esimerkkiä kokemuksesta, joka vastaa ilmoituksen vaatimuksia. Mainitse tulokset, mieluiten lukuina.
- Kerro, mitä hyötyä tuon yritykselle.
- Lopeta ehdottamalla tapaamista ja lisää allekirjoitus.

Kirjoita elävästi ja itsevarmasti, mutta älä kankeasti tai mielistellen. Käytä ilmoituksen avainsanoja luontevasti. Älä keksi mitään. Jos tietoa puuttuu, jätä kohtaan paikkamerkki hakasulkeisiin.
Kirjoita hakemus samalla kielellä kuin työpaikkailmoitus."""),
]

LETTER_LANG_TIP = "Hakemus kirjoitetaan samalla kielellä kuin ilmoitus. Jos haluat toisen kielen, lisää kehotteen loppuun esimerkiksi: *Kirjoita hakemus englanniksi.*"

INTERVIEW_STEPS = [
    ("Vaihe 1. Harjoitushaastattelu",
     "Tekoäly esittää kysymykset yksi kerrallaan ja antaa palautetta jokaisesta vastauksestasi.",
     f"""Auta minua valmistautumaan työhaastatteluun alla olevaan tehtävään.

1. Laadi 8–10 todennäköistä kysymystä: motivaatiosta, kokemuksesta ja ammattitaidosta sekä tilanteista, joissa olen toiminut (”Kerro tilanteesta, jossa…”).
2. Harjoitellaan sitten yhdessä. Esitä yksi kysymys kerrallaan ja odota vastaustani. Kerro sen jälkeen lyhyesti, mikä vastauksessa toimi, mitä voisin parantaa ja miten vastauksen voisi rakentaa STAR-menetelmällä. Siirry sitten seuraavaan kysymykseen.

Työpaikkailmoitus:
{AD}"""),
    ("Vaihe 2. Omat kysymykset ja kiitosviesti",
     "Liitä tämä samaan keskusteluun harjoituksen jälkeen. Omat kysymykset osoittavat työnantajalle, että olet aidosti kiinnostunut, ja kiitosviesti jättää hyvän viimeisen vaikutelman.",
     """Ehdota vielä viisi hyvää kysymystä, jotka voin itse esittää haastattelussa. Kirjoita lisäksi lyhyt kiitosviesti, jonka voin lähettää haastattelijalle haastattelun jälkeen."""),
]

# ================================================================ TUKI JA NEUVOT

SUPPORT_INTRO = "Valitse tilanne, joka kuvaa oloasi tai kysymystäsi parhaiten, ja kopioi kehote tekoälykeskusteluun. Voit kertoa siellä omin sanoin lisää."

_FEEL = """Olet lämmin, rauhallinen ja rehellinen urakoutsi. Etsin töitä, ja {tilanne}.

Vastaa minulle suomeksi ja sinutellen, noin 100–170 sanaa. Tunnista tunteeni dramatisoimatta ja ilman kliseitä. Jos kerron, mitä olen jo saanut aikaan, nosta se esiin. Ehdota lopuksi 1–3 pientä askelta, jotka jaksan tehdä tänään. Jos vaikuttaa siltä, että voin todella huonosti, kehota minua lempeästi puhumaan läheiselle tai hakemaan ammattiapua.

Kerron vielä omin sanoin:
[Kirjoita tähän, jos haluat. Voit kertoa esimerkiksi, montako hakemusta olet lähettänyt.]"""

SUPPORT_GROUPS = [
    ("🫶 Tunteet ja jaksaminen",
     "Jos olo on todella raskas, puhu läheiselle tai hae ammattiapua. Et ole yksin.",
     [
         ("Stressaan todella paljon", _FEEL.format(tilanne="työnhaku stressaa minua todella paljon ja olo on jatkuvasti kireä")),
         ("Sain kielteisen vastauksen", _FEEL.format(tilanne="sain juuri kielteisen vastauksen hakemukseeni. Se harmittaa ja saa epäilemään itseäni")),
         ("Ei voimia eikä motivaatiota", _FEEL.format(tilanne="minulla ei juuri nyt ole voimia eikä motivaatiota jatkaa")),
         ("Epäilen itseäni", _FEEL.format(tilanne="olen alkanut epäillä itseäni, ja tuntuu, etten ole tarpeeksi hyvä mihinkään tehtävään")),
         ("Työhaastattelu jännittää", _FEEL.format(tilanne="minulla on pian työhaastattelu, joka jännittää kovasti. Kerro myös pari käytännön keinoa, joilla jännitystä voi hallita")),
     ]),
    ("🧭 Käytännön neuvot", "", [
        ("Miten erotun muista hakijoista?", """Olet kokenut urakonsultti ja rekrytoija. Haluan parantaa mahdollisuuksiani tulla huomatuksi työnhaussa.

Kerro konkreettisesti, miten voin erottua muista hakijoista:
- ansioluettelossa ja työhakemuksessa
- LinkedInissä
- verkostoitumalla ja ottamalla yhteyttä suoraan yrityksiin
- työhaastattelussa.

Anna jokaiseen kohtaan 2–3 käytännön vinkkiä. Ehdota lopuksi kolme asiaa, joista minun kannattaa aloittaa tällä viikolla. Vastaa suomeksi ja sinutellen.

Taustatietoa minusta:
[Kerro alastasi, kokemuksestasi ja siitä, millaista työtä haet]"""),
        ("Kukaan ei vastaa. Mitä teen?", """Olet kokenut urakonsultti. Olen lähettänyt hakemuksia, mutta vastauksia ei kuulu.

1. Kerro, kuinka kauan vastausta on tavallista odottaa ja milloin kannattaa ottaa itse yhteyttä.
2. Kirjoita lyhyt ja kohtelias muistutusviesti, jonka voin lähettää rekrytoijalle sähköpostilla tai LinkedInissä.
3. Ehdota, mitä voin tehdä odottaessani, jotta haku etenee.

Vastaa suomeksi ja sinutellen.

Tilanteeni:
[Mihin tehtävään hait, milloin lähetit hakemuksen ja kenelle voit kirjoittaa]"""),
        ("Olen hakenut pitkään ilman tuloksia", """Olet kokenut urakonsultti. Olen hakenut töitä pitkään, mutta en ole päässyt eteenpäin. Auta minua selvittämään, mikä voisi mennä pieleen.

Kysy minulta ensin 5–6 kysymystä: montako hakemusta olen lähettänyt, millaisiin tehtäviin, saanko kutsuja haastatteluun ja missä vaiheessa haku yleensä katkeaa. Odota vastauksiani.

Kerro sen jälkeen, mitkä ovat todennäköisimmät syyt ja mitä kannattaa muuttaa. Tee minulle selkeä suunnitelma kahdeksi seuraavaksi viikoksi. Vastaa suomeksi ja sinutellen."""),
        ("Miten hyödynnän verkostoani?", """Olet kokenut urakonsultti. Haluan hyödyntää verkostoani työnhaussa, mutta en tiedä, mistä aloittaa.

1. Auta minua kartoittamaan, keitä verkostooni kuuluu: entiset kollegat, opiskelukaverit, ystävät, harrastuspiirit ja muut.
2. Kerro, miten heitä kannattaa lähestyä niin, ettei pyyntö tunnu tungettelevalta.
3. Kirjoita kaksi lyhyttä viestipohjaa: tutulle ihmiselle ja vähemmän tutulle kontaktille.

Vastaa suomeksi ja sinutellen.

Ala tai tehtävä, jota haen:
[Kirjoita tähän]"""),
        ("Miten järjestän työnhaun arjen?", """Olet urakoutsi. Etsin töitä ja haluan arkeen rytmin, joka pitää haun käynnissä mutta ei uuvuta.

Tee minulle viikkosuunnitelma, jossa on aikaa hakemuksille, verkostoitumiselle, osaamisen kehittämiselle ja levolle. Pidä suunnitelma realistisena ja kerro, miten pysyn motivoituneena. Vastaa suomeksi ja sinutellen.

Tilanteeni:
[Kerro esimerkiksi, montako tuntia päivässä voit käyttää työnhakuun ja mitä muuta arkeesi kuuluu]"""),
        ("Ansioluettelossani on aukko", """Olet kokenut urakonsultti. Ansioluettelossani on aukko, enkä tiedä, miten kertoa siitä.

1. Kerro, miten aukon voi esittää ansioluettelossa rehellisesti ja myönteisesti.
2. Kirjoita lyhyt ja luonteva vastaus, jonka voin antaa, jos asiasta kysytään haastattelussa.
3. Kerro, millaisia taitoja tai kokemuksia tuolta ajalta voi nostaa esiin.

Vastaa suomeksi ja sinutellen.

Aukon syy ja kesto:
[Esimerkiksi vanhempainvapaa, sairausloma, opiskelu, muutto toiseen maahan tai työttömyys]"""),
        ("Haluan vaihtaa alaa", """Olet kokenut urakonsultti. Haluan vaihtaa alaa ja tarvitsen suunnitelman.

1. Kysy ensin nykyisestä osaamisestani, kokemuksestani ja siitä, mikä uudessa alassa kiinnostaa minua. Odota vastauksiani.
2. Kerro sitten, mitkä taitoni ovat hyödyksi uudella alalla ja mitä minun kannattaa vielä opetella.
3. Tee 3–6 kuukauden suunnitelma, jolla pääsen alkuun.

Vastaa suomeksi ja sinutellen.

Nykyinen alani ja ala, jolle haluan siirtyä:
[Kirjoita tähän]"""),
        ("Miten neuvottelen palkasta?", """Olet kokenut urakonsultti. Tarvitsen apua palkkaneuvotteluun.

1. Kerro, miten selvitän tehtävän realistisen palkkatason ja mistä tietoa kannattaa etsiä.
2. Neuvo, miten vastaan, kun palkkatoivetta kysytään hakemuksessa tai haastattelussa.
3. Kirjoita esimerkkivastaus, jolla perustelen palkkatoiveeni.
4. Kerro, mistä muusta palkan lisäksi voi neuvotella.

Vastaa suomeksi ja sinutellen.

Tehtävä, paikkakunta ja kokemukseni:
[Kirjoita tähän]"""),
        ("Mietin, otanko tarjouksen vastaan", """Olet kokenut urakonsultti. Sain työtarjouksen ja mietin, otanko sen vastaan. Auta minua tekemään päätös rauhassa.

1. Kysy minulta ensin, mikä minulle on työssä tärkeintä. Odota vastaustani.
2. Auta sitten vertaamaan tarjousta, tai tarjouksia, näihin minulle tärkeisiin asioihin.
3. Kerro, mitä työnantajalta kannattaa vielä kysyä ennen päätöstä.

Vastaa suomeksi ja sinutellen.

Tarjouksen tiedot:
[Tehtävä, palkka, työsuhde, työn muoto ja muut tärkeät asiat. Jos tarjouksia on kaksi, kerro molemmista.]"""),
    ]),
]

# ================================================================ HARVARD-MALLI

HARVARD_POINTS = """
- **Sopiva pituus.** Yksi tai kaksi sivua riittää. Rekrytoija silmäilee ansioluettelon ensin nopeasti, ja olennainen löytyy heti.
- **Selkeä ja helppolukuinen.** Rakenne on yksinkertainen, ja jokainen kohta kertoo lyhyesti, mitä sait aikaan.
- **Rekrytointijärjestelmät lukevat sen.** Yksinkertainen rakenne ilman taulukoita ja palstoja menee ATS-järjestelmistä läpi.
- **Tuttu ja asiallinen.** Malli tunnetaan laajasti, ja se sopii sekä suomalaisille että kansainvälisille työnantajille.
"""
HARVARD_INTRO = "Harvard-malli on selkeä ja yksinkertainen ansioluettelopohja, jota Harvardin yliopiston urapalvelut suosittelevat. Se toimii lähes millä tahansa alalla."
HARVARD_CAPTION = "Esimerkki Harvard-mallin ansioluettelosta. Henkilö ja tiedot ovat keksittyjä."

# ================================================================ TEORIA

THEORY = [
    ("XYZ-kaava: näin kirjoitat saavutuksistasi", """
Kaavan teki tunnetuksi Googlen entinen henkilöstöjohtaja Laszlo Bock: **”Saavutin [X], mitattuna [Y], tekemällä [Z]”**. X on tulos, Y mittari ja Z se, mitä teit.

> ❌ Vastasin yrityksen sosiaalisesta mediasta.
> ✅ Kasvatin Instagram-tilin tavoittavuutta 40 % puolessa vuodessa aloittamalla viikoittaiset sisältösarjat ja yhteistyön mikrovaikuttajien kanssa.

> ❌ Työskentelin asiakkaiden parissa.
> ✅ Lyhensin asiakkaiden odotusaikaa 24 tunnista 4 tuntiin ottamalla Zendeskissä käyttöön vastauspohjat ja tikettijonon.

**Mistä luvut löytyvät?** Rahasta (säästit tai toit tuloja), ajasta (nopeammin, etuajassa), määrästä (asiakkaat, tilaukset, tiimin koko), laadusta (vähemmän virheitä, paremmat arviot) ja sijoituksista (paras N:stä).

Arvio on parempi kuin ei lukua lainkaan, kunhan se on rehellinen. Haastattelussa sinua saatetaan pyytää kertomaan, mihin luku perustuu.
"""),
    ("Harvard-mallin ansioluettelo", """
Harvard-malli on selkeä ja tiivis ansioluettelopohja, jota Harvardin yliopiston urapalvelut suosittelevat opiskelijoille ja vastavalmistuneille. Sitä arvostetaan, koska rekrytoija löytää siitä olennaisen muutamassa sekunnissa.

- **Yläosa:** nimi keskellä ja sen alla yhteystiedot: puhelin, sähköposti, paikkakunta ja LinkedIn.
- **Osiot:** Profiili, Työkokemus, Koulutus, Vapaaehtoistoiminta tai luottamustehtävät sekä Taidot ja kielet. Otsikot isoin kirjaimin ja niiden alla vaakaviiva.
- **Jokainen tehtävä:** organisaatio lihavoituna ja paikkakunta samalla rivillä, tehtävänimike kursiivilla ja ajankohta seuraavalla rivillä ja niiden alla 2–5 kohtaa.
- **Kohdat** alkavat verbillä, esimerkiksi *johdin* tai *kehitin*. Aiemmista työpaikoista kirjoitetaan menneessä aikamuodossa.
- **Pituus ja ulkoasu:** yksi tai kaksi sivua, yksi fontti kokoa 10–12 pt, ei taulukoita, kuvakkeita eikä palstoja. Uusin tieto ensin.
- **Pois jätetään** kuva, ikä ja siviilisääty. Käytäntö on yhdysvaltalainen. Suomessa kuva on ansioluettelossa melko yleinen, mutta se ei ole pakollinen.
"""),
    ("Vahvat verbit", """
Kohdan alussa oleva verbi kertoo, mikä oli sinun roolisi. Laimeat ilmaukset, kuten *osallistuin*, *vastasin* tai *avustin*, piilottavat tuloksen.

- **Johtaminen:** johdin, käynnistin, organisoin, koordinoin, perehdytin
- **Tulokset:** kasvatin, vähensin, nopeutin, säästin, ylitin
- **Kehittäminen:** kehitin, suunnittelin, otin käyttöön, automatisoin
- **Analysointi:** selvitin, arvioin, tunnistin, ennustin
- **Viestintä:** neuvottelin, esittelin, koulutin, vakuutin

Englanniksi esimerkiksi *led, launched, increased, reduced, developed, implemented, analysed, negotiated*.
"""),
    ("Avainsanat ja rekrytointijärjestelmät (ATS)", """
Moni yritys käsittelee hakemukset rekrytointijärjestelmässä (ATS, Applicant Tracking System). Järjestelmä etsii hakemuksista samoja sanoja kuin ilmoituksessa, ja rekrytoija hakee usein ehdokkaita itsekin hakusanoilla.

- Käytä ilmoituksen sanamuotoja sellaisinaan, jos ne pitävät paikkansa: *projektinhallinta* eikä *vedin projekteja*, *Excel* eikä *taulukot*.
- Kirjoita lyhenteet auki ainakin kerran, esimerkiksi *hakukoneoptimointi (SEO)*.
- Pidä ulkoasu yksinkertaisena: ei taulukoita, palstoja, tekstiä kuvissa eikä ylä- tai alatunnisteita. Tallenna ansioluettelo .docx-muodossa tai tekstipohjaisena PDF:nä.
- Käytä tuttuja otsikoita: *Työkokemus*, *Koulutus*, *Taidot*.
- Älä listaa avainsanoja pelkän järjestelmän takia. Lopulta ansioluettelosi lukee ihminen.
"""),
    ("Työhakemus", """
Hyvä työhakemus vastaa kysymykseen: miksi juuri sinä ja miksi juuri tänne? Se ei toista ansioluetteloa.

1. **Aloitus:** mitä tehtävää haet ja mikä yrityksessä kiinnostaa sinua, esimerkiksi tuote, toiminta-ajatus tai tuore uutinen.
2. **Näytöt:** 2–3 saavutusta, jotka liittyvät suoraan ilmoituksen vaatimuksiin, mieluiten lukuina.
3. **Hyöty:** mitä saat aikaan ensimmäisten kuukausien aikana.
4. **Lopetus:** kerro olevasi valmis keskustelemaan, kiitä ja lisää yhteystietosi.

Sopiva pituus on 250–400 sanaa eli enintään sivu. Puhuttele vastaanottajaa nimeltä, jos nimi löytyy. Kirjoita jokaiseen paikkaan oma hakemus, sillä yleispätevän hakemuksen tunnistaa heti.
"""),
    ("Yleisimmät virheet ansioluettelossa", """
- Tehtävät on lueteltu, mutta tuloksia ei mainita (*vastasin…*).
- Pituutta on yli kaksi sivua, tai vanhaa ja epäolennaista kokemusta kuvataan liian tarkasti.
- Tekstissä on kirjoitusvirheitä tai päivämäärät ovat eri muodoissa. Lue teksti ääneen tai pyydä ystävää lukemaan se.
- Sähköpostiosoite on epäasiallinen tai linkit eivät toimi.
- Kaikkiin paikkoihin lähtee sama ansioluettelo. Muokkaa ainakin profiilitekstiä ja kohtien järjestystä.
- Adjektiiveja ilman näyttöjä: *paineensietokykyinen, sosiaalinen*.
- Valheet. Ne paljastuvat nopeammin kuin luulisi.
"""),
    ("Työhaastattelu ja STAR-menetelmä", """
Kun sinua pyydetään kertomaan tilanteesta, jossa toimit jollain tavalla (”Kerro tilanteesta, jossa…”), vastaa STAR-rakenteella:

- **S, Situation eli tilanne:** taustan lyhyt kuvaus.
- **T, Task eli tehtävä:** mikä oli sinun tehtäväsi.
- **A, Action eli toiminta:** mitä sinä itse teit. Tämä on vastauksen tärkein osa.
- **R, Result eli tulos:** miten kävi, mieluiten lukuina, ja mitä opit.

Valmistele etukäteen 5–6 tarinaa: onnistuminen, epäonnistuminen, erimielisyys, johtaminen, vaikea tehtävä ja nopea oppiminen. Sama tarina sopii usein moneen kysymykseen.

Mieti myös omat kysymyksesi, esimerkiksi: ”Miltä onnistuminen näyttää tässä tehtävässä puolen vuoden päästä?”, ”Millaisia haasteita tiimillä on juuri nyt?” ja ”Miten rekrytointi etenee tästä?”
"""),
    ("Hakuprosessi ja muistutusviestit", """
- Työnhaku on suppilo: monesta hakemuksesta vain osa johtaa haastatteluun. Säännöllisyys on tärkeämpää kuin täydellisyys.
- Aseta viikkotavoitteet asioille, joihin voit itse vaikuttaa, esimerkiksi *8 hakemusta ja 2 viestiä tutuille*. Älä aseta tavoitteeksi lopputulosta, kuten *saan työtarjouksen*.
- Jos vastausta ei ole kuulunut 7–10 päivään, voit lähettää rekrytoijalle lyhyen viestin. Merkitse päivämäärä hakemustaulukon sarakkeeseen *Seuraava askel*.
- Verkostoidu. Moni paikka täytetään suositusten kautta. Ota yhteyttä entisiin kollegoihin ja oman oppilaitoksesi alumneihin LinkedInissä.
- Lähetä haastattelun jälkeen kiitosviesti vuorokauden sisällä.
"""),
    ("Kun tulee kielteisiä vastauksia", """
Kielteiset vastaukset kuuluvat työnhakuun, myös hyvin vahvoilla hakijoilla. Usein syy ei ole sinussa lainkaan: paikka täytettiin sisäisesti, budjetti muuttui tai valituksi tuli joku, jolla oli harvinaista kokemusta.

- Erota itsesi ja lopputulos. Kielteinen vastaus koskee sopivuutta juuri tähän tehtävään, ei sinun arvoasi.
- Jos pääsit haastatteluun, pyydä kohteliaasti palautetta.
- Seuraa asioita, joihin voit vaikuttaa: lähetettyjä hakemuksia, valmistautumista ja uusia kontakteja.
- Pidä taukoja. Työnhaussa voi uupua, ja lepo kuuluu suunnitelmaan.
- Puhu jonkun kanssa: ystävän, mentorin tai vaikka tekoälyn. Tukikehotteet löytyvät Edistyminen-välilehdeltä.
"""),
]

# ================================================================ TSEMPPI

SUPPORT = [
    "Jokainen hakemus vie eteenpäin, vaikka vastausta ei olisi vielä kuulunut.",
    "Kielteinen vastaus kertoo sopivuudesta, ei sinun arvostasi.",
    "Olet tehnyt enemmän kuin huomaatkaan. Katso, montako ruutua on jo väritetty.",
    "Pieni askel tänään on parempi kuin täydellinen suunnitelma huomenna.",
    "Lepo kuuluu suunnitelmaan. Saat pitää tauon ja jatkaa myöhemmin.",
    "Vahvatkin hakijat saavat kielteisiä vastauksia. Olet mukana, ja se on tärkeintä.",
    "Vertaa itseäsi vain eiliseen itseesi.",
    "Sinnikkyytesi on jo itsessään saavutus.",
]


# ================================================================ LINKEDIN JA VERKOSTOT

PROFILE_GUIDE = """
Rekrytoijat etsivät LinkedInistä ehdokkaita hakusanoilla, joten profiilisi toimii kuin ansioluettelo, joka on aina esillä. Käy nämä kohdat läpi järjestyksessä.

**1. Profiilikuva ja taustakuva**
- Valitse selkeä ja valoisa kuva, jossa kasvosi näkyvät hyvin, ilme on ystävällinen ja tausta rauhallinen. Kuva saa olla arkinen, kunhan se on tarkka.
- Taustakuvaksi sopii alaasi liittyvä kuva tai yksinkertainen grafiikka, jossa näkyy ammattinimikkeesi ja erikoisosaamisesi.

**2. Otsikko (Headline)**
Otsikko näkyy hakutuloksissa nimesi alla, joten se on profiilin tärkein rivi. Pelkkä *Työnhakija* tai *Open to work* ei kerro, mitä osaat.
- Kaava: **rooli | erikoisosaaminen | mitä hyötyä tuot**
- Esimerkki: *Riskienhallinnan asiantuntija | Luottoriskit ja viranomaisraportointi | Teen riskeistä ymmärrettäviä päätöksenteon tueksi*
- Käytä sanoja, joilla rekrytoija etsisi kaltaistasi ihmistä.

**3. Tietoja (About)**
Kirjoita 3–5 lyhyttä kappaletta. Toisin kuin ansioluettelossa, tässä kirjoitetaan minämuodossa.
1. Kuka olet ja millä alalla työskentelet.
2. Mitä osaat. Ujuta mukaan tärkeimmät avainsanat luontevasti.
3. 2–3 saavutusta lukuina. XYZ-kaava toimii tässäkin.
4. Mitä etsit seuraavaksi.
5. Kehota ottamaan yhteyttä ja lisää sähköpostiosoitteesi.

**4. Työkokemus**
- Käytä samoja tuloksia korostavia kohtia kuin ansioluettelossa.
- Kirjoita tehtävänimike siinä muodossa, jolla sitä haetaan, esimerkiksi *Data Analyst* eikä yrityksen sisäinen titteli.
- Liitä työpaikka yrityksen LinkedIn-sivuun, niin logo näkyy profiilissasi.

**5. Taidot (Skills)**
- Lisää taidot, jotka toistuvat tavoittelemiesi tehtävien ilmoituksissa, ja nosta tärkeimmät kärkeen.
- Pyydä kollegoita vahvistamaan (endorse) keskeisimmät taitosi.

**6. Open to Work**
Asetuksessa on kaksi näkyvyysvaihtoehtoa:
- **Vain rekrytoijat:** huomaamaton vaihtoehto. Muut jäsenet eivät näe kehystä, ja LinkedIn pyrkii piilottamaan tiedon nykyisen työnantajasi rekrytoijilta.
- **Kaikki LinkedIn-jäsenet:** profiilikuvaasi tulee vihreä #OpenToWork-kehys. LinkedInin vuonna 2020 julkaiseman datan mukaan kehystä käyttäneet saivat rekrytoijilta keskimäärin 40 % enemmän InMail-viestejä.

Täytä myös tavoittelemasi tehtävät, sijainti, työn muoto (paikan päällä, hybridi tai etä) ja aloitusaika.

**7. Muut yksityiskohdat**
- Muokkaa profiilisi osoite muotoon *linkedin.com/in/etunimi-sukunimi* ja lisää se ansioluetteloon.
- **Sijainti:** kaupunki tai alue, koska rekrytoijat rajaavat hakuja sijainnin mukaan.
- Kielitaito, sertifikaatit ja koulutukset.
- **Esittely (Featured):** portfolio, artikkeli, esitys tai projektin tulos.
- **Toinen kieli:** voit tehdä profiilistasi version myös toisella kielellä. Suomessa moni rekrytoija toimii englanniksi, joten englanninkielinen versio on usein hyödyllinen. Suositukset näkyvät kuitenkin vain profiilin ensisijaisella kielellä.
- **Suositukset:** 2–3 suositusta esihenkilöiltä tai kollegoilta lisäävät profiilin uskottavuutta. Lue lisää Suositukset-välilehdeltä.
"""

PROFILE_PROMPT = (
    "Kehote: LinkedIn-profiilin parantaminen",
    "Tekoäly ehdottaa otsikkoa, kirjoittaa Tietoja-osion ja muotoilee työkokemuksesi tuloksia korostaviksi.",
    f"""Olet LinkedIn-asiantuntija ja urakonsultti. Auta minua parantamaan LinkedIn-profiiliani niin, että rekrytoijat löytävät minut. Tavoittelen tehtävää: [kirjoita tavoittelemasi tehtävä, esimerkiksi riskienhallinnan asiantuntija].

1. Ehdota kolme vaihtoehtoa profiilin otsikoksi (Headline) kaavalla rooli | erikoisosaaminen | hyöty. Käytä hakusanoja, joilla rekrytoija etsisi kaltaistani ihmistä.
2. Kirjoita Tietoja-osio (About) minämuodossa, 3–5 lyhyttä kappaletta: kuka olen, mitä osaan, 2–3 saavutusta lukuina, mitä etsin ja kehotus ottaa yhteyttä.
3. Kirjoita jokaisesta työpaikasta 3–4 tuloksia korostavaa kohtaa XYZ-kaavalla: ”Saavutin [X], mitattuna [Y], tekemällä [Z]”.
4. Listaa 15 taitoa (Skills), jotka minun kannattaa lisätä, ja merkitse niistä viisi tärkeintä.
5. Anna kolme ideaa Esittely-osioon (Featured).

Älä keksi faktoja tai lukuja. Jos tietoa puuttuu, kysy minulta tai jätä kohtaan paikkamerkki hakasulkeisiin. Kirjoita profiilitekstit samalla kielellä kuin alla oleva aineisto, ellen pyydä muuta.

Ansioluetteloni tai nykyiset profiilitekstini:
{CV}""",
)

POSTS_GUIDE = """
Kun julkaiset ja kommentoit säännöllisesti, pysyt verkostosi näkyvillä ja osaamisesi tulee esiin käytännössä. Yksi julkaisu viikossa riittää hyvin.

**Seitsemän julkaisuideaa**
1. **Kerro, että etsit työtä:** mitä osaat, millaista tehtävää etsit, millä alueella ja miten muut voivat auttaa. Pyydä jakamaan julkaisua.
2. **Projektitarina:** ongelma, mitä teit, tulos lukuina ja mitä opit.
3. **Mitä opin:** kurssi, sertifikaatti tai kirja ja siitä kolme konkreettista oppia.
4. **Näkemys alan uutiseen:** lyhyt tiivistelmä ja oma, perusteltu mielipiteesi.
5. **Kiitos:** nosta esiin kollega, mentori tai tiimi ja kerro, mitä opit heiltä.
6. **Työnhaun matka:** rehellinen ja rakentava havainto, esimerkiksi mitä haastattelut ovat sinulle opettaneet.
7. **Vinkkilista omalta alaltasi:** ”Viisi asiaa, jotka olisin halunnut tietää uran alussa”.

**Näin julkaisu toimii**
- Kaksi ensimmäistä riviä ratkaisevat, koska ne näkyvät ennen *…lisää*-linkkiä. Aloita kiinnostavalla väitteellä, luvulla tai kysymyksellä.
- Kirjoita lyhyitä kappaleita ja jätä niiden väliin tyhjä rivi.
- Lopeta kysymykseen, johon lukijat voivat vastata kommenteissa.
- Lisää 3–5 osuvaa aihetunnistetta, esimerkiksi #riskienhallinta, #data tai #työnhaku.
- Kuva, kaavio tai PDF-diaesitys herättää enemmän huomiota.
- Kommentoi muiden julkaisuja asiantuntevasti. Se on helpoin tapa tulla huomatuksi silloinkin, kun et itse julkaise.

**Vältä näitä**
- entisten työnantajien tai rekrytointien arvostelu
- pitkät tekstit ilman selkeää rakennetta
- luottamukselliset tiedot työpaikoistasi.
"""

POSTS_PROMPT = (
    "Kehote: julkaisuideat ja valmis julkaisu",
    "Täydennä hakasulkeissa olevat kohdat tekoälykeskustelussa.",
    """Olet LinkedIn-sisältöjen asiantuntija. Työskentelen alalla [kirjoita ammattisi tai tavoittelemasi tehtävä] ja etsin uutta työtä.

1. Ehdota seitsemän julkaisuideaa, jotka tuovat osaamiseni esiin ja auttavat rekrytoijia löytämään minut. Kerro jokaisen idean kohdalla, mitä sillä tavoitellaan.
2. Kirjoita sen jälkeen valmis julkaisu aiheesta: [kirjoita aihe tai kokemus, josta haluat kertoa, tai pyydä tekoälyä valitsemaan paras idea].

Julkaisun pituus on 120–200 sanaa. Kahden ensimmäisen rivin pitää herättää kiinnostus. Kirjoita lyhyitä kappaleita, lopeta lukijoille esitettyyn kysymykseen ja lisää 3–5 aihetunnistetta.
Sävy on asiantunteva ja aito, ei mainosmainen. Älä keksi faktoja. Jos tarvitset yksityiskohtia, kysy minulta ensin.""",
)

CONNECT_GUIDE = """
**Tärkeimmät rajoitukset:** yhteyspyynnön saateviesti saa olla enintään 200 merkkiä pitkä. Ilmaisella tilillä saateviestin voi lisäksi liittää vain muutamaan yhteyspyyntöön kuukaudessa (LinkedInin ohjeissa mainitaan 3–5). Käytä ne siis tärkeimpiin ihmisiin.

**Muille toimii kaksivaiheinen tapa:** lähetä yhteyspyyntö ilman viestiä ja kirjoita varsinainen viesti vasta, kun pyyntö on hyväksytty. Silloin pituusrajaa ei ole.

**Hyvä saateviesti**
- kertoo, miksi otat yhteyttä juuri tähän ihmiseen: yhteinen ala, julkaisu, tapahtuma tai yritys
- on lyhyt ja henkilökohtainen
- ei pyydä heti työpaikkaa tai suositusta.

Kaikki alla olevat pohjat mahtuvat 200 merkkiin, kun täydennät hakasulkeissa olevat kohdat lyhyesti.
"""

CONNECT_TEMPLATES = [
    ("Saman alan ammattilaiselle",
     "Hei [Etunimi]! Työskentelen alalla [ala] ja olen lukenut julkaisujasi aiheesta [aihe]. Olisi mukava verkostoitua kanssasi."),
    ("Rekrytoijalle",
     "Hei [Etunimi]! Huomasin, että rekrytoit yritykseen [Yritys]. Olen [ammatti] ja avoin uusille mahdollisuuksille. Verkostoidutaanko?"),
    ("Kohdeyrityksen työntekijälle",
     "Hei [Etunimi]! [Yritys] kiinnostaa minua kovasti. Voisinko kysyä sinulta lyhyesti, millaista siellä on työskennellä?"),
    ("Tapahtuman jälkeen",
     "Hei [Etunimi]! Oli mukava tavata tapahtumassa [tapahtuma], ja kiitos keskustelusta aiheesta [aihe]. Pidetään yhteyttä!"),
    ("Saman oppilaitoksen alumnille",
     "Hei [Etunimi]! Huomasin, että olemme molemmat opiskelleet oppilaitoksessa [oppilaitos]. Kuulisin mielelläni urapolustasi."),
]

FOLLOWUP_TEMPLATE = (
    "Viesti, kun yhteyspyyntö on hyväksytty",
    """Hei [Etunimi],

kiitos, että hyväksyit yhteyspyyntöni! Olen [ammatti], ja minulla on kokemusta erityisesti [osaamisalue]. Etsin parhaillaan uutta tehtävää alalta [ala].

Jos yrityksessä [Yritys] on nyt tai myöhemmin avoimia paikkoja, joihin osaamiseni voisi sopia, keskustelisin niistä mielelläni. Liitin ansioluetteloni tähän viestiin.

Ystävällisin terveisin
[Nimi]""",
)

RECO_GUIDE = """
LinkedIn-suositus on julkinen lausunto osaamisestasi. Rekrytoija lukee sitä kuin etukäteen annettua työtodistusta.

**Keneltä pyytää?**
- Ihmisiltä, jotka ovat nähneet työsi läheltä: esihenkilöltä, kollegalta, asiakkaalta, yhteistyökumppanilta tai omalta alaiseltasi.
- Mieluiten pian yhteisen projektin jälkeen, kun muistikuvat ovat vielä tuoreita.

**Miten pyytää?**
1. **Kysy ensin henkilökohtaisesti** viestillä tai kasvotusten. Lähetä virallinen pyyntö LinkedInissä vasta, kun hän on suostunut.
2. **Kerro, mitä toivot suosituksessa korostettavan:** 2–3 taitoa tai yksi tietty projekti. Silloin suosituksen kirjoittaminen on helppoa ja tulos osuu kohdalleen.
3. **Tarjoa apua:** voit lähettää muistiinpanoja yhteisistä projekteistanne.
4. **Tarjoudu kirjoittamaan suositus myös hänelle.**
5. **Kiitä**, kun suositus on julkaistu.

**Näin pyydät suositusta LinkedInissä:** avaa henkilön profiili ja valitse *Lisää* (More) ja *Pyydä suositusta*. Kerro, miten tunnette toisenne ja mikä oli silloin tehtäväsi, ja kirjoita henkilökohtainen viesti. Samalta henkilöltä voi pyytää yhden suosituksen kutakin tehtävää kohden.

**Vinkki:** kirjoita ensin itse suositus jollekulle, jonka kanssa olet tehnyt hyvää yhteistyötä. Moni haluaa vastata samalla mitalla.
"""

RECO_TEMPLATE = (
    "Suosituspyyntö",
    """Hei [Nimi]!

Toivottavasti sinulle kuuluu hyvää. Yhteistyömme projektissa [projekti] on jäänyt mieleeni erityisen hyvänä kokemuksena. Arvostin varsinkin [mitä arvostit, esimerkiksi tapaasi ratkaista ongelmia].

Päivitän parhaillaan LinkedIn-profiiliani, ja suositus sinulta olisi minulle todella arvokas. Ehtisitkö kirjoittaa lyhyen suosituksen? Siinä voisi tulla esiin esimerkiksi [taito 1] ja [taito 2] tai se, miten [konkreettinen tulos].

Kirjoitan mielelläni suosituksen myös sinulle. Kerro vain, mitä haluaisit siinä korostaa. Voin myös lähettää muistiinpanoja yhteisistä projekteistamme, jos niistä on apua.

Kiitos jo etukäteen!
[Oma nimi]""",
)

REFERRAL_GUIDE = """
Referral eli työntekijän suositus tarkoittaa, että yrityksen työntekijä suosittelee sinua avoimeen tehtävään. Suositus tehdään yleensä yrityksen omassa järjestelmässä tai suoraan rekrytoijalle.

**Miksi se kannattaa?**
- Suositeltu hakemus erottuu joukosta. Rekrytoija saa tiedon luotettavalta henkilöltä ja käy hakemuksen usein läpi tavallista aiemmin.
- Suomessa puhutaan **piilotyöpaikoista**: monet paikat täytetään verkostojen kautta ennen kuin niistä ilmoitetaan julkisesti, tai kokonaan ilman ilmoitusta.
- Monet yritykset maksavat työntekijöilleen suosittelupalkkion, joten pyynnöstäsi voi olla hyötyä myös suosittelijalle.

**Keneltä pyytää?**
1. Entisiltä kollegoilta ja esihenkilöiltä, jotka työskentelevät nyt kohdeyrityksessä.
2. Ystäviltä ja tutuilta, jotka ovat yrityksessä töissä.
3. Oman oppilaitoksesi alumneilta.
4. Ihmisiltä, jotka työskentelevät samassa tiimissä tai tehtävässä kuin hakemasi paikka.
5. Toisen asteen kontakteilta. Pyydä yhteistä tuttua esittelemään teidät.

**Mistä heidät löytää?**
- LinkedInistä: avaa yrityksen sivu ja valitse *Ihmiset* (People). Rajaa tuloksia oppilaitoksen, sijainnin tai tehtävän mukaan ja katso ensin omat 1. ja 2. asteen kontaktisi.
- Alumniverkostoista, ammattiliitoista ja alan yhdistyksistä.
- Alan tapahtumista, meetupeista ja rekrytointimessuilta.
- Alan Slack- ja Discord-yhteisöistä ja muista verkkoyhteisöistä.

**Näin pyydät suositusta**
1. **Valitse tietty avoin paikka** ja pidä sen linkki valmiina. Yleiseen kysymykseen ”voisitko suositella minua johonkin” on vaikea tarttua.
2. **Tutustu ennen kuin pyydät,** jos ette tunne toisianne hyvin. Pyydä ensin lyhyttä, vartin keskustelua yrityksestä ja tiimistä.
3. **Tee pyynnöstä helppo:** lähetä linkki ilmoitukseen, ansioluettelosi ja 2–3 virkkeen tiivistelmä siitä, miksi sovit tehtävään.
4. **Anna mahdollisuus kieltäytyä:** ”Ymmärrän täysin, jos tämä ei sovi sinulle.”
5. **Kiitä ja kerro, miten kävi,** vaikka et saisikaan paikkaa.

**Milloin?**
Pyydä suositusta mieluiten ennen kuin haet itse. Monissa yrityksissä suositus kirjautuu järjestelmään vain, jos työntekijä tekee sen ennen kuin hakija on lähettänyt oman hakemuksensa.

**Vältä näitä**
- Älä pyydä suositusta täysin tuntemattomalta heti ensimmäisessä viestissä.
- Älä lähetä samaa viestiä kymmenille ihmisille.
- Älä painosta, jos vastausta ei kuulu. Yksi kohtelias muistutus viikon päästä riittää.
"""

REFERRAL_TEMPLATES = [
    ("Tutulle tai entiselle kollegalle",
     """Hei [Nimi]!

Huomasin, että [Yritys] hakee tekijää tehtävään [tehtävä]: [linkki ilmoitukseen]. Tehtävä vaikuttaa sopivan minulle erinomaisesti, koska [1–2 virkettä kokemuksestasi ja osaamisestasi, jotka vastaavat ilmoitusta].

Voisitko suositella minua tähän tehtävään? Liitän mukaan ansioluetteloni ja lyhyen tiivistelmän, niin suositteleminen on sinulle mahdollisimman helppoa.

Ymmärrän täysin, jos tämä ei sovi sinulle juuri nyt. Kiitos joka tapauksessa!
[Nimi]"""),
    ("Uudelle kontaktille: ensin keskustelu",
     """Hei [Etunimi]!

Kiitos, että hyväksyit yhteyspyyntöni. [Yritys] kiinnostaa minua, ja erityisesti tiiminne työ alueella [tiimi tai ala]. Ehtisitkö jossain vaiheessa vartin keskusteluun? Kuulisin mielelläni, millaista teillä on työskennellä ja mitä tiimissänne arvostetaan.

Ymmärrän hyvin, jos kalenterisi on täynnä.
Ystävällisin terveisin
[Nimi]"""),
]

# ================================================================ XYZ-KAAVA (Ansioluettelo-välilehti)

XYZ_TITLE = "Mikä on XYZ-kaava?"
XYZ_BODY = """
XYZ-kaavan avulla kerrot saavutuksistasi niin, että rekrytoija näkee heti, mitä sait aikaan. Kaavan teki tunnetuksi Googlen entinen henkilöstöjohtaja Laszlo Bock.

> **Saavutin [X], mitattuna [Y], tekemällä [Z]**

- **X on tulos:** mitä sait aikaan.
- **Y on mittari:** millä tuloksen voi todentaa, esimerkiksi prosenteilla, euroilla, ajalla tai määrällä.
- **Z on keino:** mitä teit päästäksesi tulokseen.

Tarkkaa lukua ei aina tarvita. Rehellinen arvio, kuten *noin 20 %*, on parempi kuin ei lukua lainkaan. Tekoäly auttaa sinua löytämään luvut alla olevassa vaiheessa 2.
"""
XYZ_EXAMPLES_TITLE = "Ennen ja jälkeen"
XYZ_EXAMPLES = [
    ("🧑‍💼 Asiantuntija", "Vastasin projektien hallinnasta.",
     "Toin uuden toiminnanohjausjärjestelmän käyttöön kolmeen toimipisteeseen kaksi viikkoa etuajassa ja 8 % alle budjetin koordinoimalla 12 hengen projektitiimiä."),
    ("🛒 Kassamyyjä", "Palvelin asiakkaita kassalla.",
     "Palvelin vuorossa noin 300 asiakasta ja pidin kassan täsmällisenä kahden vuoden ajan ilman yhtään kassaeroa."),
    ("🎓 Vastavalmistunut", "Tein opinnäytetyön asiakastyytyväisyydestä.",
     "Tein opinnäytetyönä asiakaskyselyn paikalliselle kahvilalle, keräsin 120 vastausta ja esitin yrittäjälle viisi kehitysehdotusta, joista kaksi otettiin käyttöön."),
]

# ================================================================ HAKEMUS JA HAASTATTELU: JOHDANNOT

VAC_INFO = {
    "kw": [
        ("Miksi?", "Rekrytoija ja rekrytointijärjestelmä etsivät hakemuksesta samoja sanoja kuin ilmoituksessa. Jos ne puuttuvat, hyväkin hakemus voi jäädä huomaamatta."),
        ("Miten se toimii?", "Tekoäly käy ilmoituksen läpi ja poimii siitä tärkeimmät taidot, työkalut ja sanamuodot."),
        ("Mitä saat?", "Listan avainsanoista ja vinkit siihen, mihin kohtiin ansioluetteloa ne kannattaa lisätä."),
    ],
    "letter": [
        ("Miksi?", "Hyvä hakemus kertoo, miksi juuri sinä sovit juuri tähän paikkaan. Yleispätevän hakemuksen rekrytoija tunnistaa heti."),
        ("Miten se toimii?", "Tekoäly kysyy ensin motivaatiostasi ja kokemuksestasi ja kirjoittaa sitten hakemuksen vastaustesi pohjalta."),
        ("Miksi ensin kysymykset?", "Tekoäly tietää sinusta vain sen, mitä kerrot. Ilman vastauksiasi se kirjoittaa yleisen hakemuksen, joka voisi olla kenen tahansa. Kun kerrot ensin motivaatiostasi, kokemuksestasi ja konkreettisista esimerkeistä, hakemuksesta tulee henkilökohtainen ja uskottava. Lisäksi tekoälyn ei tarvitse keksiä asioita, joita et ole tehnyt."),
        ("Mitä saat?", "Valmiin, tähän ilmoitukseen räätälöidyn työhakemuksen, jota voit vielä muokata."),
    ],
    "interview": [
        ("Miksi?", "Kun olet harjoitellut vastauksia etukäteen, jännität vähemmän ja vastaat selkeämmin."),
        ("Miten se toimii?", "Tekoäly esittää todennäköisiä haastattelukysymyksiä yksi kerrallaan ja antaa palautetta vastauksistasi."),
        ("Miksi yksi kysymys kerrallaan?", "Oikeassa haastattelussa et näe kysymyksiä etukäteen, vaan vastaat niihin yksi kerrallaan. Kun harjoittelet samalla tavalla, totut miettimään vastauksen nopeasti ja jäsentämään sen selkeästi. Saat myös palautetta jokaisesta vastauksesta heti ja voit parantaa seuraavaa."),
        ("Mitä saat?", "Harjoitusta, valmiita tarinoita STAR-menetelmällä, omat kysymykset työnantajalle ja kiitosviestin."),
    ],
}

SUPPORT_ASKS_FIRST = {"Olen hakenut pitkään ilman tuloksia", "Haluan vaihtaa alaa", "Mietin, otanko tarjouksen vastaan"}
SUPPORT_ASKS_NOTE = "Tekoäly kysyy ensin muutaman kysymyksen, jotta neuvot sopivat juuri sinun tilanteeseesi."

# ================================================================ PORTFOLIO

PF_WHO = """
Portfolio ei ole vain suunnittelijoille ja valokuvaajille. Se on kokoelma työnäytteitä, joista rekrytoija näkee, mitä osaat ja miten työskentelet. Kun ansioluettelo **kertoo** osaamisesta, portfolio **näyttää** sen.

Portfoliosta on hyötyä erityisesti, jos
- haet luovalle, viestinnän, markkinoinnin, IT:n tai datan alalle
- vaihdat alaa ja haluat osoittaa uudet taitosi käytännössä
- olet vastavalmistunut, eikä työkokemusta ole vielä paljon
- tulokset ovat vaikeita selittää pelkällä tekstillä.
"""

PF_TYPES = [
    ("🌐 Oma portfoliosivusto",
     "Oma verkkosivu, jolla esittelet työnäytteesi ja itsesi. Joustavin ja ammattimaisin vaihtoehto.",
     "Sopii: luovat alat, markkinointi, viestintä, freelancerit.",
     "Työkalut: Canva Websites, Google Sites, Notion, Wix, WordPress, Framer."),
    ("📄 PDF-portfolio",
     "Tiivis 5–10 sivun tiedosto, jonka voit liittää hakemukseen tai lähettää sähköpostilla.",
     "Sopii: lähes kaikille aloille, erityisesti jos ilmoituksessa pyydetään työnäytteitä.",
     "Työkalut: Canva, Google Slides, PowerPoint, Figma."),
    ("🧩 Alan oma alusta",
     "Palvelu, jota juuri sinun alasi ammattilaiset ja rekrytoijat jo käyttävät.",
     "Sopii: design (Behance, Dribbble), ohjelmointi ja data (GitHub, Kaggle), kirjoittaminen (Medium, oma blogi).",
     "Vinkki: lisää jokaiseen projektiin lyhyt kuvaus, ei pelkkiä kuvia tai koodia."),
    ("💼 LinkedInin Esittely-osio",
     "Nopein tapa aloittaa: lisää profiiliisi linkkejä, PDF-tiedostoja, kuvia ja julkaisuja.",
     "Sopii: kaikille, myös niille, joilla ei vielä ole muuta portfoliota.",
     "Vinkki: valitse 3–5 parasta näytettä ja kirjoita jokaiselle yhden virkkeen kuvaus."),
]

PF_BY_FIELD = [
    ("Markkinointi ja viestintä", "kampanjat ja niiden tulokset, somejulkaisut, uutiskirjeet, tekstinäytteet, ennen ja jälkeen -vertailut"),
    ("Design ja visuaalinen ala", "brändi-ilmeet, käyttöliittymät, luonnoksista valmiiseen etenevät prosessit, kuvat ja taitot"),
    ("IT ja data", "GitHub-projektit, raportit ja dashboardit, analyysit, kuvaus siitä, minkä ongelman ratkaisit"),
    ("Myynti ja asiakaspalvelu", "asiakaspalautteet (luvalla ja nimettöminä), kehittämäsi prosessit, saavutetut tavoitteet lukuina"),
    ("Opetus, sosiaali- ja terveysala", "suunnittelemasi ohjelmat tai materiaalit, kehittämishankkeet, koulutukset ja todistukset"),
    ("Opiskelijat ja vastavalmistuneet", "opinnäytetyö, harjoittelun tuotokset, kurssiprojektit, ryhmätyöt ja vapaaehtoistyö"),
]

PF_STEPS = """
1. **Valitse 3–6 parasta näytettä.** Laatu on tärkeämpää kuin määrä. Valitse näytteet, jotka liittyvät haluamiisi tehtäviin.
2. **Kirjoita jokaisesta lyhyt case-kuvaus.** Pelkkä kuva tai linkki ei kerro, mikä oli sinun osuutesi ja mitä sait aikaan.
3. **Valitse muoto.** Aloita kevyesti esimerkiksi LinkedInin Esittely-osiosta tai PDF:stä. Oman sivuston voit tehdä myöhemmin.
4. **Kirjoita lyhyt esittely itsestäsi.** Kerro 2–3 virkkeellä, kuka olet, mitä teet ja millaista työtä etsit.
5. **Lisää yhteystiedot** ja linkki LinkedIn-profiiliisi.
6. **Lisää linkki portfolioon** ansioluetteloon, LinkedIniin ja sähköpostin allekirjoitukseen.
7. **Päivitä säännöllisesti.** Vaihda vanhat näytteet uusiin ja parempiin.
"""

PF_CASE = """
Hyvä case-kuvaus on lyhyt, ja siinä on selkeä rakenne. Sama logiikka toimii kuin STAR-menetelmässä:

- **Tausta:** mikä oli tilanne tai ongelma?
- **Oma roolini:** mitä minä tein? Kerro rehellisesti, jos kyse oli ryhmätyöstä.
- **Toteutus:** miten tein sen ja millä työkaluilla?
- **Tulos:** mitä sain aikaan, mieluiten lukuina?
- **Mitä opin:** mitä tekisin seuraavalla kerralla toisin?

Muista luottamuksellisuus. Kysy lupa ennen kuin julkaiset työnantajan tai asiakkaan materiaalia, ja poista tunnistettavat tiedot tarvittaessa. Voit myös kertoa projektista yleisellä tasolla ilman yrityksen nimeä.
"""

PF_MISTAKES = """
- Liian monta näytettä ilman valintaa. Rekrytoija ehtii katsoa vain muutaman.
- Kuvia ilman selitystä siitä, mikä oli sinun osuutesi.
- Vanhentuneet tai rikkinäiset linkit.
- Luottamuksellista tietoa ilman lupaa.
- Portfolio, jota ei löydä: linkki puuttuu ansioluettelosta ja LinkedInistä.
"""

PF_PROMPTS = [
    ("Vaihe 1. Valitse portfolion sisältö",
     "Tekoäly kysyy ensin kokemuksestasi ja ehdottaa sitten, mitkä työt kannattaa nostaa portfolioon ja missä muodossa.",
     """Olet kokenut urakonsultti. Haluan tehdä portfolion, jolla näytän osaamiseni työnhaussa.

1. Kysy minulta ensin 5–6 kysymystä: millä alalla työskentelen, millaista työtä haen, millaisia projekteja tai töitä olen tehnyt ja mitä niistä voi näyttää. Odota vastauksiani.
2. Ehdota sitten 3–6 työnäytettä, jotka minun kannattaa nostaa portfolioon, ja perustele valinnat.
3. Suosittele portfolion muoto (oma sivusto, PDF, alan alusta tai LinkedInin Esittely-osio) ja kerro, miksi se sopii minulle.

Vastaa suomeksi ja sinutellen. Älä keksi projekteja, joita en ole maininnut."""),
    ("Vaihe 2. Kirjoita case-kuvaus",
     "Liitä tämä samaan keskusteluun jokaisesta valitusta työnäytteestä erikseen.",
     """Kirjoita case-kuvaus tästä työnäytteestä portfoliotani varten. Pituus 120–200 sanaa.

Rakenne:
- Tausta: mikä oli tilanne tai ongelma
- Oma roolini: mitä minä tein
- Toteutus: miten ja millä työkaluilla
- Tulos: mitä sain aikaan, mieluiten lukuina
- Mitä opin

Kirjoita selkeästi ja asiantuntevasti, ilman liioittelua. Älä keksi tuloksia tai lukuja. Jos tietoa puuttuu, kysy minulta.

Tiedot työnäytteestä:
[Kerro projektista omin sanoin: mitä tehtiin, mikä oli sinun osuutesi ja mitä siitä seurasi]"""),
    ("Vaihe 3. Esittelyteksti portfolion alkuun",
     "Lopuksi tekoäly kirjoittaa lyhyen esittelyn, joka avaa portfoliosi.",
     """Kirjoita portfolioni alkuun lyhyt esittelyteksti, 2–4 virkettä. Kerro, kuka olen, mitä teen ja millaista työtä etsin. Sävy on ammattimainen mutta lämmin. Tee lisäksi kaksi vaihtoehtoista otsikkoa portfolion etusivulle.

Käytä tämän keskustelun tietoja. Jos jotain puuttuu, kysy minulta."""),
]

# ================================================================ MISTÄ TÖITÄ

JOBS_PLATFORMS = [
    ("🏛️ Työmarkkinatori", "tyomarkkinatori.fi",
     "Julkishallinnon ylläpitämä palvelu, jossa on paljon ilmoituksia kaikilta aloilta. Täällä myös ilmoittaudut työnhakijaksi ja teet työnhakuprofiilin.",
     "Hyvä kaikille. Tee ainakin työnhakuprofiili, niin saat työpaikkaehdotuksia automaattisesti."),
    ("🔎 Duunitori", "duunitori.fi",
     "Suomen suosituimpia työnhakupalveluita. Kokoaa ilmoituksia monesta lähteestä yhteen hakuun.",
     "Tee oma profiili ja tallenna Duunivahti, niin uudet sopivat paikat tulevat sähköpostiisi."),
    ("💼 LinkedIn Jobs", "linkedin.com/jobs",
     "Erityisesti asiantuntija-, IT- ja kansainväliset tehtävät. Näet usein myös, kuka rekrytoi ja ketä tunnet yrityksestä.",
     "Laita profiiliisi Open to Work ja tallenna hakuja, niin saat ilmoituksia uusista paikoista."),
    ("📰 Jobly", "jobly.fi",
     "Alma Median työpaikkapalvelu. Ilmoituksia näkyy myös Iltalehden ja Kauppalehden sivuilla.",
     "Kannattaa käydä läpi Duunitorin rinnalla, sillä kaikki ilmoitukset eivät ole kummassakin."),
    ("🏫 Kuntarekry", "kuntarekry.fi",
     "Kuntien, kaupunkien, hyvinvointialueiden ja oppilaitosten työpaikat ja sijaisuudet.",
     "Hyvä esimerkiksi sosiaali- ja terveysalalle, opetukseen ja varhaiskasvatukseen. Tee hakuvahti."),
    ("🇫🇮 Valtiolle.fi", "valtiolle.fi",
     "Valtionhallinnon eli ministeriöiden, virastojen ja laitosten avoimet tehtävät.",
     "Hakemus tehdään usein suoraan palvelussa, joten varaa aikaa lomakkeen täyttämiseen."),
    ("🌍 Indeed", "fi.indeed.com",
     "Kansainvälinen hakukone, joka kerää ilmoituksia eri sivustoilta ja yritysten urasivuilta.",
     "Löydät täältä joskus paikkoja, joita ei ole muissa palveluissa."),
    ("🤝 Henkilöstöpalvelut", "esim. Barona, Academic Work, StaffPoint, Adecco",
     "Rekrytointi- ja henkilöstöpalveluyritykset hakevat työntekijöitä asiakasyrityksilleen, myös keikka- ja määräaikaisiin töihin.",
     "Rekisteröidy ja jätä avoin hakemus. Vuokratyö on monelle reitti vakituiseen työpaikkaan."),
]

JOBS_PROFILES_INTRO = "Sinun ei tarvitse etsiä kaikkea itse. Kun teet profiilin näihin palveluihin, ne ehdottavat sinulle sopivia työpaikkoja, ja työnantajat voivat löytää sinut myös ennen kuin paikasta on edes ilmoitettu."

JOBS_PROFILES = [
    ("🔎 Duunitorin profiili",
     """
1. **Luo tili** osoitteessa duunitori.fi.
2. **Täytä profiili:** osaamisesi, työkokemuksesi ja millaista työtä toivot. Voit myös ladata ansioluettelosi.
3. **Katso sinulle valitut työpaikat.** Duunitori näyttää profiilissasi tietojesi perusteella sopivia paikkoja.
4. **Ota sähköposti-ilmoitukset käyttöön,** niin uudet sopivat paikat tulevat suoraan sähköpostiisi.

**Vinkki:** tallenna lisäksi Duunivahti hakusanoilla, joita käytät usein, esimerkiksi ammattinimikkeellä ja paikkakunnalla.
"""),
    ("🏛️ Työmarkkinatorin työnhakuprofiili",
     """
Työnhakuprofiili on kuin sähköinen osaamisprofiili ja avoin hakemus samassa. Löydät sen kirjautumalla Työmarkkinatorille ja avaamalla **Oma työpolku** -osion.

1. **Täytä kolme osiota:** Tiedot ja taidot, Esittely sekä Työkokemus ja koulutus. Mitä tarkemmin kuvaat osaamistasi, sitä parempia ehdotuksia saat.
2. **Katso Suositellut työpaikat -välilehti.** Ehdotuksia tulee jo muutaman tiedon perusteella.
3. **Julkaise profiili.** Rekisteröityneet työnantajat ja henkilöstöpalveluyritykset voivat silloin ottaa sinuun yhteyttä palvelun kautta. Saat ilmoituksen sähköpostiisi, mutta osoitteesi ei näy heille.

**Hyvä tietää:** profiili on nimetön, ellet itse lisää siihen tunnistettavia tietoja. Halutessasi voit liittää siihen ansioluettelosi tai LinkedIn-profiilisi. Syyskuusta 2026 alkaen profiilin julkaiseminen on pääsääntöisesti pakollista työllisyyspalvelujen työnhakija-asiakkaille. Pelkkä profiili ei kuitenkaan aloita työnhakua, vaan työnhakijaksi ilmoittaudutaan Asiointi-osiossa.
"""),
    ("🇪🇺 EURES: sama profiili Eurooppaan",
     """
EURES on Euroopan unionin työnvälitysportaali, jossa on työpaikkoja ja työnhakijoita yli 30 maasta.

1. **Vie profiilisi EURESiin suoraan Työmarkkinatorilta.** Painike löytyy työnhakuprofiilin sivun alaosasta.
2. **Saat ehdotuksia** sopivista työpaikoista myös Suomen ulkopuolelta.
3. **Työnantajat muista maista** voivat löytää sinut.

**Vinkki:** EURES-sivuilta löydät myös tietoa elämisestä ja työskentelystä toisessa EU-maassa. Kun haet ulkomaille, tee ansioluettelosta englanninkielinen versio.
"""),
]

JOBS_HIDDEN = """
Kaikista työpaikoista ei koskaan julkaista ilmoitusta. Nämä niin sanotut piilotyöpaikat täytetään usein suosituksen, verkostojen tai avoimen hakemuksen kautta. Näin pääset niihin käsiksi:

- **Kerro avoimesti, että etsit työtä.** Tuttavat, entiset kollegat ja opiskelukaverit voivat vinkata paikasta, josta ei ole vielä ilmoitettu.
- **Tee lista yrityksistä,** joissa haluaisit työskennellä, ja seuraa niiden urasivuja ja LinkedIn-sivuja.
- **Lähetä avoin hakemus.** Kerro lyhyesti, mitä osaat ja miten voisit auttaa juuri tätä yritystä.
- **Käy rekrytointitapahtumissa ja messuilla.** Kasvokkain tavattu hakija jää paremmin mieleen.
- **Pidä profiilisi julkaistuna** Työmarkkinatorilla ja LinkedInissä, jotta rekrytoijat löytävät sinut.
"""

JOBS_ROUTINE = """
- **Tee hakuvahdit** 2–3 palveluun, niin sinun ei tarvitse tarkistaa kaikkea joka päivä.
- **Käytä useita hakusanoja.** Sama työ voi kulkea monella nimellä, esimerkiksi asiakaspalvelija, asiakasneuvoja ja asiakaspalvelukoordinaattori.
- **Hae nopeasti.** Moni ilmoitus suljetaan heti, kun sopiva hakija löytyy, joten älä jätä hakemusta viime päivään.
- **Kirjaa jokainen hakemus** Hakemusten seuranta -välilehden taulukkoon.
"""

JOBS_PROMPTS = [
    ("Löydä oikeat hakusanat",
     "Tekoäly ehdottaa ammattinimikkeitä ja hakusanoja, joilla löydät enemmän sinulle sopivia ilmoituksia.",
     """Olet kokenut urakonsultti, joka tuntee Suomen työmarkkinat. Etsin töitä ja haluan löytää kaikki minulle sopivat ilmoitukset.

1. Kysy minulta ensin 4–5 kysymystä: koulutuksestani, kokemuksestani, millaista työtä haluan ja millä paikkakunnalla. Odota vastauksiani.
2. Ehdota sitten 10–15 ammattinimikettä ja hakusanaa suomeksi ja englanniksi, joilla minun kannattaa hakea.
3. Kerro, mitkä niistä sopivat hakuvahdeiksi Duunitorille, Työmarkkinatorille ja LinkedIniin.
4. Ehdota lopuksi 2–3 lähialaa tai tehtävää, joita en ehkä ole tullut ajatelleeksi.

Vastaa suomeksi ja sinutellen."""),
    ("Kirjoita esittely työnhakuprofiiliin",
     "Tekoäly kirjoittaa lyhyen esittelytekstin Työmarkkinatorin tai Duunitorin profiiliin ansioluettelosi perusteella.",
     """Kirjoita minulle esittelyteksti työnhakuprofiiliin (esimerkiksi Työmarkkinatori tai Duunitori). Pituus 500–800 merkkiä.

- Kerro, mitä osaan, millaista kokemusta minulla on ja millaista työtä etsin.
- Käytä alan avainsanoja, joilla työnantajat ja palvelun haku löytävät minut.
- Älä mainitse nimeäni, yhteystietojani tai yritysten nimiä, jotta profiili pysyy nimettömänä.
- Sävy on ammattimainen mutta lämmin.

Älä keksi mitään, mitä ansioluettelossani ei ole. Jos tietoa puuttuu, kysy minulta.

Ansioluetteloni:
[Liitä ansioluettelosi tähän]"""),
]
