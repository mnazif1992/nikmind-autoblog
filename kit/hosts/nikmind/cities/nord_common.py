"""Sources and shared link lists for group 7 (Sweden, Norway, Denmark). Every URL here was opened on 14 Azar 1405.
Population figures come straight from the statistics offices' own APIs (SCB, SSB, DST), so the links return the exact rows used."""
from lib import *

# ---------------- Sweden
# SCB, Iran-born population 31 Dec 2025 (TAB6646): Sweden, Stockholm county, Stockholm, Gothenburg, Malmö, Uppsala, Skåne, Västra Götaland
SCB_2025 = ("https://api.scb.se/ov0104/v2beta/api/v2/tables/TAB6646/data?lang=sv&outputFormat=csv"
            "&valueCodes%5BRegion%5D=00,01,0180,1480,1280,0380,12,14&valueCodes%5BFodelseregion%5D=IR"
            "&valueCodes%5BKon%5D=*&valueCodes%5BContentsCode%5D=0000086S&valueCodes%5BTid%5D=2025")
# same table: Lund, Helsingborg, Kungsbacka, Solna, Järfälla, Huddinge, Botkyrka, Sollentuna
SCB_2025_SUB = ("https://api.scb.se/ov0104/v2beta/api/v2/tables/TAB6646/data?lang=sv&outputFormat=csv"
                "&valueCodes%5BRegion%5D=1281,1283,1401,0184,0123,0126,0127,0163&valueCodes%5BFodelseregion%5D=IR"
                "&valueCodes%5BKon%5D=*&valueCodes%5BContentsCode%5D=0000086S&valueCodes%5BTid%5D=2025")
# SCB TAB6030, years 2000 and 2014
SCB_2000 = ("https://api.scb.se/ov0104/v2beta/api/v2/tables/TAB6030/data?lang=sv&outputFormat=csv"
            "&valueCodes%5BRegion%5D=0180,1480,1280,01,14,12&valueCodes%5BFodelseregion%5D=IR"
            "&valueCodes%5BKon%5D=*&valueCodes%5BContentsCode%5D=000003WN&valueCodes%5BTid%5D=2000,2014")

SE_CITIZEN = "https://www.migrationsverket.se/nyheter/2026-05-06-nya-regler-for-svenskt-medborgarskap-fran-6-juni-2026.html"
SE_CITIZEN_TEST = "https://www.riksdagen.se/en/news/articles/2026/apr/29/more-stringent-requirements-for-swedish_cmsda89d1d5-5403-402f-9a7c-61b4ed37538den/"
SE_FAMILY = "https://www.riksdagen.se/en/news/articles/2026/aug/13/stricter-conditions-for-family-member-immigration_cms6d2d6ad2-0408-4d5f-92f4-222ee3afee3fen/"
SE_WORK_2026 = "https://www.migrationsverket.se/nyheter/2026-04-17-nya-regler-for-arbetstillstand-fran-1-juni-2026.html"
SE_WORK_RENEW = "https://www.migrationsverket.se/Privatpersoner/Arbeta-i-Sverige/Anstalld/Krav-for-arbetstillstand/Forsorjningskrav-for-arbetstillstand.html"
SE_VARDGARANTI = "https://socialstyrelsen.se/statistik-och-data/statistik/alla-statistikamnen/lagesbild-och-statistik-tillganglighet-vantetider-och-vardgaranti-i-halso-och-sjukvard/"
SE_WAIT_VF = "https://via.tt.se/files/2006808/3906464/173211/sv"
SE_MIND = "https://mind.se/en/are-you-experiencing-suicidal-thoughts/"
SE_LINES = "https://ki.se/nasp/information-och-stod/hjalplinjer-och-stod"
SE_LINES_EN = "https://help.unhcr.org/sweden/where-to-find-help-in-sweden/helpline-services/"

# Stockholm
STH_PERSIKAN = "https://sverigesradio.se/artikel/4347999"
STH_PERSIKAN_2023 = ("https://ssan.stockholm.se/anonym/webdokument/Delade%20dokument/V%C3%A5rd-%20och%20omsorgsboende/"
                     "Uppf%C3%B6ljningsrapporter%202023/Uppf%C3%B6ljningsrapport%20%20Kavat%20V%C3%A5rd%20Persikan-Bejtona%20%202023.pdf")
