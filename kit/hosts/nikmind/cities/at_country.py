from de_common import *

S = "صفحه کشور اتریش"
fa_sections = (
    section("city", head(
        "اتریش",
        "روانشناس ایرانی در اتریش: کشوری که درمان روانشناسی را تازه رایگان کرده",
        "از هر جای اتریش، از وین تا گراتس و اینسبروک، می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع پزشک و در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + prose([
            "اتریش در ۱۴۰۴ قدمی برداشت که ارزش دارد هر ایرانی ساکن آنجا بداند: از ژانویه‌ی ۲۰۲۶ درمان روانشناسی بالینی با بیمه‌ی دولتی رایگان شد. "
            "تا ۲۰۲۹ هر سال ۱۲۰٬۷۰۰ جلسه‌ی رایگان در نظر گرفته شده و استقبال، به‌خصوص در وین، زیاد بوده است. کمک هزینه برای روانشناس‌هایی که قرارداد بیمه ندارند هم سر جایش مانده است.",
            "کنار این، جامعه‌ی ایرانی اتریش هنوز تازه‌وارد هم دارد: در ۲۰۲۵ ایران با ۴۶۷ درخواست، ششمین کشور مبدأ درخواست پناهندگی در اتریش بود. "
            "برای کسی که هنوز پرونده‌اش باز است، یا آلمانی‌اش برای حرف زدن از ترس و سوگ کافی نیست، جلسه‌ی فارسی جای خودش را دارد.",
        ])
        + f'    {src([(AT_KASSE, "ORF"), (AT_ZUSCHUSS, "vienna.at / APA"), (AT_ASYL, "vienna.at / APA، درخواست‌های پناهندگی ۲۰۲۵")])}\n'
        + '    <p class="reveal" style="margin-top:1.25rem;font-size:.9rem;font-weight:700;color:var(--foreground)">صفحه‌ی شهر</p>\n'
        + '    <div class="city-others reveal" style="margin-top:.5rem"><a href="/cities/vienna/"><b>وین</b></a></div>\n',
        comment="COUNTRY: AUSTRIA")
    + section("country-rules", head(
        "راه‌ها در اتریش",
        "گزینه‌ی رایگان، و گزینه‌ی فارسی",
        None)
        + cards([
            card("درمان روانشناسی بالینی با بیمه", [
                "ثبت‌نام از طریق سکوی psyhelp است و ده جلسه‌ی اول نیاز به تأیید بیمه ندارد. اگر آلمانی‌ات اجازه می‌دهد، این گزینه‌ی خیلی خوبی است و می‌شود هم‌زمان با جلسه‌ی فارسی هم از آن استفاده کرد."],
                n=1, sources=[(VIE_KASSE, "ORF Wien")]),
            ours_card("جلسه با نیک‌مایند از اتریش", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند، برای همین ÖGK هزینه را نمی‌دهد؛ "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در اتریش کم‌هزینه‌تر است و اگر بیمه یا کارفرما بخواهد، نامه و گواهی جلسه می‌نویسیم.",
                'برای پرداخت از اتریش چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
                f"{S} · قواعد"),
        ])
        + crisis("اگر در خطری",
                 f"در اتریش {num('112')} شماره‌ی اورژانس است. Telefonseelsorge با {num('142')} و Rat auf Draht برای کودکان و نوجوان‌ها با {num('147')} شبانه‌روز جواب می‌دهند. "
                 f"در وین، Sozialpsychiatrischer Notdienst هم با {num('01 31330')} شبانه‌روزی است.")
        + f'    {src([(VIE_KIZ, "Kriseninterventionszentrum"), (AT_147, "TU Wien، شماره‌های اضطراری")])}\n'
        + reading("برای خواندن", [
            ("/blog/stress-learning-german/", "فشار یادگیری زبان آلمانی: وقتی در زبان تازه حس می‌کنی دوباره بچه شده‌ای"),
            ("/blog/loneliness-after-immigration/", "تنهایی بعد از مهاجرت: چرا سراغت می‌آید و چه کمکی می‌کند"),
            ("/blog/online-therapy-session-how-it-works/", "مشاوره آنلاین برای ایرانیان خارج از کشور: جلسه دقیقاً چطور برگزار می‌شود؟"),
        ])
        + others("کشورهای نزدیک", [("/countries/germany/", "آلمان"), ("/countries/switzerland/", "سوئیس"), ("/countries/italy/", "ایتالیا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "zahra-rezazadeh", "negin-milani", "azin-fathi", "mohammadreza-mohseni"]

fa = {
    "path": "countries/austria/index.html",
    "description": "روانشناس ایرانی در اتریش: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی از وین و هر شهر دیگر، بدون ارجاع. درمان روانشناسی رایگان با بیمه از ۲۰۲۶، خط‌های بحران اتریش و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای اتریش",
    "tagline": "کنار گزینه‌ی رایگان، گزینه‌ای به زبان خودت.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع نمی‌خواهد. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، روانشناس بالینی، درمانگر کودک و زوج‌درمانگر. دکتر نیک‌دانش و دکتر رضازاده جلسه‌ی انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [0, 3, 4],
    "faq_h2": "پرسش‌های ایرانی‌های اتریش",
    "faqs": [
        {"q": "از اتریش چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم."},
        {"q": "ÖGK هزینه‌ی جلسه را می‌دهد؟",
         "a": "نه، چون درمانگرهای نیک‌مایند پروانه‌ی ایران را دارند. اگر بیمه یا کارفرما بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "هزینه را چطور از اتریش پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت یورویی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "می‌توانم هم‌زمان در برنامه‌ی رایگان اتریش هم باشم؟",
         "a": "بله. فقط بهتر است هر دو درمانگر در جریان باشند تا درمان‌ها با هم هماهنگ بمانند."},
    ],
    "cta": {"eb": "از اتریش", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده."},
}

# ---------------------------------------------------------------- English
E = "Country page Austria (EN)"
en_sections = (
    section("city", head(
        "Austria",
        "Farsi-speaking therapists in Austria, where clinical psychology just became free",
        "From Vienna to Graz or Innsbruck, you can book 45-minute online sessions with NikMind in Farsi or English, with no referral, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "Since January 2026, clinical-psychological treatment has been free on Austrian statutory insurance, with 120,700 sessions a year funded until 2029; demand has been highest in Vienna. "
            "Subsidies for psychologists without an insurance contract continue as before.",
            "If your German works for therapy, that's a very good option. If you'd rather talk in Farsi, or in English with someone who understands Iranian families, we're here alongside it.",
        ])
        + f'    {src([(AT_KASSE, "ORF"), (AT_ZUSCHUSS, "vienna.at / APA")])}\n'
        + '    <p class="reveal" style="margin-top:1.25rem;font-size:.9rem;font-weight:700;color:var(--foreground)">City page</p>\n'
        + '    <div class="city-others reveal" style="margin-top:.5rem"><a href="/en/cities/vienna/"><b>Vienna</b></a></div>\n',
        comment="COUNTRY: AUSTRIA")
    + section("country-rules", head(
        "Options in Austria",
        "The free route, and the Farsi one",
        None)
        + cards([
            ours_card("Therapy with NikMind from Austria", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so ÖGK won't pay; "
                "a session usually costs less than an uncovered private session in Austria, though, and we can write letters and session certificates if asked.",
                'There are several ways to pay from Austria; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"In Austria, {num('112')} is the emergency number. Telefonseelsorge ({num('142')}) and Rat auf Draht for young people ({num('147')}) answer 24/7. In Vienna, the Sozialpsychiatrischer Notdienst is on {num('01 31330')}, 24/7.")
        + f'    {src([(VIE_KIZ, "Kriseninterventionszentrum"), (AT_147, "TU Wien: emergency contacts")])}\n'
        + reading("More to read", [
            ("/en/blog/stress-learning-german/", "Stress Learning German? Why It Wears You Out and How to Keep Going"),
            ("/en/blog/loneliness-after-immigration/", "Loneliness After Moving Abroad: Why It Happens and What Helps"),
        ], lang="en")
        + others("Nearby countries", [("/en/countries/germany/", "Germany"), ("/en/countries/switzerland/", "Switzerland"), ("/en/countries/italy/", "Italy"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/austria/index.html",
    "description": "Farsi-speaking therapists for Iranians in Austria: 45-minute online sessions in Farsi or English from Vienna or anywhere else, no referral needed. Free clinical psychology on the Kasse since 2026, Austria's crisis lines and a free first conversation.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Austria",
    "tagline": "Alongside the free option, one in your own language.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "A psychotherapist, a clinical psychologist, a child therapist and a couples therapist. Dr. Nikdanesh and Dr. Rezazadeh also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [0, 3, 4],
    "faq_h2": "Questions from Iranians in Austria",
    "faqs": [
        {"q": "What time are sessions from Austria?",
         "a": "Whenever suits you. When you book, we set the session in your local time."},
        {"q": "Will ÖGK pay for sessions?",
         "a": "No, because our therapists are licensed in Iran. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "How do I pay from Austria?",
         "a": "There are several ways: euros, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
    ],
    "cta": {"eb": "From Austria", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
