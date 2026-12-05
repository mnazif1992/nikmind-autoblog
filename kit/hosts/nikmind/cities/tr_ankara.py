from me_common import *

S = "صفحه شهر آنکارا"
fa_sections = (
    section("city", head(
        "آنکارا · ترکیه",
        "روانشناس ایرانی در آنکارا، برای کسانی که پرونده‌شان اینجاست",
        "از آنکارا می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ چه برای درس آمده باشی، چه برای کار، چه برای پرونده‌ای که سفارت‌ها باید درباره‌اش تصمیم بگیرند. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("پرونده‌ای که از تهران به آنکارا آمد", [
                "از ۱۰ اردیبهشت ۱۳۹۱ که بخش ویزای سفارت کانادا در تهران بسته شد، دفتر ویزای آنکارا مسئول همه‌ی پرونده‌های ایران است. "
                "سفارت آمریکا در آنکارا هم، کنار ابوظبی و ایروان، یکی از سه جایی است که وزارت خارجه‌ی آمریکا برای مصاحبه‌ی ویزای مهاجرتی ساکنان ایران تعیین کرده است.",
                "نتیجه این است که برای خیلی‌ها آنکارا اول اسم یک دفتر است و بعد اسم یک شهر."],
                icon="i-clipboard", sources=[(ANK_CANADA, "IRCC، ۱۳۹۱"), (ANK_US, "وزارت خارجه‌ی آمریکا")]),
        ])
        + clock_block("Europe/Istanbul", "آنکارا"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-wait", head(
        "زندگی بین دو ایمیل",
        "وقتی تصمیم مهم زندگی‌ات دست کس دیگری است",
        None)
        + prose([
            "کسانی که در آنکارا منتظر جواب پرونده‌اند معمولاً از «کار نکردن» حرف نمی‌زنند؛ از کار نکردنِ زندگی حرف می‌زنند. "
            "خانه را با قرارداد کوتاه اجاره کرده‌اند چون «فعلاً موقتی است»، زبان ترکی را جدی نمی‌گیرند چون «شاید ماه بعد برویم»، "
            "و روزی چند بار صندوق ایمیل را باز می‌کنند. ماه‌ها که بگذرد، این حالت موقت خودش تبدیل به زندگی می‌شود، فقط بی‌آنکه کسی اسمش را زندگی بگذارد.",
            "در جلسه روی همین کار می‌کنیم: اینکه بشود منتظر ماند و هم‌زمان زندگی کرد. برنامه‌ی «ب» را بی‌ترس بررسی کرد، "
            "و اگر زوج هستید، درباره‌ی اینکه تا کی منتظر بمانید دعوا نکنید.",
        ])
        + topics([
            topic("i-clock", "tone-sand", "انتظار طولانی و اضطراب",
                  "وقتی هر روز با یک ایمیل شروع می‌شود و تمرکز برای هیچ کار دیگری نمی‌ماند.",
                  f"{S} · انتظار", "روان‌شناسی مهاجرت", read=blog("anxiety-before-immigration")),
            topic("i-users", "tone-mint", "زوج‌هایی که سر برنامه‌ی «ب» اختلاف دارند",
                  "یکی می‌خواهد صبر کند، دیگری می‌خواهد بماند یا برگردد. زوج‌درمانی کمک می‌کند تصمیم را با هم بگیرید.",
                  f"{S} · زوج", "زوج‌درمانی", read=blog("marriage-counseling-iranians-abroad")),
        ]),
        cls="section bg-fade-down")
    + section("city-quiet", head(
        "شهر آرام‌تر",
        "آنکارا استانبول نیست",
        None)
        + prose([
            "طبق آمار اداره‌ی مهاجرت ترکیه، آبان ۱۴۰۵ در آنکارا ۸۲٬۲۸۱ خارجی با اجازه‌ی اقامت زندگی می‌کردند؛ در استانبول ۶۳۱٬۰۰۲ نفر. "
            "جمع ایرانی کوچک‌تر است و شهر دانشگاهی و اداری، آرام‌تر. برای دانشجویی که از ODTÜ یا بیلکنت برمی‌گردد و کسی را ندارد که با او فارسی حرف بزند، "
            "این آرامی گاهی شکل تنهایی پیدا می‌کند؛ مخصوصاً در زمستان‌هایی که زود تاریک می‌شود.",
        ])
        + f'    {src([(TR_PERMITS, "اداره‌ی مهاجرت ترکیه، ۲۱ آبان ۱۴۰۵")])}\n'
        + cards([
            card("مشاوره‌ی رایگان شهرداری", [
                f"شهرداری کلان‌شهر آنکارا مرکزهای مشاوره‌ی روانی رایگان دارد و با شماره‌ی {num('0312 666 60 06')} نوبت می‌دهد. جلسه‌ها به ترکی است و تلفن برای راهنمایی و ارجاع است، نه درمان پشت تلفن."],
                icon="i-heart", sources=[(ANK_ABB_2026, "Yeni Ankara، ۱۴۰۵"), (TR_LINES, "TherapyRoute")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. "
                "اگر ترجیح می‌دهی درباره‌ی پرونده، رابطه یا تنهایی‌ات به زبان خودت حرف بزنی، همین هفته می‌توانی شروع کنی."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('112')} را بگیر یا به اورژانس بیمارستان برو. "
                 f"ALO {num('183')} شبانه‌روز به ترکی جواب می‌دهد. برای سؤال‌های اقامت، YİMER ({num('157')}) همکار فارسی‌زبان دارد.")
        + f'    {src([(TR_ALO183, "وزارت خانواده‌ی ترکیه"), (TR_YIMER, "NTV، مرداد ۱۴۰۵")])}\n'
        + reading("برای خواندن", [
            blog("turkey-residence-permit-stress"),
            blog("loneliness-after-immigration"),
        ])
        + near("ankara", ["tr", "am", "ae"], "شهرهای دیگر ترکیه و کشورهای نزدیک"))
)

PICK = ["meysam-nikdanesh", "mohammadreza-mohseni", "nima-khazri", "negin-milani", "yousef-asmari"]

fa = {
    "path": "cities/ankara/index.html",
    "description": "روانشناس ایرانی در آنکارا: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی برای کسانی که منتظر جواب پرونده‌ی ویزا هستند، دانشجوها و زوج‌هایی که سر برنامه‌ی بعد اختلاف دارند. مشاوره‌ی شهرداری، خط 112 و ALO 183، گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از آنکارا",
    "tagline": "منتظر ماندن هم بخشی از زندگی است؛ لازم نیست تنهایی تحملش کنی.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای انتظار، رابطه و تنهایی",
                   "p": "زوج‌درمانگر، روان‌درمانگر، روانشناس بالینی و دکترای روانشناسی بالینی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از آنکارا",
    "faqs": [
        {"q": "از آنکارا چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت آنکارا هماهنگ می‌کنیم."},
        {"q": "مشکل خاصی ندارم، فقط منتظر جواب ویزا هستم. جلسه به دردم می‌خورد؟",
         "a": "خیلی‌ها با همین حال می‌آیند: بی‌خوابی، تمرکز پایین، دعواهای کوچک در خانه. لازم نیست اول حالت خیلی بد شود؛ چند جلسه کمک می‌کند انتظار کمتر زندگی‌ات را بگیرد."},
        {"q": "من و همسرم سر ماندن یا رفتن اختلاف داریم؛ می‌توانیم با هم جلسه داشته باشیم؟",
         "a": "بله. زوج‌درمانی آنلاین است و می‌توانید کنار هم یا هر کدام از جای خودتان وصل شوید."},
        {"q": "تخفیف دانشجویی چطور است؟",
         "a": "دانشجوها تخفیف دارند. در واتس‌اپ بپرس تا با کارت دانشجویی هماهنگ شود."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از آنکارا", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو منتظر چه هستی و چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Ankara (EN)"
en_sections = (
    section("city", head(
        "Ankara · Türkiye",
        "A Farsi-speaking therapist in Ankara, while the file is open",
        "From Ankara, NikMind offers 45-minute online sessions in Farsi or English, whether you came to study, to work, or to wait for a decision. "
        "The first 20-minute conversation is free and students get a discount.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Since Canada closed its visa section in Tehran in April 2012, its visa office in Ankara has handled every application from Iran. "
            "The US Embassy in Ankara is also one of three posts, with Abu Dhabi and Yerevan, designated for immigrant visa interviews of people living in Iran.",
            "So for a lot of Iranian families, Ankara is first the name of an office. If you're the one living here while the file moves, or doesn't, "
            "you know how a temporary flat and a half-learned language can turn into two or three years.",
        ])
        + f'    {src([(ANK_CANADA, "IRCC, 2012"), (ANK_US, "US State Department")])}\n'
        + clock_block("Europe/Istanbul", "Ankara", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Ankara",
        "Free in Turkish, or with us in Farsi or English",
        None)
        + steps([
            ("Ankara municipality",
             f"The metropolitan municipality runs free counselling centres; book on {num('0312 666 60 06')}. Sessions are in Turkish."),
            ("NikMind",
             "Our therapists work in Tehran and are licensed in Iran. Sessions are online, in Farsi or English, and we can start this week."),
            ("When it's urgent",
             f"NikMind is not an emergency service. Call {num('112')} or go to a hospital emergency department. ALO {num('183')} answers 24/7 in Turkish."),
        ], lang="en")
        + f'    {src([(ANK_ABB_2026, "Yeni Ankara, 2026"), (TR_ALO183, "Turkish Family Ministry")])}\n'
        + topics([
            topic("i-users", "tone-mint", "Couples and plan B",
                  "One of you wants to keep waiting, the other wants to stop. Couples sessions help you decide together.",
                  f"{E} · couples", "Couples Therapy", lang="en", read=blog("marriage-counseling-iranians-abroad", "en")),
            topic("i-graduation", "tone-sand", "Students in a quiet city",
                  "Ankara had 82,281 foreign residents in November 2026, against 631,002 in Istanbul. Fewer people to speak Farsi with can feel like more distance.",
                  f"{E} · students", "Individual Therapy", lang="en", read=blog("loneliness-after-immigration", "en")),
        ])
        + f'    {src([(TR_PERMITS, "Turkish migration authority, Nov 2026")])}\n'
        + reading("More to read", [blog("turkey-residence-permit-stress", "en"), blog("anxiety-before-immigration", "en")], lang="en")
        + near("ankara", ["tr", "am", "ae"], "Türkiye and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/ankara/index.html",
    "description": "Farsi-speaking therapist in Ankara: 45-minute online sessions in Farsi or English for people waiting on visa decisions, students and couples weighing plan B. Free municipal counselling, 112, ALO 183, first conversation free.",
    "h1_sub": "Online sessions in Farsi, from Ankara",
    "tagline": "Waiting is part of life too. You don't have to do it alone.",
    "subtitle": "Video sessions of 45 minutes. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for waiting, couples and loneliness",
                   "p": "A couples therapist, a psychotherapist, a clinical psychologist and a PhD clinical psychologist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "Common questions from Ankara",
    "faqs": [
        {"q": "What times can I book from Ankara?",
         "a": "Whenever suits you. When you book, we set the session in Ankara time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Nothing is wrong exactly, I'm just waiting on a visa. Is therapy for me?",
         "a": "Many people come in exactly that state: poor sleep, poor focus, small fights at home. You don't need to wait until it gets bad."},
        {"q": "How does the student discount work?",
         "a": "Ask on WhatsApp and we'll confirm it with your student card."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Tell us and we'll switch you to someone else, free. A refund for a session you weren't happy with goes through within 72 hours."},
    ],
    "cta": {"eb": "From Ankara", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what you're waiting for and what has become heavy. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
