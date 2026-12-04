"""Sources and shared link lists for the Canada and New Zealand pages (group 2). Every URL here was opened on 13 Azar 1405."""
from lib import *

# Canada, federal
CA988 = "https://www.canada.ca/en/public-health/news/2023/11/government-of-canada-launches-three-digit-suicide-crisis-helpline.html"
CRTC988 = "https://crtc.gc.ca/eng/phone/988.htm"
STATCAN_TOP10 = "https://www150.statcan.gc.ca/n1/pub/12-581-x/2022001/sec2-eng.htm"
STATCAN_INFO_FR = "https://www150.statcan.gc.ca/n1/daily-quotidien/221026/g-a005-fra.htm"
WIKI_IRCAN = "https://en.wikipedia.org/wiki/Iranian_Canadians"
CANENC = "https://thecanadianencyclopedia.ca/en/article/iranians"

# Ontario
YORK = "https://www.york.ca/media/109206/download"
OSP = "https://www.ontariohealth.ca/getting-health-care/mental-health-addictions/depression-anxiety-ontario-structured-psychotherapy"
OSP_SELF = "https://ontariohealth.ca/about-us/our-work/our-stories/better-access-better-mental-health-care-for-all"
ON_MH = "https://www.ontario.ca/page/mental-health-services"
CONNEX = "https://www.connexontario.ca/"
ON_FIND = "https://ontario.ca/mentalhealth"
ROYAL_OSP = "https://www.theroyal.ca/osp"
CC_UOTTAWA = "https://www.uottawa.ca/campus-life/health-wellness/community-resources"
CC_CARLETON = "https://students.carleton.ca/?p=40043"
OTT_GUIDE = "https://www.ottawapolice.ca/Guiding-Coucil-Resource-Guide_Final-EN.pdf"
CBC_OTT = "https://amp.cbc.ca/news/canada/ottawa/ottawa-census-2021-population-black-arab-bipoc-1.6630200"

# British Columbia
BC_DST = "https://news.gov.bc.ca/releases/2026AG0013-000209"
MSP_WAIT = "https://www2.gov.bc.ca/gov/content/health/health-drug-coverage/msp/bc-residents/eligibility-and-enrolment/how-to-enrol/coverage-wait-period"
HERE2TALK = "https://www.healthlinkbc.ca/find-care/find-health-services/program/here2talk-0"
BC_LINES = "https://helpstartshere.gov.bc.ca/mental-health/seeking-help"
BC_CRISIS = "https://helpstartshere.gov.bc.ca/node/211/modal"
NSNEWS = "https://nsnews.com/local-news/census-immigration-data-north-vancouver-west-vancouver-6082004"

# Alberta
AB_TIME = "https://www.alberta.ca/albertas-new-time-system-abt"
AB_MIG = "https://amp.cbc.ca/news/canada/calgary/alberta-population-records-2023-to-2024-data-1.7157110"
AB_HELP = "https://www.alberta.ca/system/files/mha-addiction-and-mental-health-support-and-resources.pdf"
CALGARY_MH = "https://www.calgary.ca/social-services/mental-health/resources.html"
EDM_CMHA = "https://edmonton.cmha.ca/wp-content/uploads/2024/10/2024-11-211-Resource-List-Mental-Health.pdf"
AHS_ACCESS = "https://www.albertahealthservices.ca/news/releases/2019/Page15106.aspx"
AB_SUN = "https://dailyhive.com/calgary/alberta-time-changes"
UALBERTA = "https://www.ualberta.ca/en/current-students/need-help-now.html"

# Quebec
BILL96 = "https://www.cbc.ca/lite/story/1.6864428"
BILL96_CTV = "https://montreal.ctvnews.ca/5-changes-in-quebec-s-bill-96-that-come-into-effect-june-1-1.6419788"
RAMQ_WAIT = "https://www.ramq.gouv.qc.ca/fr/professionnels/medecin-specialiste/facturation/facturation-delai-carence"
PQPTM = "https://www.quebec.ca/en/health/mental-health/finding-help-and-support-for-mental-health/stepped-mental-health-care-services"
INFOSOCIAL = "https://www.quebec.ca/en/health/finding-a-resource/info-social-811/"
QC_MH = "https://quebec.ca/en/health/mental-health"

# New Zealand
NZ_ETH = "https://figure.nz/chart/qVkZ2Sp0WB9oTHXK"
NZ_BORN = "https://figure.nz/chart/XPkPMtB8iOyYNwuV"
NZ_AC = "https://www.tewhatuora.govt.nz/for-the-health-sector/mental-health-and-addiction/primary-and-community-wellbeing/integrated-primary-mental-health-and-addiction-service"
NZ_ACCESS = "https://mentalhealth.org.nz/help/accessing-mental-health-services"
NZ_1737 = "https://www.1737.org.nz/how-1737-works"
NZ_LINES = "https://mentalhealth.org.nz/helplines"
NZ_AEWV = "https://www.immigration.govt.nz/aewv"

CA_FA = [("/cities/toronto/", "تورنتو"), ("/cities/vancouver/", "ونکوور"), ("/cities/montreal/", "مونترال"),
         ("/cities/ottawa/", "اتاوا"), ("/cities/calgary/", "کلگری"), ("/cities/edmonton/", "ادمونتون")]
CA_EN = [("/en/cities/toronto/", "Toronto"), ("/en/cities/vancouver/", "Vancouver"), ("/en/cities/montreal/", "Montreal"),
         ("/en/cities/ottawa/", "Ottawa"), ("/en/cities/calgary/", "Calgary"), ("/en/cities/edmonton/", "Edmonton")]


def ca_others(skip, lang="fa"):
    items = CA_FA if lang == "fa" else CA_EN
    links = [x for x in items if skip not in x[0]]
    if lang == "fa":
        links += [("/countries/canada/", "روانشناس ایرانی در کانادا"), ("/cities/", "همه‌ی شهرها و کشورها")]
        return others("شهرهای دیگر کانادا", links)
    links += [("/en/countries/canada/", "Farsi-speaking therapists in Canada"), ("/en/cities/", "All cities and countries")]
    return others("More in Canada", links)


def ours_card(h3, paras, source, lang="fa", label=None):
    lab = label or ("رزرو گفت‌وگوی رایگان ۲۰ دقیقه‌ای" if lang == "fa" else "Book the free 20-minute conversation")
    return card(h3, paras, icon="i-video", ours=True, lang=lang,
                extra='<div style="margin-top:.9rem">' + booking(lab, source, kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>')