SE_DEMENTIA = "https://link.springer.com/10.1007/s10823-023-09490-6"
STH_INTERNETPSYK = "https://www.1177.se/hitta-vard/kontaktkort/Internetpsykiatri-Psykiatri-Sydvast/"
STH_KBT = "https://www.1177.se/Stockholm/om-1177-vardguiden/e-tjanster-pa-1177-vardguiden/det-har-kan-du-gora-nar-du-loggat-in/stod-och-behandling-pa-natet/kbt-pa-natet/"
STH_AKUT = "https://www.1177.se/Stockholm/hitta-vard/kontaktkort/Psykiatrisk-akutmottagning/"

# Gothenburg
VOLVO_PR = "https://www.volvocars.com/se/media/press-releases/B5C8124D9D4C3A55/"
VOLVO_HQ = "https://mb.cision.com/Main/23617/4192532/3559029.pdf"
GBG_AKUT = "https://www.1177.se/Vastra-Gotaland/hitta-vard/kontaktkort/Psykiatrisk-akutmottagning-Ostra-Goteborg/"
GBG_LINES = ("https://www4.goteborg.se/prod\\Funktionsstod\\LIS\\Verksamhetshandbok\\Verksamh.nsf/vyHandBok/"
             "0192650A4EDF4488C1258C4400448793/$File/C12585EC0031D710WEBVDRV38C.docx")

# Malmö
ORESUND_2026 = "https://utveckling.skane.se/siteassets/publikationer/2026-rapport-oresundspendling.pdf"
SE_BORDER = "https://regeringen.se/pressmeddelanden/2026/05/fortsatt-behov-av-granskontroll-vid-inre-grans/"
SE_BORDER_10Y = "https://data.riksdagen.se/fil/5B10BE29-050F-4BB1-A4A2-FFCE68B54C71"
MMO_AKUT = "https://www.1177.se/Skane/hitta-vard/kontaktkort/Akutmottagning-vuxenpsykiatri-Malmo/"
MMO_BUP = "https://www.1177.se/Skane/hitta-vard/kontaktkort/Akutmottagning-Barn-och-ungdomspsykiatri-Malmo/"

# ---------------- Norway
SSB_IRAN = ("https://data.ssb.no/api/pxwebapi/v2/tables/09817/data?lang=en&outputFormat=csv"
            "&valueCodes%5BRegion%5D=0,0301&valueCodes%5BInnvandrKat%5D=B,C&valueCodes%5BLandbakgrunn%5D=456"
            "&valueCodes%5BContentsCode%5D=Personer1&valueCodes%5BTid%5D=2016,2026")
SSB_CITIES = ("https://data.ssb.no/api/pxwebapi/v2/tables/09817/data?lang=en&outputFormat=csv"
              "&valueCodes%5BRegion%5D=4601,1103,3201,5001,3203&valueCodes%5BInnvandrKat%5D=B&valueCodes%5BLandbakgrunn%5D=456"
              "&valueCodes%5BContentsCode%5D=Personer1&valueCodes%5BTid%5D=2026")
SSB_EDU = ("https://www.ssb.no/arbeid-og-lonn/sysselsetting/artikler/nesten-8-av-10-av-norskfodte-med-innvandrerforeldre-er-sysselsatt/"
           "tabell-1.norskfodte-med-innvandrerforeldre-25-39-ar-etter-utdanningsniva-og-utvalgte-land.prosent.4.kvartal-2023")
NO_WAIT = "https://www.fhi.no/nyheter/2026/ventetider-og-aktivitet-i-spesialisthelsetjenesten-i-2025/"
NO_WAIT_2026 = "https://www.fhi.no/nyheter/2026/aktivitet-og-ventetid-i-spesialisthelsetjenesten-ved-utgangen-av-august-2026/"
NO_HELP = "https://www.helsenorge.no/en/psykisk-helse/help-if-you-are-struggling-with-mental-health/"
OSLO_RPH = "https://www.oslo.kommune.no/helse-og-omsorg/helsetjenester/psykisk-helsehjelp/rask-psykisk-helsehjelp/rask-psykisk-helsehjelp-bydel-gamle-oslo/"
OSLO_HELP = "https://www.oslo.kommune.no/helse-og-omsorg/helsetjenester/psykisk-helsehjelp/trenger-du-noen-a-snakke-med/"
OSLO_SUICIDE = "https://www.oslo.kommune.no/helse-og-omsorg/psykisk-helsehjelp/selvmordstanker-og-selvmord/"

