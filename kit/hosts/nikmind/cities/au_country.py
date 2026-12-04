from lib import *

ABS = "https://www.abs.gov.au/census/find-census-data/quickstats/2021/4203_AUS"
BETTER = "https://www.health.gov.au/sites/default/files/2025-10/better-access-fact-sheet-patients_0.pdf"
REDESIGN = "https://www.health.gov.au/sites/default/files/2025-10/better-access-redesign-from-1-november-2025_0.pdf"
MMHC = "https://www.medicarementalhealth.gov.au/centres"
OSHC = "https://www.studyaustralia.gov.au/en/tools-and-resources/tips-and-advice-for-students/oshc-what-international-students-need-to-know"
LIFELINE_NSW = "https://www.lifeline.org.au/get-help/national-services/nsw-mental-health-line"

S = "صفحه کشور استرالیا"
CITIES_FA = [("/cities/sydney/", "سیدنی", 26044), ("/cities/melbourne/", "ملبورن", 20930), ("/cities/brisbane/", "بریزبن", 6280),
             ("/cities/perth/", "پرت استرالیا", 6224), ("/cities/adelaide/", "آدلاید", 5144)]
CITIES_EN = [("/en/cities/sydney/", "Sydney", 26044), ("/en/cities/melbourne/", "Melbourne", 20930), ("/en/cities/brisbane/", "Brisbane", 6280),
             ("/en/cities/perth/", "Perth", 6224), ("/en/cities/adelaide/", "Adelaide", 5144)]


def city_list(items, lang):
    fmt = (lambda n: fa_num(f"{n:,}").replace(",", "٬")) if lang == "fa" else (lambda n: f"{n:,}")
    lab = "متولد ایران" if lang == "fa" else "born in Iran"
    a = "".join(f'<a href="{u}"><b>{t}</b>&nbsp;· {fmt(n)} {lab}</a>' for u, t, n in items)
    return f'    <div class="city-others reveal" style="margin-top:1.25rem">{a}</div>\n'


