from ca_common import *

S = "صفحه کشور کانادا"


def city_links(lang):
    items = CA_FA if lang == "fa" else CA_EN
    a = "".join(f'<a href="{u}"><b>{t}</b></a>' for u, t in items)
    return f'    <div class="city-others reveal" style="margin-top:1.25rem">{a}</div>\n'


fa_sections = (
    section("city", head(
        "کانادا",
        "روانشناس ایرانی در کانادا: هر استان قاعده‌ی خودش را دارد",
        "بیمه‌ی درمانی استان‌های کانادا هزینه‌ی روانشناس خصوصی را نمی‌دهد، ولی هر استان راه رایگان خودش را دارد: OSP در انتاریو، PQPTM در کبک، خط‌های شبانه‌روزی در بریتیش کلمبیا و آلبرتا، و خط ملی ۹۸۸ در همه‌جا. "
        "نیک‌مایند راه دیگری است: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و بدون نیاز به کارت بیمه‌ی استان.",
        eyebrow_icon="i-globe")
        + prose([
            "در سرشماری ۲۰۲۱، <b>۲۱۳٬۱۶۰ نفر</b> در کانادا متولد ایران بوده‌اند و ۷۰٬۳۹۵ نفرشان از ۲۰۱۱ به بعد آمده‌اند. "
            "در پنج سال پیش از آن سرشماری، ایران نهمین کشور تولد مهاجران تازه بود (۱٫۹٪)؛ در سرشماری ۲۰۱۶ چهارم بود. "
            "یعنی جامعه‌ی ایرانی کانادا هم ریشه‌دار است و هم هنوز تازه‌وارد دارد. برای شش شهر صفحه‌ی جدا نوشته‌ایم، چون هر کدام مسئله‌ها، ساعت و خدمات خودش را دارد:"])
        + city_links("fa")
        + f'    {src([(WIKI_IRCAN, "Statistics Canada به نقل از ویکی‌پدیا"), (STATCAN_INFO_FR, "Statistics Canada، مهاجران تازه")])}\n',
        comment="COUNTRY: CANADA")
    + section("country-provinces", head(
        "استان‌به‌استان", "خلاصه‌ی راه‌های عمومی در چهار استان",
        "جزئیات بیشتر را در صفحه‌ی هر شهر آورده‌ایم. اینجا فقط آنچه پیش از شروع بهتر است بدانی.")
        + cards([
            card("انتاریو: تورنتو و اتاوا", [
                "برنامه‌ی OSP برای اضطراب و افسردگی رایگان است و بیشتر شبکه‌هایش درخواست مستقیم خودت را می‌پذیرند. "
                f"ConnexOntario شبانه‌روز راهنمایی می‌کند: {num('1-866-531-2600')}."],
                n=1, sources=[(OSP, "Ontario Health"), (CONNEX, "ConnexOntario")]),
            card("بریتیش کلمبیا: ونکوور", [
                "تازه‌واردها تا باقیِ ماه ورود و دو ماه بعد MSP ندارند. "
                f"خط ۳۱۰ سلامت روان ({num('310-6789')}) و Here2Talk برای دانشجوها رایگان و شبانه‌روزی‌اند."],
                n=2, sources=[(MSP_WAIT, "دولت بریتیش کلمبیا"), (BC_LINES, "HelpStartsHere")]),
            card("کبک: مونترال و گاتینو", [
                "بیشتر تازه‌واردها تا سه ماه RAMQ ندارند. مسیر عمومی از خط ۸۱۱ (گزینه‌ی ۲) و CLSC محله شروع می‌شود و تا روان‌درمانی رایگان می‌رسد."],
                n=3, sources=[(RAMQ_WAIT, "RAMQ"), (PQPTM, "Québec.ca، PQPTM")]),
            card("آلبرتا: کلگری و ادمونتون", [
                f"خط سلامت روان آلبرتا رایگان و شبانه‌روزی است: {num('1-877-303-2642')}. در ادمونتون Access 24/7 ({num('780-424-2424')}) درِ ورود خدمات بزرگسالان است."],
                n=4, sources=[(AB_HELP, "دولت آلبرتا"), (AHS_ACCESS, "Alberta Health Services")]),
        ])
        + cards([card("ساعت شهرها با تهران، از امسال", [
            "در ۲۰۲۶ دو استان غربی تغییر ساعت را کنار گذاشتند. ونکوور از مارس تمام سال <b>۱۰ ساعت و نیم</b> و کلگری و ادمونتون از نوامبر تمام سال <b>۹ ساعت و نیم</b> از تهران عقب‌ترند. "
            "تورنتو، اتاوا و مونترال هنوز ساعت را عوض می‌کنند: زمستان ۸ ساعت و نیم و تابستان ۷ ساعت و نیم. "
            "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران است؛ یعنی در همه‌ی شهرهای کانادا جلسه‌ها صبح و ظهرِ محلی برگزار می‌شود."],
            icon="i-clock", sources=[(BC_DST, "دولت بریتیش کلمبیا"), (AB_TIME, "دولت آلبرتا")])])
        + cards([ours_card("جلسه با نیک‌مایند از کانادا", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ برای همین بیمه‌ی استان هزینه را نمی‌دهد، "
            "ولی جلسه معمولاً از جلسه‌ی خصوصی در کانادا کمتر هزینه دارد. اگر بیمه‌ی کارفرما نامه یا گواهی جلسه بخواهد، می‌نویسیم.",
            'برای پرداخت از کانادا چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · استان‌ها")])
        + crisis("اگر در خطری",
                 f"در همه‌ی کانادا {num('911')} شماره‌ی اورژانس است و خط ملی بحران خودکشی با تماس یا پیامک به {num('988')} شبانه‌روز جواب می‌دهد. "
                 f"در کبک خط {num('1-866-277-3553')} هم هست. خط‌های محلی هر شهر را در صفحه‌ی همان شهر آورده‌ایم.")
        + f'    {src([(CRTC988, "CRTC، ۹۸۸")])}\n'
        + reading("درباره‌ی کانادا", [
            ("/blog/regret-immigration-canada/", "پشیمانی از مهاجرت به کانادا: قبل از تصمیم به برگشت به این‌ها فکر کن"),
            ("/blog/culture-shock-canada/", "شوک فرهنگی در کانادا: از ادب و تعارف تا زمستان طولانی و فرهنگ کار"),
            ("/blog/waiting-for-canadian-pr-anxiety/", "استرس انتظار اقامت دائم کانادا: وقتی زندگی منتظر یک ایمیل است"),
            ("/blog/survival-job-canada-depression/", "کار غیرتخصصی در کانادا و افت روحی"),
        ])
        + others("کشورهای دیگر", [("/countries/usa/", "آمریکا"), ("/countries/new-zealand/", "نیوزیلند"), ("/countries/australia/", "استرالیا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

fa = {
    "path": "countries/canada/index.html",
    "description": "روانشناس ایرانی در کانادا: بیمه‌ی استان‌ها، راه‌های رایگان انتاریو، کبک، بریتیش کلمبیا و آلبرتا، و جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی با نیک‌مایند. صفحه‌ی تورنتو، ونکوور، مونترال، اتاوا، کلگری و ادمونتون.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر شهر کانادا",
    "tagline": "شش شهر، سه منطقه‌ی زمانی، یک زبان.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع پزشک لازم ندارد. ساعت را با شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روانشناس بالینی، زوج‌درمانگر، درمانگر کودک و روانپزشک. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "sareh-askari", "mohammadreza-mohseni", "atefeh-mohammadi"]},
    "reviews": [0, 1, 2],
    "faq_h2": "پرسش‌های ایرانی‌های کانادا",
    "faqs": [
        {"q": "بیمه‌ی استان (OHIP، MSP، RAMQ) هزینه‌ی جلسه را می‌دهد؟",
         "a": "نه. بیمه‌ی استان‌ها هزینه‌ی درمانگر خصوصی را نمی‌دهد و درمانگرهای نیک‌مایند پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. برای بیمه‌ی کارفرما، اگر بخواهند، نامه و گواهی جلسه می‌نویسیم."},
        {"q": "از کانادا چه ساعتی جلسه برگزار می‌شود؟",
         "a": "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران است؛ در همه‌ی شهرهای کانادا این یعنی صبح و ظهر محلی. اختلاف دقیق هر شهر در صفحه‌ی همان شهر هست."},
        {"q": "هزینه را چطور از کانادا پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت دلاری، یورویی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "برای دانشجوها تخفیف دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "اگر از جلسه راضی نبودم؟",
         "a": "درمانگر را بدون هزینه عوض می‌کنیم و بازپرداخت، اگر بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از کانادا", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و از کدام شهری. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که با صبح یا ظهرِ شهرت جور است."},
}

# ---------------------------------------------------------------- English
E = "Country page Canada (EN)"
en_sections = (
    section("city", head(
        "Canada",
        "Farsi-speaking therapists in Canada: every province plays by its own rules",
        "Provincial health plans in Canada don't pay for private therapy, but each province has free routes of its own: OSP in Ontario, PQPTM in Quebec, 24/7 lines in BC and Alberta, and the national 988 line everywhere. "
        "NikMind is another option: 45-minute online sessions in Farsi, with no referral and no provincial health card needed.",
        eyebrow_icon="i-globe")
        + prose([
            "The 2021 Census counted <b>213,160 people</b> in Canada born in Iran, 70,395 of whom arrived from 2011 onward. Over the five years before that census, Iran was the ninth most common birthplace of new immigrants (1.9%), down from fourth in 2016. "
            "So the community is well rooted and still has plenty of newcomers. We've written a separate page for six cities, because each has its own pressures, clock and services:"])
        + city_links("en")
        + f'    {src([(WIKI_IRCAN, "Statistics Canada via Wikipedia"), (STATCAN_TOP10, "Statistics Canada: recent immigrants")])}\n',
        comment="COUNTRY: CANADA")
    + section("country-provinces", head(
        "Province by province", "Public routes in four provinces, in brief",
        "Each city page has more detail. Here is what's worth knowing before you start.")
        + cards([
            card("Ontario: Toronto and Ottawa", [
                f"OSP is free for anxiety and depression, and most networks accept self-referrals. ConnexOntario helps you find services 24/7: {num('1-866-531-2600')}."],
                n=1, lang="en", sources=[(OSP, "Ontario Health"), (CONNEX, "ConnexOntario")]),
            card("British Columbia: Vancouver", [
                f"Newcomers wait out the rest of their arrival month plus two more before MSP starts. 310Mental Health Support ({num('310-6789')}) and Here2Talk for students are free and 24/7."],
                n=2, lang="en", sources=[(MSP_WAIT, "BC Government"), (BC_LINES, "HelpStartsHere")]),
            card("Quebec: Montreal and Gatineau", [
                "Most newcomers have no RAMQ cover for up to three months. The public route starts with 811 (option 2) and your local CLSC, and can lead to free psychotherapy."],
                n=3, lang="en", sources=[(RAMQ_WAIT, "RAMQ"), (PQPTM, "Québec.ca: PQPTM")]),
            card("Alberta: Calgary and Edmonton", [
                f"Alberta's Mental Health Help Line is free and 24/7: {num('1-877-303-2642')}. In Edmonton, Access 24/7 ({num('780-424-2424')}) is the way into adult services."],
                n=4, lang="en", sources=[(AB_HELP, "Government of Alberta"), (AHS_ACCESS, "Alberta Health Services")]),
        ])
        + cards([card("City clocks against Tehran, as of this year", [
            "Two western provinces dropped clock changes in 2026. Vancouver has been <b>10.5 hours</b> behind Tehran all year since March, and Calgary and Edmonton <b>9.5 hours</b> all year since November. "
            "Toronto, Ottawa and Montreal still change: 8.5 hours behind in winter, 7.5 in summer. Our hours are 9:30 am to 10:30 pm Tehran time, so across Canada sessions fall in your local morning and around midday."],
            icon="i-clock", lang="en", sources=[(BC_DST, "BC Government"), (AB_TIME, "Government of Alberta")])])
        + cards([ours_card("Therapy with NikMind from Canada", [
            "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so provincial plans won't pay; "
            "a session usually costs less than an uncovered private session in Canada, though. If your workplace plan asks for a letter or session certificates, we'll write them.",
            'There are several ways to pay from Canada; <a href="/en/#faq">see the payment options here</a>.'],
            f"{E} · provinces", lang="en")])
        + crisis("If you're in danger",
                 f"Across Canada, {num('911')} is the emergency number and the national suicide crisis line answers calls and texts on {num('988')}, 24/7. "
                 f"In Quebec there is also {num('1-866-277-3553')}. Each city page lists its local lines.")
        + f'    {src([(CRTC988, "CRTC: 988")])}\n'
        + reading("About Canada", [
            ("/en/blog/regret-immigration-canada/", "Regret Moving to Canada? What to Think About Before You Go Back"),
            ("/en/blog/culture-shock-canada/", "Culture Shock in Canada: Politeness, Long Winters and Work Culture"),
            ("/en/blog/waiting-for-canadian-pr-anxiety/", "Waiting for Canadian PR Anxiety"),
            ("/en/blog/survival-job-canada-depression/", "Survival Job Canada Depression"),
        ], lang="en")
        + others("Other countries", [("/en/countries/usa/", "USA"), ("/en/countries/new-zealand/", "New Zealand"), ("/en/countries/australia/", "Australia"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/canada/index.html",
    "description": "Farsi-speaking therapists for Iranians in Canada: provincial health plans, free routes in Ontario, Quebec, BC and Alberta, and 45-minute online sessions with NikMind. Pages for Toronto, Vancouver, Montreal, Ottawa, Calgary and Edmonton.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Canada",
    "tagline": "Six cities, three time zones, one language.",
    "subtitle": "Sessions are by video, last 45 minutes and need no referral. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "Clinical psychologists, a couples therapist, a child therapist and a psychiatrist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "sareh-askari", "mohammadreza-mohseni", "atefeh-mohammadi"]},
    "reviews": [0, 1, 2],
    "faq_h2": "Questions from Iranians in Canada",
    "faqs": [
        {"q": "Will my provincial plan (OHIP, MSP, RAMQ) pay for sessions?",
         "a": "No. Provincial plans don't cover private therapy, and NikMind's therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council. For workplace plans, we can write a letter and session certificates if asked."},
        {"q": "What time are sessions from Canada?",
         "a": "Our hours are 9:30 am to 10:30 pm Tehran time, which is your local morning and midday anywhere in Canada. Each city page gives the exact gap."},
        {"q": "How do I pay from Canada?",
         "a": "There are several ways: US dollars, euros, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Do you have a student discount?",
         "a": "Yes. Ask on WhatsApp for details."},
        {"q": "What if I'm not happy with a session?",
         "a": "We'll change your therapist at no cost, and refunds, if you ask for one, are processed within 72 hours."},
    ],
    "cta": {"eb": "From Canada", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and which city you're in. We'll suggest a therapist who has worked with the same thing, at a time that fits your local morning or midday."},
}

PAGES = [fa, en]
