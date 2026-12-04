"""Sources and shared link lists for the USA pages (groups 3 and 4). Every URL here was opened on 13-14 Azar 1405."""
from lib import *

# USA, national
PEW = "https://www.pewresearch.org/short-reads/2026/03/05/7-facts-about-iranian-americans/"
CHAPMAN = "https://blogs.chapman.edu/wp-content/uploads/sites/56/2026/04/The-Evolution-of-the-Iranian-American-Community.pdf"
L988 = "https://988lifeline.org/faq/calling-the-988-lifeline/faq-is-the-988-lifeline-available-in-other-languages-for-non-english-speakers/"
USCIS_60 = "https://content.govdelivery.com/accounts/USDHSCIS/bulletins/33e5356"
NIAC_BAN = "https://niacouncil.org/faq-president-trumps-2025-travel-ban/"
UW_BAN = "https://iss.washington.edu/presidential-proclamation-expanding-u-s-entry-restrictions/"
PAAIA_VISA = "https://www.paaia.org/CMS/visa-regulations-for-iranian-students-overview-analysis"
WASHU_BAN = "https://oiss.washu.edu/travel-restrictions/"

# Los Angeles
LA_LANG = "https://dmh.lacounty.gov/language-access-plan/"
LA_HELP = "https://dmh.lacounty.gov/get-help-now/"

# Orange County
OC_POP = "https://www.neilsberg.com/insights/lists/iranian-population-in-orange-county-ca-by-city/"
OC_LINKS = "https://www.ochealthinfo.com/contact-us"
OC_LINKS_LANG = "https://www.fullertonsd.org//cms/lib/CA50010905/Centricity/Domain/189/WhatisOCLinksEnglish112020.pdf"
OC_FARSI = "https://www.ochealthinfo.com/sites/healthcare/files/2026-02/CHS_Resource_Directory_FARSI.pdf"

# San Diego
SD_ACL = "https://www.sandiegocounty.gov/content/sdc/hhsa/programs/bhs/ACL.html"
SD_CRISIS = "https://www.sandiegocounty.gov/content/sdc/bhs/crisis_services.html"

# Bay Area
SF_ACCESS = "https://sfdph.org/dph/comupg/oservices/mentalhlth/cbhs"
SF_HELP = "https://www.sf.gov/information/get-help-mental-health-or-substance-use"
SCC_BH = "https://bhsd.santaclaracounty.gov/node/1476"

# Seattle
SEA_CLOUD = "https://www.redfin.com/blog/cloudiest-cities-in-the-us/"
SEA_FREEZE = "https://en.wikipedia.org/wiki/Seattle_Freeze"
PEMCO = "https://prnewswire.com/news-releases/its-true-getting-to-know-people-in-the-northwest-isnt-easy-for-everyone-300834053.html"
KC_CRISIS = "https://kingcounty.gov/en/dept/dchs/human-social-services/behavioral-health-recovery/crisis-services"
CRISIS_CONN = "https://crisisconnections.org/?p=282"
WA_WARM = "https://www.uwb.edu/well-being/counseling/resources/crisis-and-hospitalization-resources/"

# Houston
HARRIS = "https://theharriscenter.org/contact"
TX_UNINS = "https://www.tpr.org/news/2026-11-05/almost-5-2-million-texans-lack-health-insurance-advocates-say-problem-is-bigger-than-new-data-shows"
BERYL = "https://www.pbs.org/newshour/nation/as-houston-swelters-power-company-faces-pressure-to-restore-service-three-days-after-beryl"

US_FA = [("/cities/los-angeles/", "لس‌آنجلس"), ("/cities/orange-county/", "اورنج کانتی و ارواین"), ("/cities/san-diego/", "سن‌دیگو"),
         ("/cities/san-francisco/", "سان‌فرانسیسکو"), ("/cities/seattle/", "سیاتل"), ("/cities/houston/", "هیوستون"),
         ("/cities/dallas/", "دالاس"), ("/cities/chicago/", "شیکاگو"), ("/cities/boston/", "بوستون"), ("/cities/atlanta/", "آتلانتا"),
         ("/cities/washington-dc/", "واشنگتن دی‌سی"), ("/cities/new-york/", "نیویورک")]
US_EN = [("/en/cities/los-angeles/", "Los Angeles"), ("/en/cities/orange-county/", "Orange County"), ("/en/cities/san-diego/", "San Diego"),
         ("/en/cities/san-francisco/", "San Francisco"), ("/en/cities/seattle/", "Seattle"), ("/en/cities/houston/", "Houston"),
         ("/en/cities/dallas/", "Dallas"), ("/en/cities/chicago/", "Chicago"), ("/en/cities/boston/", "Boston"), ("/en/cities/atlanta/", "Atlanta"),
         ("/en/cities/washington-dc/", "Washington DC"), ("/en/cities/new-york/", "New York")]


def us_others(skip, lang="fa"):
    items = US_FA if lang == "fa" else US_EN
    links = [x for x in items if skip not in x[0]]
    if lang == "fa":
        links += [("/countries/usa/", "روانشناس ایرانی در آمریکا"), ("/cities/", "همه‌ی شهرها و کشورها")]
        return others("شهرهای دیگر آمریکا", links)
    links += [("/en/countries/usa/", "Farsi-speaking therapists in the US"), ("/en/cities/", "All cities and countries")]
    return others("More in the US", links)


def ours_card(h3, paras, source, lang="fa", label=None):
    lab = label or ("رزرو گفت‌وگوی رایگان ۲۰ دقیقه‌ای" if lang == "fa" else "Book the free 20-minute conversation")
    return card(h3, paras, icon="i-video", ours=True, lang=lang,
                extra='<div style="margin-top:.9rem">' + booking(lab, source, kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>')