fa_sections = (
    section("city", head(
        "استرالیا",
        "روانشناس ایرانی در استرالیا: کدام راه برای تو؟",
        "در استرالیا یا با برنامه‌ی درمان پزشک عمومی پیش روانشناس محلی می‌روی و مدیکر بخشی از هزینه را برمی‌گرداند، یا از مرکزهای رایگان Medicare Mental Health کمک می‌گیری، "
        "یا جلسه‌ی آنلاین فارسی با درمانگری داری که پروانه‌ی ایران را دارد. نیک‌مایند راه سوم است: جلسه‌ی ۴۵ دقیقه‌ای، بدون ارجاع و بدون نیاز به مدیکر یا ویزای خاص.",
        eyebrow_icon="i-globe")
        + prose(["در سرشماری ۲۰۲۱، <b>۷۰٬۹۰۰ نفر</b> در استرالیا متولد ایران بوده‌اند. بیشترشان در پنج شهر بزرگ زندگی می‌کنند و هر شهر مسئله‌ها و خدمات خودش را دارد؛ "
                 "برای همین هر کدام صفحه‌ی جدا دارد:"])
        + city_list(CITIES_FA, "fa")
        + f'    {src([(ABS, "ABS، سرشماری ۲۰۲۱: متولدان ایران در استرالیا")])}\n',
        comment="COUNTRY: AUSTRALIA")
    + section("country-rules", head(
        "قاعده‌های سراسری", "آنچه در همه‌ی ایالت‌ها یکی است",
        "این‌ها قاعده‌های فدرال است و در هر شهری که باشی همین‌طور است. راه‌های محلی هر ایالت را در صفحه‌ی همان شهر نوشته‌ایم.")
        + cards([
            card("Better Access و تغییر نوامبر ۲۰۲۵", [
                "با برنامه‌ی درمان سلامت روان (MHTP) که پزشک عمومی می‌نویسد، مدیکر برای حداکثر <b>۱۰ جلسه‌ی فردی و ۱۰ جلسه‌ی گروهی در سال میلادی</b> بخشی از هزینه را برمی‌گرداند. "
                "از ۱ نوامبر ۲۰۲۵ این برنامه فقط از مطبی که در MyMedicare ثبتت کرده یا پزشک همیشگی‌ات پذیرفته می‌شود."],
                n=1, sources=[(BETTER, "وزارت بهداشت استرالیا"), (REDESIGN, "تغییرات نوامبر ۲۰۲۵")]),
            card("مرکزهای Medicare Mental Health و مترجم فارسی", [
                f"این مرکزها رایگان‌اند و نوبت، ارجاع یا کارت مدیکر نمی‌خواهند. خط {num('1800 595 212')} نزدیک‌ترین مرکز را پیدا می‌کند. "
                f"اگر به انگلیسی راحت نیستی، مرکزها با سرویس TIS ({num('131 450')}) مترجم تلفنی می‌گیرند."],
                n=2, sources=[(MMHC, "Medicare Mental Health"), (LIFELINE_NSW, "Lifeline: TIS 131 450")]),
            card("دانشجوها و OSHC", [
                "بیشتر دانشجوهای بین‌المللی مدیکر ندارند و بیمه‌ی OSHC دارند. اینکه OSHC هزینه‌ی روانشناس خصوصی را بدهد یا نه، به سطح پوشش بستگی دارد. "
                "مرکز مشاوره‌ی دانشگاه معمولاً رایگان است. نیک‌مایند هم برای دانشجوها تخفیف دارد."],
                n=3, sources=[(OSHC, "Study Australia")]),
            card("جلسه با نیک‌مایند در استرالیا", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ برای همین مدیکر هزینه را برنمی‌گرداند، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی در استرالیا کمتر هزینه دارد. اگر بیمه‌ات نامه یا گواهی جلسه بخواهد، می‌نویسیم.",
                'برای پرداخت از استرالیا چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
                icon="i-video", ours=True,
                extra='<div style="margin-top:.9rem">' + booking("رزرو گفت‌وگوی رایگان ۲۰ دقیقه‌ای", f"{S} · قاعده‌ها", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ])
        + cards([card("اختلاف ساعت شهرها با تهران", [
            "ایران ساعت تابستانی ندارد ولی بیشتر ایالت‌های استرالیا دارند. پرت استرالیا تمام سال ۴:۳۰ و بریزبن تمام سال ۶:۳۰ ساعت از تهران جلوترند. "
            "آدلاید ۶ یا ۷ ساعت، و سیدنی و ملبورن ۶:۳۰ یا ۷:۳۰ ساعت جلوترند، بسته به اینکه ساعت تابستانی (اکتبر تا آوریل) باشد یا نه. ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران است."],
            icon="i-clock")])
        + crisis("اگر در خطری",
                 f"در هر شهری از استرالیا {num('000')} شماره‌ی اورژانس است و لایف‌لاین شبانه‌روز با {num('13 11 14')} جواب می‌دهد. خط ایالتی هر شهر را در صفحه‌ی همان شهر آورده‌ایم.")
        + reading("درباره‌ی استرالیا", [("/blog/persian-psychologist-australia/", "روانشناس ایرانی در استرالیا: از GP و مدیکر تا جلسه‌ی آنلاین فارسی"),
                                        ("/blog/medicare-mental-health-plan-farsi/", "مدیکر و روانشناس فارسی‌زبان در استرالیا"),
                                        ("/blog/time-difference-family-australia-iran/", "اختلاف ساعت استرالیا با ایران و تماس با خانواده")]),
        cls="section bg-fade-down")
)

fa = {
    "path": "countries/australia/index.html",
    "description": "روانشناس ایرانی در استرالیا: مدیکر و Better Access، مرکزهای رایگان، و جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی با نیک‌مایند، بدون ارجاع. صفحه‌ی سیدنی، ملبورن، بریزبن، پرت و آدلاید.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر شهر استرالیا",
    "tagline": "پنج شهر، پنج ساعتِ متفاوت، یک زبان.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع GP لازم ندارد. ساعت را با شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روانشناس بالینی، زوج‌درمانگر، درمانگر کودک و روانپزشک. همه‌ی بیش از ۴۰ درمانگر را در صفحه‌ی درمانگرها می‌بینی.",
                   "pick": ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "aliakbar-askari", "atefeh-mohammadi", "mahsa-naseri"]},
    "reviews": [1, 3, 4],
    "faq_h2": "پرسش‌های ایرانی‌های استرالیا",
    "faqs": [
        {"q": "مدیکر هزینه‌ی جلسه با روانشناس ایرانیِ آنلاین را برمی‌گرداند؟",
         "a": "نه. مدیکر فقط جلسه با روانشناسی را پوشش می‌دهد که در استرالیا ثبت شده و برنامه‌ی درمان GP دارد. درمانگرهای نیک‌مایند پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند."},
        {"q": "از کدام شهرهای استرالیا می‌شود جلسه گرفت؟",
         "a": "از هر جای استرالیا. جلسه آنلاین است و ساعتش را با شهر خودت هماهنگ می‌کنیم؛ برای سیدنی، ملبورن، بریزبن، پرت استرالیا و آدلاید صفحه‌ی جدا داریم."},
        {"q": "هزینه را چطور از استرالیا پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت دلاری، یورویی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "برای دانشجوها تخفیف دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "اگر از جلسه راضی نبودم؟",
         "a": "درمانگر را بدون هزینه عوض می‌کنیم و بازپرداخت، اگر بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از استرالیا", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در بیست دقیقه می‌گویی چه چیزی این روزها سخت است و درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که با شهر تو جور است."},
}

E = "Country page Australia (EN)"
en_sections = (
    section("city", head(
        "Australia",
        "Farsi-speaking therapist in Australia: which route suits you?",
        "In Australia you can see a local psychologist on a GP treatment plan with a Medicare rebate, use a free Medicare Mental Health Centre, "
        "or have online sessions in Farsi with a therapist licensed in Iran. NikMind is that third route: 45-minute sessions, no referral, and no need for Medicare or a particular visa.",
        eyebrow_icon="i-globe")
        + prose(["The 2021 Census counted <b>70,900 people</b> in Australia who were born in Iran. Most live in five big cities, each with its own pressures and services, "
                 "which is why each has its own page:"])
        + city_list(CITIES_EN, "en")
        + f'    {src([(ABS, "ABS 2021 Census: people in Australia born in Iran")])}\n',
        comment="COUNTRY: AUSTRALIA")
    + section("country-rules", head(
        "National rules", "What's the same in every state",
        "These are federal rules and apply wherever you live. Each state's local options are on its city page.")
        + cards([
            card("Better Access and the November 2025 change", [
                "With a Mental Health Treatment Plan from your GP, Medicare pays part of the cost of up to <b>10 individual and 10 group sessions per calendar year</b>. "
                "Since 1 November 2025, the plan must come from the practice you're registered with in MyMedicare or your usual doctor."],
                n=1, lang="en", sources=[(BETTER, "Department of Health"), (REDESIGN, "November 2025 changes")]),
            card("Medicare Mental Health Centres and interpreters", [
                f"These centres are free and need no appointment, referral or Medicare card. {num('1800 595 212')} will find your nearest one. "
                f"If English isn't comfortable, centres can bring in a phone interpreter through TIS ({num('131 450')})."],
                n=2, lang="en", sources=[(MMHC, "Medicare Mental Health"), (LIFELINE_NSW, "Lifeline: TIS 131 450")]),
            card("Students and OSHC", [
                "Most international students have OSHC rather than Medicare. Whether OSHC covers a private psychologist depends on your level of cover. "
                "University counselling is usually free, and NikMind offers a student discount."],
                n=3, lang="en", sources=[(OSHC, "Study Australia")]),
            card("Seeing NikMind from Australia", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Medicare won't pay, "
                "but a session usually costs less than a private one in Australia. If your insurer wants a letter or session certificates, we'll write them.",
                'There are several ways to pay from Australia; <a href="/en/#faq">see the payment options</a>.'],
                icon="i-video", ours=True, lang="en",
                extra='<div style="margin-top:.9rem">' + booking("Book the free 20-minute conversation", f"{E} · rules", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ])
        + cards([card("Time differences with Tehran", [
            "Iran has no daylight saving; most Australian states do. Perth is 4.5 hours and Brisbane 6.5 hours ahead of Tehran all year. "
            "Adelaide is 6 or 7 hours ahead, and Sydney and Melbourne 6.5 or 7.5 hours, depending on daylight saving (October to April). We work 9:30 am to 10:30 pm Tehran time."],
            icon="i-clock", lang="en")])
        + crisis("If you're in danger",
                 f"Anywhere in Australia, {num('000')} is the emergency number and Lifeline answers 24/7 on {num('13 11 14')}. Each state's own line is on its city page.")
        + reading("About Australia", [("/en/blog/persian-psychologist-australia/", "Persian Psychologist in Australia: Local Care or Online in Farsi?"),
                                      ("/en/blog/medicare-mental-health-plan-farsi/", "Medicare Mental Health Plan or a Farsi-Speaking Psychologist? How to Use Both"),
                                      ("/en/blog/time-difference-family-australia-iran/", "Time Difference Australia–Iran and Family Calls")], lang="en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/australia/index.html",
    "description": "Farsi-speaking therapist in Australia: Medicare and Better Access, free centres, and 45-minute online therapy in Farsi with NikMind, no referral. Pages for Sydney, Melbourne, Brisbane, Perth and Adelaide.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Australia",
    "tagline": "Five cities, five time zones, one language.",
    "subtitle": "Sessions are by video, last 45 minutes and need no GP referral. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "Clinical psychologists, a couples therapist, a child therapist and a psychiatrist. All 40+ are on the therapists page.",
                   "pick": ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "aliakbar-askari", "atefeh-mohammadi", "mahsa-naseri"]},
    "reviews": [1, 3, 4],
    "faq_h2": "Questions from Iranians in Australia",
    "faqs": [
        {"q": "Does Medicare cover online sessions with an Iranian therapist?",
         "a": "No. Medicare only covers psychologists registered in Australia, on a GP treatment plan. NikMind's therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council."},
        {"q": "Which Australian cities can I book from?",
         "a": "Anywhere in Australia. Sessions are online and we match the time to your city; Sydney, Melbourne, Brisbane, Perth and Adelaide each have their own page."},
        {"q": "How do I pay from Australia?",
         "a": "You have several options: US dollars, euros, cryptocurrency, or a rial transfer from an Iranian bank account. When you book, our support team arranges whichever is easiest for you."},
        {"q": "Do you offer a student discount?",
         "a": "Yes. Ask our reception team on WhatsApp for details."},
        {"q": "What if I'm not happy with a session?",
         "a": "We'll change your therapist at no cost, and a refund, if you ask for one, is processed within 72 hours."},
    ],
    "cta": {"eb": "From Australia", "h2": "Start with the free conversation",
            "p": "In twenty minutes, tell us what's been hard, and we'll suggest a therapist who works with that, at a time that suits your city."},
}

PAGES = [fa, en]
