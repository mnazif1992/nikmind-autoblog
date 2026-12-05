from me_common import *

S = "صفحه شهر ابوظبی"
fa_sections = (
    section("city", head(
        "ابوظبی · امارات",
        "روانشناس ایرانی در ابوظبی، وقتی برنامه‌ی زندگی نیمه‌کاره مانده",
        "از ابوظبی، العین یا هر جای این امارت می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ به فارسی یا انگلیسی، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("سفارتی که مصاحبه‌ها در آن بود", [
                "وزارت خارجه‌ی آمریکا سفارتش در ابوظبی را، کنار آنکارا و ایروان، برای مصاحبه‌ی ویزای مهاجرتی ساکنان ایران تعیین کرده است. "
                "سال‌ها خانواده‌هایی برای همین مصاحبه به ابوظبی آمدند و بعضی ماندند تا جواب برسد."],
                n=1, sources=[(AUH_US, "وزارت خارجه‌ی آمریکا، صفحه‌ی ابوظبی"), (ANK_US, "فهرست سفارت‌ها")]),
            card("۱۹ خرداد ۱۴۰۴", [
                "از این روز صدور ویزای تازه‌ی مهاجرتی آمریکا برای اتباع ایران متوقف شد و از ۱۱ دی ۱۴۰۴ استثنای بستگان درجه‌یک هم برداشته شد. "
                "برای خانواده‌هایی که مصاحبه‌شان را در ابوظبی داده بودند یا منتظر نوبتش بودند، مسیر یک‌باره بسته شد؛ بی‌آنکه کسی بگوید تا کی."],
                n=2, sources=[(US_BAN, "NIAC، پرسش و پاسخ ممنوعیت ورود ۲۰۲۵")]),
        ])
        + clock_block("Asia/Dubai", "ابوظبی"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-plan", head(
        "سوگ یک برنامه",
        "وقتی چیزی را از دست داده‌ای که هنوز اتفاق نیفتاده بود",
        None)
        + prose([
            "در روان‌درمانی به این حالت «فقدان مبهم» می‌گوییم: نه چیزی کاملاً تمام شده و نه می‌شود منتظرش ماند. "
            "خانه‌ی تهران فروخته شده، به بچه‌ها گفته‌اید «سال بعد»، پدر یا مادر آن طرف منتظرند و برنامه‌ای که سال‌ها رویش کار کرده‌اید حالا روی میز یک اداره مانده است.",
            "این سوگ معمولاً دیده نمی‌شود، چون کسی نمرده و چیزی خراب نشده. ولی خشم، بی‌حوصلگی، دعوا سر «حالا چه کنیم» و حس شکست جلوی بچه‌ها واقعی‌اند. "
            "در جلسه کمک می‌کنیم این ابهام را تحمل کنی، با شریک زندگی‌ات درباره‌ی برنامه‌ی بعد حرف بزنی و زندگی در ابوظبی را دوباره «زندگی» حساب کنی، نه اتاق انتظار.",
        ])
        + topics([
            topic("i-heart", "tone-powder", "سوگ و ناامیدی بعد از توقف پرونده",
                  "وقتی برنامه‌ی مهاجرت متوقف شده و نمی‌دانی تا کی.",
                  f"{S} · پرونده", "روان‌شناسی مهاجرت", read=blog("regret-after-immigration")),
            topic("i-users", "tone-mint", "زوج‌هایی که دو برنامه‌ی متفاوت دارند",
                  "یکی می‌خواهد صبر کند، دیگری می‌خواهد مسیر را عوض کند. زوج‌درمانی کمک می‌کند تصمیم را با هم بگیرید.",
                  f"{S} · زوج", "زوج‌درمانی"),
            topic("i-baby", "tone-sand", "بچه‌هایی که «سال بعد» را باور کرده بودند",
                  "درمانگرهای کودک ما کمک می‌کنند با بچه‌ها درباره‌ی برنامه‌ای که عوض شده صادقانه حرف بزنید.",
                  f"{S} · کودک", "کودک و نوجوان"),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در ابوظبی",
        "یک خط شبانه‌روزی و جلسه‌ی فارسی",
        None)
        + cards([
            card("800-SAKINA", [
                f"اداره‌ی بهداشت ابوظبی ۱۲ اسفند ۱۴۰۴ خط شبانه‌روزی {num('800 725462')} را راه انداخت؛ رایگان، به عربی و انگلیسی، با متخصص‌های سلامت روان. "
                f"خط استجابه‌ی صحه ({num('800 1717')}) هم پشتیبانی روانی می‌دهد."],
                icon="i-phone", sources=[(AUH_SAKINA, "اداره‌ی بهداشت ابوظبی، ۱۲ اسفند ۱۴۰۴"), (AUH_ESTIJABA, "Gulf News")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ بیمه‌ی امارات هزینه را نمی‌دهد. "
                "ولی لازم نیست ماجرای پرونده و خانواده را برای کسی ترجمه کنی؛ به زبان خودت از همان جلسه‌ی اول شروع می‌کنی."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با آمبولانس ({num('998')}) یا پلیس ({num('999')}) تماس بگیر یا به اورژانس بیمارستان برو. "
                 f"خط سکینه ({num('800 725462')}) شبانه‌روز جواب می‌دهد.")
        + f'    {src([(AE_EMERGENCY, "TherapyRoute"), (AUH_SAKINA, "اداره‌ی بهداشت ابوظبی")])}\n'
        + reading("برای خواندن", [
            blog("anxiety-before-immigration"),
            blog("news-anxiety-iran-abroad"),
        ])
        + near("abu-dhabi", ["ae", "tr", "am"], "شهرهای دیگر امارات و کشورهای نزدیک"))
)

PICK = ["meysam-nikdanesh", "sadaf-mafhoom", "mohammadreza-daroonparvar", "farimah-farhangi", "zahra-rezazadeh"]

fa = {
    "path": "cities/abu-dhabi/index.html",
    "description": "روانشناس ایرانی در ابوظبی: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی برای خانواده‌هایی که پرونده‌ی مهاجرتشان متوقف شده، زوج‌هایی با دو برنامه‌ی متفاوت و بچه‌هایی که منتظر بودند. خط شبانه‌روزی 800-SAKINA، گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از ابوظبی",
    "tagline": "اینجا اتاق انتظار نیست؛ زندگی‌ات همین حالا جریان دارد.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای سوگ، رابطه و بچه‌ها",
                   "p": "روانشناس سلامت، درمانگر تحلیلی، روان‌درمانگر کودک و نوجوان و روان‌درمانگر. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 2, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از ابوظبی",
    "faqs": [
        {"q": "از ابوظبی چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت ابوظبی هماهنگ می‌کنیم."},
        {"q": "پرونده‌ی ما متوقف شده و نمی‌دانیم چه کنیم. درمانگر می‌تواند تصمیم را بگیرد؟",
         "a": "تصمیم با خودتان است و درباره‌ی پرونده‌ی حقوقی هم نظر نمی‌دهیم. کاری که در جلسه می‌شود کرد این است که با فشار کمتری فکر کنید و با هم حرف بزنید، نه علیه هم."},
        {"q": "یکی از ما در ایران است؛ زوج‌درمانی ممکن است؟",
         "a": "بله. جلسه آنلاین است و هر کدام از جای خودتان وصل می‌شوید."},
        {"q": "بیمه‌ی ابوظبی هزینه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه نامه یا گواهی جلسه خواست، می‌نویسیم؛ پذیرفتنش با خود بیمه است."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از ابوظبی", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی نیمه‌کاره مانده و چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Abu Dhabi (EN)"
en_sections = (
    section("city", head(
        "Abu Dhabi · UAE",
        "A Farsi-speaking therapist in Abu Dhabi, when the plan is on hold",
        "From Abu Dhabi, Al Ain or anywhere in the emirate, NikMind offers 45-minute online sessions in Farsi or English at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + prose([
            "The US Embassy in Abu Dhabi is one of three posts, with Ankara and Yerevan, designated for immigrant visa interviews of people living in Iran. "
            "Since 9 June 2025, new US immigrant visas for Iranian nationals have been suspended, and on 1 January 2026 the exception for immediate relatives was removed too. For families who had interviewed here or were waiting for a date, the road closed with no end date given.",
            "If your partner, a parent or your own green card was part of that pipeline, you may be living with something therapists call ambiguous loss: "
            "nothing has ended, but you can't plan around it either.",
        ])
        + f'    {src([(AUH_US, "US State Department"), (US_BAN, "NIAC: 2025 travel ban FAQ")])}\n'
        + clock_block("Asia/Dubai", "Abu Dhabi", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Abu Dhabi",
        "A 24/7 line, and sessions in Farsi or English",
        None)
        + steps([
            ("800-SAKINA",
             f"Abu Dhabi's Department of Health opened {num('800 725462')} on 3 March 2026: free, 24/7, Arabic and English, staffed by mental health professionals. SEHA's Estijaba line ({num('800 1717')}) also offers support."),
            ("NikMind",
             "Our therapists work in Tehran and are licensed in Iran, so local insurance won't pay. You can start this week, and couples sessions work even if one of you is still in Iran."),
            ("When it's urgent",
             f"NikMind is not an emergency service. Call {num('998')} (ambulance) or {num('999')} (police), or go to a hospital emergency department."),
        ], lang="en")
        + f'    {src([(AUH_SAKINA, "Department of Health Abu Dhabi"), (AUH_ESTIJABA, "Gulf News"), (AE_EMERGENCY, "TherapyRoute")])}\n'
        + topics([
            topic("i-users", "tone-mint", "Two people, two plans",
                  "One of you wants to wait, the other wants to change course. Couples sessions help you decide together.",
                  f"{E} · couples", "Couples Therapy", lang="en", read=blog("long-distance-relationship-immigration", "en")),
        ])
        + reading("More to read", [blog("anxiety-before-immigration", "en"), blog("news-anxiety-iran-abroad", "en")], lang="en")
        + near("abu-dhabi", ["ae", "tr", "am"], "UAE and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/abu-dhabi/index.html",
    "description": "Farsi-speaking therapist in Abu Dhabi: 45-minute online sessions in Farsi or English for families whose immigration plans are on hold, couples with two different plans, and anyone waiting. 800-SAKINA 24/7, first conversation free.",
    "h1_sub": "Online sessions in Farsi, from Abu Dhabi",
    "tagline": "This isn't a waiting room. Your life is happening now.",
    "subtitle": "Video sessions of 45 minutes. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for loss, couples and children",
                   "p": "A health psychologist, an analytic therapist, a child and adolescent therapist and a psychotherapist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 2, 3],
    "faq_h2": "Common questions from Abu Dhabi",
    "faqs": [
        {"q": "What times can I book from Abu Dhabi?",
         "a": "Whenever suits you. When you book, we set the session in UAE time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can a therapist tell us what to do about our visa case?",
         "a": "No, and we don't give legal advice. What sessions can do is lower the pressure so you can think, and talk to each other rather than past each other."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Tell us and we'll switch you to someone else, free. A refund for a session you weren't happy with goes through within 72 hours."},
    ],
    "cta": {"eb": "From Abu Dhabi", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's on hold and what has become heavy. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
