"""Sources and shared link lists for group 8 (Turkey, UAE, Armenia). Every URL here was opened on 14 Azar 1405.
The 2026 war is not mentioned (same as earlier groups); asylum topics are left out."""
import json, os
from lib import *

# blog titles straight from the site's own article list, so link text always matches the live post
_ART = json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "site", "articles.json"), encoding="utf-8"))
_T = {(a["slug"], a["lang"]): a["title"] for a in _ART}


def blog(slug, lang="fa"):
    """(url, title) of a published post"""
    return (f"/blog/{slug}/" if lang == "fa" else f"/en/blog/{slug}/", _T[(slug, lang)])


# ---------------- Turkey
TR_PERMITS = "https://www.yenibakishaber.com/yabancilarin-en-cok-yasadigi-iller-belli-oldu-izmir-kacinci-sirada"   # Göç İdaresi, 12 Nov 2026
TR_AP_2026 = "https://www.arabnews.com/node/2640860/amp"   # AP, 22 Apr 2026: TÜİK ~100,000 Iranians in 2025; short-term permits renewed for years
TR_HOMES = "https://www.cnnturk.com/ekonomi/yabanciya-konut-satisinda-son-9-yilin-dususu-2025-rakamlari-aciklandi-2387891"   # TÜİK 2025
TR_VISITORS = "https://www.alomaliye.com/2026/01/30/2025-yilinda-ulkemize-gelen-yerli-yabanci-ziyaretci-istatistikleri/"   # Culture and Tourism Ministry 2025
TR_STUDENTS = "https://www.ekonomigazetesi.com/ekonomi/336-bin-yabanci-uyruklu-ogrenci-3-milyar-dolar-doviz-birakti-47826"   # YÖK
TR_CLOSED = "https://canaydin.av.tr/can-foreigners-with-a-residence-permit-move-from-one-closed-neighborhood-to-another-and-still-renew-their-permit-in-turkey/"
TR_REUNION = "https://www.newarab.com/news/iran-pushes-apolitical-citizens-self-exile"
IST_QUAKE = "https://nsnews.com/weather-news/istanbul-residents-spend-the-night-outdoors-after-a-strong-earthquake-and-aftershocks-10563528"   # AP, 24 Apr 2025
TR_ALO183 = "https://www.aile.gov.tr/alo-183/alo183pages/hakkinda/"
TR_YIMER = "https://www.ntv.com.tr/turkiye/yimer-15-binden-fazla-kisinin-kurtarilmasini-sagladi-1738151"   # Aug 2026: 5 languages incl. Farsi
TR_YIMER_FA = "https://help.unhcr.org/turkey/fa/%D8%A7%D8%B7%D9%84%D8%A7%D8%B9%D8%A7%D8%AA-%D9%88-%D9%85%D9%86%D8%A7%D8%A8%D8%B9-%D8%AF%D8%B1-%D9%85%D9%88%D8%B1%D8%AF-%D8%AD%D9%81%D8%A7%D8%B8%D8%AA-%D8%AF%D8%B1-%D8%A8%D8%B1%D8%A7%D8%A8%D8%B1-%D8%AE/%DA%AF%D8%B2%D8%A7%D8%B1%D8%B4-%D9%88-%D9%86%D8%AD%D9%88%D9%87-%DB%8C-%D8%AF%D8%B1%D8%AE%D9%88%D8%A7%D8%B3%D8%AA-%DA%A9%D9%85%DA%A9"
TR_LINES = "https://www.therapyroute.com/article/suicide-hotlines-and-crisis-lines-in-turkey-by-therapyroute"
ANK_CANADA = "https://www.canada.ca/en/immigration-refugees-citizenship/news/notices/closure-visa-office-tehran.html"
ANK_US = "https://travel.state.gov/en/newsroom/visas/2025/adjudicating-iv-applicants-in-their-country-of-residence.html"
ANK_ABB = "https://bianet.org/haber/ankara-municipality-offers-free-psychological-counseling-during-pandemic-243572"
ANK_ABB_2026 = "https://www.yeniankara.com.tr/kalecik/kalecik-belediyesinden-ucretsiz-psikolojik-danismanlik-hizmeti-basliyor-120561"
ANK_METU = "https://open.metu.edu.tr/bitstream/handle/11511/45442/index.pdf"

