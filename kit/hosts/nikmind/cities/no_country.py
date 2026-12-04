from nord_common import *

S = "صفحه کشور نروژ"

fa_sections = (
    section("city", head(
        "نروژ",
        "روانشناس ایرانی در نروژ، از برگن تا ترومسو",
        "از هر شهر نروژ می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع fastlege و بدون صف DPS، به فارسی یا انگلیسی، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + cards([
            card("۲۰٬۶۵۰ + ۵٬۸۴۷", [
                "آمار SSB برای آغاز ۲۰۲۶: ۲۰٬۶۵۰ مهاجر ایرانی و ۵٬۸۴۷ نروژی‌زاده با پدر و مادر ایرانی. ده سال پیش این دو عدد ۱۶٬۴۶۲ و ۳٬۹۹۹ بود؛ نسل دوم سریع‌تر از نسل اول رشد کرده است."],
                n=1, sources=[(SSB_IRAN, "SSB، جدول 09817")]),
            card("پراکنده در شهرها", [
                f'اسلو ۵٬۳۰۹ نفر دارد و بعد بروم ۱٬۱۹۹، تروندهایم ۹۳۵، برگن ۸۹۲، استاوانگر ۸۴۵ و آسکر ۷۰۱. '
                '<a href="/cities/oslo/">صفحه‌ی اسلو</a> را ببین؛ برای بقیه‌ی شهرها، که جمع ایرانی‌شان کوچک‌تر و پراکنده‌تر است، همین صفحه.'],
                n=2, sources=[(SSB_IRAN, "SSB، اسلو"), (SSB_CITIES, "SSB، شهرهای دیگر")]),
        ]),
        comment="COUNTRY: NORWAY")
    + section("country-rules", head(
        "سیستم سلامت نروژ",
        "fastlege، DPS و یک میان‌بر رایگان",
        None)
        + steps([
            ("اول fastlege",
             "در نروژ پزشک عمومی (fastlege) نیازت را می‌سنجد و اگر لازم باشد به خدمات تخصصی، مثل DPS، ارجاع می‌دهد."),
            ("صف DPS کوتاه‌تر شده، ولی هنوز صف است",
             "طبق داده‌های FHI، میانگین انتظار برای خدمات سلامت روان بزرگسالان در ۲۰۲۵، ۴۶ روز بود و یک سال قبلش ۵۵ روز. در هشت ماه اول ۲۰۲۶ هم حدود ۴۳ روز."),
            ("Rask psykisk helsehjelp",
             "خیلی از شهرداری‌ها، از جمله بخش‌های اسلو، برنامه‌ی «کمک سریع روانی» دارند: رایگان و بدون ارجاع، برای اضطراب و افسردگی خفیف تا متوسط. ارزش دارد اول از شهرداری خودت بپرسی."),
        ])
        + f'    {src([(NO_HELP, "helsenorge"), (NO_WAIT, "FHI، ۲۰۲۵"), (NO_WAIT_2026, "FHI، شهریور ۱۴۰۵"), (OSLO_RPH, "شهر اسلو")])}\n'
        + cards([ours_card("جلسه با نیک‌مایند از نروژ", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ Helfo هزینه را نمی‌دهد. "
            "ولی در شهری که شاید هیچ روانشناس فارسی‌زبانی نداشته باشد، می‌توانی همین هفته جلسه داشته باشی، و روانپزشک‌های ما در صورت نیاز برای fastlege گزارش کتبی انگلیسی می‌نویسند.",
            'از نروژ چند راه برای پرداخت داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · قواعد")])
        + crisis("اگر در خطری",
                 f"وقتی پای جان در میان است، {num('113')} را بگیر. legevakt با {num('116 117')} در همه‌ی نروژ شبانه‌روزی است. "
                 f"Mental Helse ({num('116 123')}) و Kirkens SOS ({num('22 40 00 40')}) هم همیشه جواب می‌دهند.")
        + f'    {src([(NO_HELP, "helsenorge")])}\n'
        + reading("درباره‌ی زندگی در نروژ", [
            ("/blog/loneliness-after-immigration/", "تنهایی بعد از مهاجرت: چرا سراغت می‌آید و چه کمکی می‌کند"),
            ("/blog/news-anxiety-iran-abroad/", "اضطراب اخبار ایران از دور: باخبر بمان، غرق نشو"),
            ("/blog/bilingual-children/", "کودک دوزبانه در خانواده‌ی ایرانی مهاجر: زبان، هویت و نگرانی‌های پدر و مادر"),
        ])
        + others("شهرها و کشورهای نزدیک", [("/cities/oslo/", "اسلو"), ("/countries/sweden/", "سوئد"), ("/countries/denmark/", "دانمارک"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "zahra-rezazadeh", "elham-shariati", "fariba-kamali", "sareh-askari"]

fa = {
    "path": "countries/norway/index.html",
    "description": "روانشناس ایرانی در نروژ: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی یا انگلیسی از هر شهر، بدون ارجاع fastlege. صف DPS، کمک سریع روانی رایگان، خط‌های 116 123 و 116 117، و صفحه‌ی اسلو. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای نروژ",
    "tagline": "در شهری که روانشناس فارسی‌زبان ندارد، یک جلسه فاصله داری.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، درمانگر تحلیلی، روانپزشک و درمانگر کودک و نوجوان. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [0, 1, 3],
    "faq_h2": "پرسش‌های ایرانی‌های نروژ",
    "faqs": [
        {"q": "Helfo یا بیمه هزینه‌ی جلسه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای نیک‌مایند پروانه‌ی ایران را دارند. اگر کارفرما یا NAV مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "از نروژ چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت نروژ هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از نروژ پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت ارزی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "در صف DPS هستم؛ می‌توانم تا آن موقع با شما جلسه داشته باشم؟",
         "a": "بله. وقتی درمان در نروژ شروع شد، بهتر است هر دو درمانگر در جریان باشند تا کارها هم‌جهت پیش برود."},
        {"q": "روانپزشک شما می‌تواند دارو بنویسد؟",
         "a": "نسخه‌ای که داروخانه‌ی نروژ قبول کند باید از پزشک دارای مجوز در نروژ باشد. روانپزشک ما ارزیابی می‌کند و برای fastlege گزارش کتبی انگلیسی می‌نویسد."},
    ],
    "cta": {"eb": "از نروژ", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و کجای نروژی؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page Norway (EN)"
en_sections = (
    section("city", head(
        "Norway",
        "Farsi-speaking therapists across Norway",
        "From Bergen, Trondheim, Stavanger or anywhere else in Norway, NikMind offers 45-minute online sessions in Farsi or English with no fastlege referral, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "Statistics Norway counted 20,650 immigrants from Iran and 5,847 Norwegian-born people with Iranian parents at the start of 2026. Ten years earlier the second figure was 3,999, so the Norwegian-born generation is growing fastest. "
            'Outside <a href="/en/cities/oslo/">Oslo</a> (5,309), the largest groups are in Bærum, Trondheim, Bergen and Stavanger, each under 1,200.',
        ])
        + f'    {src([(SSB_IRAN, "SSB, table 09817"), (SSB_CITIES, "SSB, municipalities")])}\n',
        comment="COUNTRY: NORWAY")
    + section("country-rules", head(
        "Norway's system",
        "Fastlege, DPS, and a free shortcut",
        None)
        + cards([
            card("Shorter queues, still queues", [
                "Your fastlege assesses you and can refer you on to specialist care. FHI puts the average wait for adult mental health care at 46 days in 2025, down from 55, and about 43 days in early 2026."],
                n=1, lang="en", sources=[(NO_HELP, "helsenorge"), (NO_WAIT, "FHI"), (NO_WAIT_2026, "FHI, Aug 2026")]),
            card("Rask psykisk helsehjelp", [
                "Many municipalities, including many of Oslo's districts, run free short-term help with no referral for mild to moderate anxiety and depression. Ask yours first."],
                n=2, lang="en", sources=[(OSLO_RPH, "Oslo kommune")]),
            ours_card("Therapy with NikMind from Norway", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Helfo won't pay. "
                "But you can start this week, in Farsi or English, and our psychiatrists can write an English report for your fastlege.",
                'There are several ways to pay from Norway; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"If it's life or death, call {num('113')}. Legevakt ({num('116 117')}) is open 24/7 across Norway. Mental Helse ({num('116 123')}) and Kirkens SOS ({num('22 40 00 40')}) answer around the clock.")
        + f'    {src([(NO_HELP, "helsenorge")])}\n'
        + reading("About life in Norway", [
            ("/en/blog/loneliness-after-immigration/", "Loneliness After Moving Abroad: Why It Happens and What Helps"),
            ("/en/blog/news-anxiety-iran-abroad/", "News Anxiety in the Iranian Diaspora: Staying Informed Without Drowning"),
        ], lang="en")
        + others("Nearby", [("/en/cities/oslo/", "Oslo"), ("/en/countries/sweden/", "Sweden"), ("/en/countries/denmark/", "Denmark"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/norway/index.html",
    "description": "Farsi-speaking therapists for Iranians across Norway: 45-minute online sessions in Farsi or English from any city, no fastlege referral. DPS waits, free Rask psykisk helsehjelp, 116 123 and 116 117, and a page for Oslo.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Norway",
    "tagline": "No Farsi-speaking therapist in your town? You're one session away.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "A psychotherapist, an analytic therapist, a psychiatrist and a child and adolescent therapist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [0, 1, 3],
    "faq_h2": "Questions from Iranians in Norway",
    "faqs": [
        {"q": "Will Helfo or my insurer pay for sessions?",
         "a": "Usually not, because NikMind's therapists are licensed in Iran. If your employer or NAV asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What time are sessions from Norway?",
         "a": "Whenever suits you. When you book, we set the session in Norwegian time."},
        {"q": "How do I pay from Norway?",
         "a": "There are several ways: foreign currency, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can your psychiatrist prescribe for me?",
         "a": "A prescription a Norwegian pharmacy will accept has to come from a doctor licensed in Norway. Our psychiatrist can assess you and write an English report for your fastlege."},
    ],
    "cta": {"eb": "From Norway", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and where in Norway you are. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