# ---------------- Denmark
DST_IRAN = ("https://api.statbank.dk/v1/data/FOLK1C/CSV?lang=en&OMR%C3%85DE=000,084,101,147&HERKOMST=4,3&IELAND=5438&Tid=2026K4")
DST_2021 = ("https://api.statbank.dk/v1/data/FOLK1C/CSV?lang=en&OMR%C3%85DE=000,101&HERKOMST=4&IELAND=5438&Tid=2016K4,2021K4")
DK_STUDY = "https://www.ft.dk/samling/20241/almdel/uui/spm/385/svar/2149655/3043066.pdf"
DK_SIRI = "https://www.nyidanmark.dk/en-GB/News-Front-Page/2026/09/SIRI---Nye-regler-for-studerende"
DK_PSY = "https://www.borger.dk/sundhed-og-sygdom/psykolog-og-psykiatri/Psykologer-og-psykiatere"
DK_1824 = "https://via.ritzau.dk/pressemeddelelse/15217374/region-midtjylland-klar-med-nyt-psykologtilbud-til-unge-voksne?lang=da"
DK_LINES = "https://www.sundhed.dk/borger/trivsel/boern-og-unge-i-fokus/akut-hjaelp/"
DK_1813 = "https://help.unhcr.org/denmark/?p=162"
CPH_AKUT = "https://www.regionh.dk/english/healthcare-services/emergency/pages/psychiatric-help.aspx"
DK_1818 = "https://via.ritzau.dk/pressemeddelelse/15093826/regioner-styrker-den-akutte-hjaelp-til-borgere-i-psykisk-krise?lang=da"

EN_THERAPISTS = "Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English. Mention it when you book."

# ---------------- link lists
NEAR_FA = {
    "se": [("/cities/stockholm/", "استکهلم"), ("/cities/gothenburg/", "گوتنبرگ"), ("/cities/malmo/", "مالمو"), ("/countries/sweden/", "روانشناس ایرانی در سوئد")],
    "no": [("/cities/oslo/", "اسلو"), ("/countries/norway/", "روانشناس ایرانی در نروژ")],
    "dk": [("/cities/copenhagen/", "کپنهاگ"), ("/countries/denmark/", "روانشناس ایرانی در دانمارک")],
}
NEAR_EN = {
    "se": [("/en/cities/stockholm/", "Stockholm"), ("/en/cities/gothenburg/", "Gothenburg"), ("/en/cities/malmo/", "Malmö"), ("/en/countries/sweden/", "Farsi-speaking therapists in Sweden")],
    "no": [("/en/cities/oslo/", "Oslo"), ("/en/countries/norway/", "Farsi-speaking therapists in Norway")],
    "dk": [("/en/cities/copenhagen/", "Copenhagen"), ("/en/countries/denmark/", "Farsi-speaking therapists in Denmark")],
}


def near(skip, groups, label, lang="fa"):
    """links to the other pages of the same country plus a few neighbours; skip = the page's own path fragment"""
    src_ = NEAR_FA if lang == "fa" else NEAR_EN
    links = []
    for g in groups:
        links += [x for x in src_[g] if skip not in x[0]]
    links.append(("/cities/", "همه‌ی شهرها و کشورها") if lang == "fa" else ("/en/cities/", "All cities and countries"))
    return others(label, links)


def ours_card(h3, paras, source, lang="fa", label=None):
    lab = label or ("رزرو گفت‌وگوی رایگان ۲۰ دقیقه‌ای" if lang == "fa" else "Book the free 20-minute conversation")
    return card(h3, paras, icon="i-video", ours=True, lang=lang,
                extra='<div style="margin-top:.9rem">' + booking(lab, source, kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>')


def steps(items, lang="fa"):
    """a short numbered list inside the page's own city-card markup: items = [(title, text)]"""
    return cards([card(t, [p], n=i + 1, lang=lang) for i, (t, p) in enumerate(items)])