# ---------------- UAE
AE_IMR = "https://eprints.whiterose.ac.uk/id/eprint/147988/1/Persian%20Pride%20and%20Prejudice%20-%20International%20Migration%20Review%20-%20James%20Worrall%20and%20Alam%20Saleh.pdf"
AE_GN_800K = "https://gulfnews.com/amp/story/uae%2Fthousands-of-iranian-expats-join-mega-dubai-celebration-of-uaeiran-friendship-1.500268337"
AE_MOFA = "https://www.mofa.gov.ae/en/mediahub/news/2026/4/2/uae-iran"
AE_LAW_2023 = "https://www.wam.ae/en/article/aq8dqhz-uae-government-issues-federal-decree-mental"
AE_SUICIDE = "https://uaelegislation.gov.ae/en/news/uae-government-issues-a-federal-decree-law-amending-certain-provisions-of-the-crimes-and-penalties-law"
AE_SUICIDE_GN = "https://gulfnews.com/uae/uae-decriminalises-attempted-suicide-under-new-law-1.500703379"
AE_INSURANCE = "https://gulfnews.com/living-in-uae/health/uae-workers-a-guide-to-the-new-basic-health-insurance-benefits-and-exclusions-1.500009947"
AE_MOHRE = "https://mohre.gov.ae/en/media-center/awareness-and-guidance/health-insurance-scheme.aspx"
AE_HOPE = "https://www.emirates247.com/uae-guide/uae-mental-health-helplines-2026-numbers-to-call-in-dubai-abu-dhabi-and-across-the-emirates/6178"
AE_EMERGENCY = "https://www.therapyroute.com/article/suicide-hotlines-and-crisis-lines-in-united-arab-emirates-by-therapyroute"
AE_GRACE = "https://gulfnews.com/amp/story/living-in-uae%2Fvisa-immigration%2Fhow-to-check-your-grace-period-after-uae-residence-visa-cancellation-1.1712320106389"
AE_GRACE_INS = "https://gulfnews.com/living-in-uae/visa-immigration/uae-visa-cancellation-health-insurance-grace-period-1.500682203"
DXB_ITMAEN = "https://mediaoffice.ae/en/news/2026/march/13-03/dubai-health"
DXB_ITMAEN_HOURS = "https://www.gov.uk/guidance/mental-health-support-for-british-nationals-in-united-arab-emirates"
DXB_EBP = "https://www.khaleejtimes.com/life-and-living/mental-health-ayurveda-and-homeopathy-now-part-of-basic-insurance-plan-says-dha"
DXB_BASTAKIYA = "https://www.lonelyplanet.com/points-of-interest/al-fahidi-historical-neighbourhood/1307135"
AUH_SAKINA = "https://www.doh.gov.ae/en/news/doh-activates-247-mental-health-support-hotline-800-sakina-(725462)"
AUH_ESTIJABA = "https://gulfnews.com/lifestyle/you-do-not-have-to-cope-alone-10-free-uae-mental-health-services-1.500462890"
AUH_US = "https://travel.state.gov/content/travel/en/us-visas/Supplements/Supplements_by_Post/ABD-Abu-Dhabi.html"
US_BAN = "https://niacouncil.org/faq-president-trumps-2025-travel-ban/"   # same source as the USA country page

# ---------------- Armenia
AM_PERMITS = "https://armenpress.am/en/article/1258820"   # Migration and Citizenship Service, H1 2026
AM_VISAFREE = "https://www.arlis.am/en/acts/109433/download/act"
AM_DIGITAL = "https://www.agos.com.tr/tr/haber/digital-exiles-from-iran-to-armenia-39926"
AM_YSMU = "https://ysmu.am/en/?p=181214"
AM_YSMU_IRAN = "https://armenpress.am/en/article/1081491"
AM_HOTLINE = "https://www.yerevan.am/en/news/erewani-k-aghak-apetarane-hogekan-arhoghjowt-yan-irazekman-nakhadzerhnowt-yown-hk-i-het-miasin-iraka/"
AM_HOTLINE_NATIONAL = "https://www.yerevan.am/en/social-welfare/"
AM_112 = "https://armenpress.am/en/article/1239641/amp"
AM_LINES = "https://www.therapyroute.com/article/suicide-hotlines-and-crisis-lines-in-armenia-by-therapyroute"
YRV_US = "https://travel.state.gov/content/travel/en/us-visas/Supplements/Supplements_by_Post/YRV-Yerevan.html"

EN_THERAPISTS = "Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English. Mention it when you book."

# ---------------- link lists
NEAR_FA = {
    "tr": [("/cities/istanbul/", "استانبول"), ("/cities/ankara/", "آنکارا"), ("/countries/turkey/", "روانشناس ایرانی در ترکیه")],
    "ae": [("/cities/dubai/", "دبی"), ("/cities/abu-dhabi/", "ابوظبی"), ("/countries/uae/", "روانشناس ایرانی در امارات")],
    "am": [("/cities/yerevan/", "ایروان"), ("/countries/armenia/", "روانشناس ایرانی در ارمنستان")],
}
NEAR_EN = {
    "tr": [("/en/cities/istanbul/", "Istanbul"), ("/en/cities/ankara/", "Ankara"), ("/en/countries/turkey/", "Farsi-speaking therapists in Turkey")],
    "ae": [("/en/cities/dubai/", "Dubai"), ("/en/cities/abu-dhabi/", "Abu Dhabi"), ("/en/countries/uae/", "Farsi-speaking therapists in the UAE")],
    "am": [("/en/cities/yerevan/", "Yerevan"), ("/en/countries/armenia/", "Farsi-speaking therapists in Armenia")],
}


def near(skip, groups, label, lang="fa"):
    """links to the other pages of the same country plus neighbours; skip = the page's own path fragment"""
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
