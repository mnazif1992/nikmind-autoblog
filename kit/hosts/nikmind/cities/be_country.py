from eu_common import *

S = "صفحه کشور بلژیک"

fa_sections = (
    section("city", head(
        "بلژیک",
        "روانشناس ایرانی در بلژیک، در کشوری که فرسودگی رکورد زده",
        "از بروکسل، آنتورپ، گنت، لوون یا لیژ می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ در هر ساعتی که برایت راحت است، به فارسی یا انگلیسی.",
        eyebrow_icon="i-globe")
        + prose([
            "طبق گزارش اردیبهشت ۱۴۰۲ اداره‌ی پناهندگان بلژیک (CGRS) که به آمار سازمان ملل استناد می‌کند، نزدیک ۱۲ هزار مهاجر ایرانی در بلژیک زندگی می‌کنند. "
            "جامعه‌ی کوچکی است و بخش بزرگش در بروکسل؛ بقیه پراکنده در شهرهای فلاندر و والونی.",
            "در شهرهای کوچک‌تر، گاهی فقط چند خانواده‌ی ایرانی هستند و پیدا کردن کسی که هم فارسی بفهمد و هم بیرون از آن چند خانواده باشد، تقریباً ناممکن است. "
            '<a href="/cities/brussels/">صفحه‌ی بروکسل</a> را ببین؛ برای بقیه‌ی شهرها، همین صفحه کافی است.',
        ])
        + f'    {src([(BE_IRAN, "CGRS، COI Focus ایران، ۱۴۰۲")])}\n',
        comment="COUNTRY: BELGIUM")
    + section("country-rules", head(
        "چیزهایی که در همه‌ی بلژیک یکی است",
        "فرسودگی، و راه‌هایی که بلژیک برایش گذاشته",
        None)
        + cards([
            card("بیش از نیم میلیون نفر در مرخصی طولانی", [
                "طبق آمار INAMI، آخر ۲۰۲۵ تعداد کسانی که بیش از یک سال به دلیل بیماری نتوانسته‌اند کار کنند به ۵۷۶٬۶۴۳ نفر رسید؛ رکورد تازه. "
                "آخر ۲۰۲۳، ۱۳۷٬۴۵۴ نفر فقط به خاطر افسردگی یا فرسودگی (burn-out) در این وضعیت بودند، ۴۴ درصد بیشتر از پنج سال قبل.",
                "برای مهاجر، فرسودگی معمولاً لایه‌ی دیگری هم دارد: کار به زبانی که مال تو نیست، و این حس که نباید کم بیاوری چون اقامت و آینده به آن بسته است."],
                n=1, sources=[(BE_LONGSICK, "Brussels Times، به نقل از INAMI"), (BE_BURNOUT, "Belga، خرداد ۱۴۰۴")]),
            card("روانشناس خط اول با بازپرداخت", [
                "بلژیک از طریق شبکه‌های سلامت روان، جلسه‌های روانشناس «خط اول» را بازپرداخت می‌کند و سهم خود مراجع کم است. برای جوان‌ترها شرایط بهتری هم هست. "
                "اگر به فرانسوی یا هلندی راحتی، از این مسیر غافل نشو."],
                n=2, sources=[(BE_PSY, "INAMI")]),
        ])
        + cards([ours_card("جلسه با نیک‌مایند از بلژیک", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی بلژیک (mutualité / ziekenfonds) معمولاً هزینه را نمی‌دهد. "
            "ولی جلسه به زبان خودت است، صف ندارد و روانپزشک‌های ما برای پزشک خودت گزارش کتبی انگلیسی می‌نویسند.",
            'برای پرداخت از بلژیک چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · قواعد")])
        + crisis("اگر در خطری",
                 f"در همه‌ی بلژیک {num('112')} شماره‌ی اورژانس است. پیشگیری از خودکشی: {num('1813')} به هلندی و {num('0800 32 123')} به فرانسوی. "
                 f"خط‌های گفت‌وگو: {num('106')} (هلندی)، {num('107')} (فرانسوی). Community Help Service به انگلیسی: {num('02 648 40 14')}.")
        + f'    {src([(BXL_HELP, "be.brussels")])}\n'
        + reading("درباره‌ی زندگی در بلژیک", [
            ("/blog/loneliness-after-immigration/", "تنهایی بعد از مهاجرت: چرا سراغت می‌آید و چه کمکی می‌کند"),
            ("/blog/regret-after-immigration/", "پشیمانی از مهاجرت: حس طبیعی یا زنگ خطر؟"),
            ("/blog/mental-health-after-immigration/", "سلامت روان بعد از مهاجرت: راهنمای ایرانیان خارج از کشور"),
        ])
        + others("کشورهای نزدیک", [("/cities/brussels/", "بروکسل"), ("/countries/netherlands/", "هلند"), ("/countries/france/", "فرانسه"), ("/countries/germany/", "آلمان"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "mohammad-ghazanfari", "zahra-rezazadeh", "elham-shariati", "hadis-negahdari"]

fa = {
    "path": "countries/belgium/index.html",
    "description": "روانشناس ایرانی در بلژیک: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی یا انگلیسی از هر شهر. فرسودگی و مرخصی طولانی، روانشناس خط اول با بازپرداخت، خط‌های کمک به سه زبان، و صفحه‌ی بروکسل. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای بلژیک",
    "tagline": "سه زبان رسمی؛ جلسه به زبان خودت.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، روانشناس بالینی و درمانگر تحلیلی. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [0, 1, 4],
    "faq_h2": "پرسش‌های ایرانی‌های بلژیک",
    "faqs": [
        {"q": "بیمه‌ی بلژیک هزینه‌ی جلسه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای نیک‌مایند پروانه‌ی ایران را دارند. اگر بیمه یا کارفرما مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "از بلژیک چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت بلژیک هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از بلژیک پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت یورویی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "در مرخصی استعلاجی به خاطر فرسودگی هستم؛ جلسه با شما کمک می‌کند؟",
         "a": "می‌تواند کنار درمان پزشک خودت کمک کند. اگر پزشک یا بیمه گواهی جلسه بخواهد، می‌نویسیم. برگشت تدریجی به کار هم از موضوع‌های رایج جلسه‌هاست."},
        {"q": "روانپزشک شما می‌تواند دارو بنویسد؟",
         "a": "نسخه‌ی داروخانه‌ی بلژیک باید از پزشک دارای مجوز در بلژیک یا اتحادیه‌ی اروپا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
    ],
    "cta": {"eb": "از بلژیک", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و کجای بلژیکی؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page Belgium (EN)"
en_sections = (
    section("city", head(
        "Belgium",
        "Farsi-speaking therapists across Belgium",
        "From Brussels, Antwerp, Ghent, Leuven or Liège, NikMind offers 45-minute online sessions in Farsi or English, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "Belgium's refugee agency (CGRS), citing UN data, put the number of Iranian immigrants in Belgium at almost 12,000 in 2023. It's a small community, much of it in Brussels, the rest spread thinly across Flanders and Wallonia. "
            'See our <a href="/en/cities/brussels/">Brussels page</a>; for everywhere else, this page is for you.',
        ])
        + f'    {src([(BE_IRAN, "CGRS, COI Focus Iran, May 2023")])}\n',
        comment="COUNTRY: BELGIUM")
    + section("country-rules", head(
        "The same everywhere in Belgium",
        "Record burnout, and reimbursed first-line psychology",
        None)
        + cards([
            card("576,643 people on long-term sick leave", [
                "INAMI figures put the number unable to work for more than a year at a record 576,643 at the end of 2025. At the end of 2023, 137,454 were off specifically for depression or burnout, 44% more than five years earlier."],
                n=1, lang="en", sources=[(BE_LONGSICK, "Brussels Times, citing INAMI"), (BE_BURNOUT, "Belga, June 2025")]),
            card("First-line psychology", [
                "Belgium reimburses first-line psychological sessions through its mental health networks, with a small personal contribution and better terms for young people. Worth using if you're comfortable in French or Dutch."],
                n=2, lang="en", sources=[(BE_PSY, "INAMI")]),
            ours_card("Therapy with NikMind from Belgium", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Belgian insurers usually won't pay. "
                "What you get is your own language, no queue, and English reports for your doctor from our psychiatrists if needed.",
                'There are several ways to pay from Belgium; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"Across Belgium, {num('112')} is the emergency number. Suicide prevention: {num('1813')} (Dutch), {num('0800 32 123')} (French). In English: Community Help Service, {num('02 648 40 14')}, 24/7.")
        + f'    {src([(BXL_HELP, "be.brussels")])}\n'
        + reading("About life in Belgium", [
            ("/en/blog/loneliness-after-immigration/", "Loneliness After Moving Abroad: Why It Happens and What Helps"),
            ("/en/blog/regret-after-immigration/", "Regret After Moving Abroad: What's Normal and When to Worry"),
        ], lang="en")
        + others("Nearby", [("/en/cities/brussels/", "Brussels"), ("/en/countries/netherlands/", "Netherlands"), ("/en/countries/france/", "France"), ("/en/countries/germany/", "Germany"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/belgium/index.html",
    "description": "Farsi-speaking therapists for Iranians across Belgium: 45-minute online sessions in Farsi or English from any city. Record burnout, reimbursed first-line psychology, helplines in three languages, and a page for Brussels. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Belgium",
    "tagline": "Three official languages. Sessions in yours.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "A psychotherapist, clinical psychologists and an analytic therapist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [0, 1, 4],
    "faq_h2": "Questions from Iranians in Belgium",
    "faqs": [
        {"q": "Will my Belgian insurer pay for sessions?",
         "a": "Usually not, because NikMind's therapists are licensed in Iran. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What time are sessions from Belgium?",
         "a": "Whenever suits you. When you book, we set the session in Belgian time."},
        {"q": "How do I pay from Belgium?",
         "a": "There are several ways: euros, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "I'm on sick leave for burnout. Can sessions help?",
         "a": "They can sit alongside your doctor's care. If your doctor or insurer asks for session certificates, we provide them, and a gradual return to work is a common focus."},
    ],
    "cta": {"eb": "From Belgium", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and where in Belgium you are. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
