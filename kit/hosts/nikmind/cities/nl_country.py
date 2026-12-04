from eu_common import *

S = "صفحه کشور هلند"


def nl_cities(lang):
    rows = [("/cities/amsterdam/", "آمستردام", "خانه‌های موقت و کار"), ("/cities/rotterdam/", "روتردام", "خاطره‌ها و خانواده‌ی دونسلی"), ("/cities/the-hague/", "لاهه", "شهر بین‌المللی و دلفت")] if lang == "fa" else \
           [("/en/cities/amsterdam/", "Amsterdam", "temporary homes and work"), ("/en/cities/rotterdam/", "Rotterdam", "memories and two generations"), ("/en/cities/the-hague/", "The Hague", "the international city and Delft")]
    a = "".join(f'<a href="{u}"><b>{t}</b>&nbsp;· {d}</a>' for u, t, d in rows)
    return f'    <div class="city-others reveal" style="margin-top:1.25rem">{a}</div>\n'


fa_sections = (
    section("city", head(
        "هلند",
        "روانشناس ایرانی در هلند، وقتی صف ggz به شش ماه می‌رسد",
        "از هر شهر هلند می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع huisarts و بدون صف ggz، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + prose([
            "طبق داده‌های CBS که allecijfers منتشر کرده، در ۲۰۲۶ حدود <b>۶۵٬۷۰۰</b> نفر با ریشه‌ی ایرانی در هلند زندگی می‌کنند: ۵۰٬۶۴۶ نفر متولد خارج و ۱۵٬۰۷۵ نفر نسل دوم. "
            "۱۶٬۸۹۷ نفر هنوز تابعیت ایرانی دارند. بیشترشان در استان‌های هلند جنوبی و هلند شمالی و در شهرهای آمستردام، روتردام، لاهه، اوترخت و دلفت.",
            "یعنی بخش بزرگی از ایرانی‌های هلند سال‌هاست اینجا هستند و بچه‌هایشان هلندی بزرگ شده‌اند. سؤال‌هایی که به جلسه می‌آید هم فقط سؤال‌های سال اول نیست: "
            "رابطه با پدر و مادری که پیر می‌شوند، زوجی که در دو فرهنگ بزرگ شده، و نوجوانی که نمی‌داند کدام بخش از خانه را با خودش ببرد.",
        ])
        + f'    {src([(NL_POP, "allecijfers، به نقل از CBS، ۲۰۲۶")])}\n'
        + nl_cities("fa"),
        comment="COUNTRY: NETHERLANDS")
    + section("country-rules", head(
        "چیزهایی که در همه‌ی هلند یکی است",
        "صف درمان، و دانشجوهایی که پولشان نمی‌رسد",
        None)
        + cards([
            card("۲۴ هفته تا شروع درمان", [
                "تحلیل MIND و Radar از داشبورد NZa نشان می‌دهد در پاییز ۱۴۰۴ بیش از ۱۰۱ هزار نفر در صف ggz بودند و ۶۵ هزار نفرشان بیش از حد مجاز منتظر مانده بودند. "
                "میانگین انتظار تا شروع درمان ۲۴ هفته است و فقط برای جلسه‌ی پذیرش (intake) هم حدود ۱۴ هفته، در حالی که قرار بود چهار هفته باشد."],
                n=1, sources=[(GGZ_WAIT, "Hart van Nederland، بهمن ۱۴۰۴")]),
            card("دانشجوی ایرانی و پولی که نمی‌رسد", [
                "به گزارش NOS در خرداد ۱۴۰۵، حدود ۱٬۲۰۰ دانشجوی ایرانی در هلند درس می‌خوانند و بیشترشان برای شهریه به پولی وابسته‌اند که خانواده از ایران می‌فرستد. "
                "با تحریم، اختلال بانکی و سقوط ریال، این پول دیر می‌رسد یا نمی‌رسد؛ و چون اقامت دانشجویی به ثبت‌نام بسته است، عقب افتادن شهریه یعنی ترس از دست دادن اقامت.",
                "از نگاه یک درمانگر، این‌ها فقط مشکل مالی نیستند. احساس گناه نسبت به خانواده‌ای که زیر فشار است، بی‌خوابی و ناتوانی در تمرکز روی درس، زیاد دیده می‌شود."],
                n=2, sources=[(NL_TUE, "NOS، خرداد ۱۴۰۵"), (NL_STUD_FEES, "Times Higher Education، تیر ۱۴۰۵")]),
        ])
        + cards([ours_card("جلسه با نیک‌مایند از هلند", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی هلند معمولاً هزینه را نمی‌دهد، "
            "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون پوشش بیمه کم‌هزینه‌تر است. برای دانشجوها هم تخفیف داریم.",
            'برای پرداخت از هلند چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · قواعد")])
        + crisis("اگر در خطری",
                 f"در همه‌ی هلند {num('112')} شماره‌ی اورژانس است. 113 Zelfmoordpreventie با {num('113')} یا {num('0800-0113')} و چت 113.nl رایگان و شبانه‌روزی است. "
                 f"De Luisterlijn با {num('088 0767 000')} برای حرف زدن، شب و روز (به هلندی).")
        + f'    {src([(NL_113, "Rijksoverheid، 113"), (NL_LUISTER, "GGZ Totaal")])}\n'
        + reading("درباره‌ی هلند", [
            ("/blog/housing-stress-netherlands/", "استرس پیدا کردن خانه در هلند: وقتی اتاق‌های موقت زندگی‌ات را معلق نگه می‌دارند"),
            ("/blog/homesickness-family-after-immigration/", "دلتنگی خانواده بعد از مهاجرت: چرا گاهی شدیدتر می‌شود و چه کمکی می‌کند"),
            ("/blog/bilingual-children/", "کودک دوزبانه در خانواده‌ی ایرانی مهاجر: زبان، هویت و نگرانی‌های پدر و مادر"),
        ])
        + others("کشورهای نزدیک", [("/countries/belgium/", "بلژیک"), ("/countries/germany/", "آلمان"), ("/countries/uk/", "بریتانیا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "aliakbar-askari", "fariba-kamali", "mahsa-naseri"]

fa = {
    "path": "countries/netherlands/index.html",
    "description": "روانشناس ایرانی در هلند: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع huisarts و صف ۲۴ هفته‌ای ggz. فشار دانشجوهای ایرانی، خانواده‌های دونسلی، و صفحه‌ی آمستردام، روتردام و لاهه. خط 113 و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای هلند",
    "tagline": "سه شهر، یک زبان، بدون صف.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و نه ارجاع لازم دارد نه بیمه. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، روانشناس بالینی، زوج‌درمانگر، درمانگر کودک و روانپزشک. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [0, 2, 3],
    "faq_h2": "پرسش‌های ایرانی‌های هلند",
    "faqs": [
        {"q": "بیمه‌ی هلند (zorgverzekering) هزینه‌ی جلسه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای نیک‌مایند پروانه‌ی ایران را دارند. اگر بیمه یا کارفرما مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "از هلند چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت هلند هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از هلند پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت یورویی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "دانشجو هستم و خانواده نمی‌تواند پول بفرستد؛ می‌توانم جلسه داشته باشم؟",
         "a": "بله. برای دانشجوها تخفیف داریم و جزئیاتش را در واتس‌اپ می‌گوییم. در گفت‌وگوی رایگان اول هم می‌شود دید از کجا شروع کنیم."},
        {"q": "روانپزشک شما می‌تواند دارو بنویسد؟",
         "a": "نسخه‌ای که در داروخانه‌ی هلند پیچیده شود باید از پزشک دارای مجوز در هلند یا اتحادیه‌ی اروپا باشد. روانپزشک ما ارزیابی می‌کند و برای huisarts تو گزارش کتبی انگلیسی می‌نویسد."},
    ],
    "cta": {"eb": "از هلند", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و از کدام شهری؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page Netherlands (EN)"
en_sections = (
    section("city", head(
        "Netherlands",
        "Farsi-speaking therapists across the Netherlands, without the ggz queue",
        "Wherever you live in the Netherlands, NikMind offers 45-minute online sessions in Farsi or English, with no huisarts referral and no ggz waiting list, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "CBS figures published by allecijfers count about <b>65,700</b> people of Iranian origin in the Netherlands in 2026: 50,646 born abroad and 15,075 second generation. "
            "Many families have been here for decades, so the questions people bring are often about parents growing older, mixed couples and teenagers between two cultures.",
            "There are newer arrivals too. NOS reported in June 2026 that about 1,200 Iranian students in the Netherlands were struggling to receive money from home, with their study permit tied to staying enrolled.",
        ])
        + f'    {src([(NL_POP, "allecijfers, from CBS, 2026"), (NL_TUE, "NOS, June 2026")])}\n'
        + nl_cities("en"),
        comment="COUNTRY: NETHERLANDS")
    + section("country-rules", head(
        "The same in every city",
        "A long ggz queue, and the 113 line",
        None)
        + cards([
            card("24 weeks to start treatment", [
                "In October 2025 just over 101,000 people were on ggz waiting lists, 65,000 of them past the agreed maximum. The average wait to start treatment was 24 weeks, and about 14 weeks just for the intake, against a four-week norm."],
                n=1, lang="en", sources=[(GGZ_WAIT, "Hart van Nederland, Feb 2026")]),
            card("113, free and round the clock", [
                f"113 Suicide Prevention answers on {num('113')} or {num('0800-0113')} and by chat, and can usually help in English."],
                n=2, lang="en", sources=[(NL_113, "Rijksoverheid"), (NL_113_EN, "TherapyRoute")]),
            ours_card("Therapy with NikMind from the Netherlands", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Dutch insurance usually won't pay; "
                "a session usually costs less than an uncovered private one, and students get a discount.",
                'There are several ways to pay from the Netherlands; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"Across the Netherlands, {num('112')} is the emergency number. 113 answers 24/7 on {num('113')} or {num('0800-0113')}. City pages list the local out-of-hours GP posts.")
        + reading("About the Netherlands", [
            ("/en/blog/housing-stress-netherlands/", "Housing Stress Netherlands: When Temporary Rooms Keep Your Life on Hold"),
            ("/en/blog/bilingual-children/", "Raising Bilingual Children in an Iranian Family Abroad"),
        ], lang="en")
        + others("Nearby countries", [("/en/countries/belgium/", "Belgium"), ("/en/countries/germany/", "Germany"), ("/en/countries/uk/", "UK"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/netherlands/index.html",
    "description": "Farsi-speaking therapists for Iranians across the Netherlands: 45-minute online sessions in Farsi or English, no huisarts referral or 24-week ggz wait. Students under money pressure, two-generation families, and pages for Amsterdam, Rotterdam and The Hague. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from anywhere in the Netherlands",
    "tagline": "Three cities, one language, no queue.",
    "subtitle": "Video sessions of 45 minutes, no referral or insurance needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "A psychotherapist, clinical psychologists, a couples therapist, a child therapist and a psychiatrist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [0, 2, 3],
    "faq_h2": "Questions from Iranians in the Netherlands",
    "faqs": [
        {"q": "Will my Dutch insurance pay for sessions?",
         "a": "Usually not, because NikMind's therapists are licensed in Iran. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What time are sessions from the Netherlands?",
         "a": "Whenever suits you. When you book, we set the session in Dutch time."},
        {"q": "How do I pay from the Netherlands?",
         "a": "There are several ways: euros, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can your psychiatrist prescribe medication?",
         "a": "A prescription filled at a Dutch pharmacy has to come from a doctor licensed in the Netherlands or the EU. Our psychiatrist can assess you and write an English report for your huisarts."},
    ],
    "cta": {"eb": "From the Netherlands", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and which city you're in. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
