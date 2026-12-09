from de_common import *

S = "صفحه شهر اشتوتگارت"
fa_sections = (
    section("city", head(
        "اشتوتگارت · بادن‑وورتمبرگ",
        "روانشناس ایرانی در اشتوتگارت، وقتی صنعتی که برایش آمده‌ای می‌لرزد",
        "از اشتوتگارت می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع و صف بیمه، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("«وقتی مرسدس سرفه کند، اشتوتگارت سرما می‌خورد»", [
                "این ضرب‌المثل محلی این روزها جدی‌تر از همیشه است. بوش در مهر ۱۴۰۴ اعلام کرد حدود ۱۳ هزار شغل دیگر را، بیشتر در بخش خودروی آلمان، حذف می‌کند؛ "
                "فقط در شوی‌بردینگن کنار اشتوتگارت حدود ۱٬۷۵۰ شغل تا ۲۰۳۰. مرسدس‑بنز، پورشه، ZF و ماله هم برنامه‌ی صرفه‌جویی دارند.",
                "اشتوتگارت شهر مهندس‌هاست؛ اگر تو هم در این صنعت کار می‌کنی، این‌ها برایت فقط خبر نیستند."],
                n=1, sources=[(BOSCH, "ZDFheute"), (BOSCH_SITES, "Nordkurier، مهر ۱۴۰۴"), (STR_CUTS, "produktion.de"), (STR_GRIPPE, "Nordkurier")]),
        ])
        + prose([
            "از نگاه یک روان‌درمانگر، خبر تعدیل برای مهاجر با برای همکار آلمانی‌اش یک‌جور نیست. وقتی اقامت، اجاره، وام خانه و آینده‌ی بچه‌ها همه به یک قرارداد بسته است، "
            "هر جلسه‌ی «بازسازی سازمان» می‌تواند هفته‌ها خواب را بگیرد. خیلی‌ها این اضطراب را در خانه نمی‌گویند تا همسرشان نگران نشود، و همین سکوت فاصله می‌سازد.",
            "مسئله فقط شغل هم نیست. برای کسی که سال‌ها خودش را با «مهندس فلان شرکت» تعریف کرده، احتمال از دست دادنش یعنی پرسیدن اینکه بدون آن کیست. "
            "در جلسه هم با اضطراب همین حالا کار می‌کنیم و هم با این سؤال بزرگ‌تر.",
        ])
        + clock_block("Europe/Berlin", "اشتوتگارت"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-life", head(
        "اشتوتگارت و فرانکفورت فرق دارند",
        "اینجا صنعت است، نه بانک",
        "در فرانکفورت فشار بیشتر از ساعت‌های کاری بی‌پایان می‌آید؛ در اشتوتگارت از نااطمینانی صنعتی که دهه‌ها پایدار به نظر می‌رسید.")
        + topics([
            topic("i-briefcase", "tone-sand", "تعدیل، یا ترس از آن",
                  "وقتی هنوز اخراج نشده‌ای ولی هر ایمیل مدیر دلت را می‌لرزاند. اضطراب انتظار گاهی از خود اتفاق سنگین‌تر است.",
                  f"{S} · کار", "درمان فردی",
                  read=("/blog/mental-health-after-immigration/", "بخوان: سلامت روان بعد از مهاجرت")),
            topic("i-heart-handshake", "tone-coral", "زوج‌ها زیر فشار پول",
                  "یکی می‌خواهد بماند و صبر کند، دیگری به شهر یا کشور دیگری فکر می‌کند. تصمیم بزرگ با ذهن خسته، دعوا می‌سازد.",
                  f"{S} · زوج", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-iranians-abroad/", "بخوان: زوج‌درمانی آنلاین به فارسی")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در اشتوتگارت",
        "خدمت بحران شهر عصرها و آخر هفته",
        None)
        + cards([
            card("Krisen- und Notfalldienst Stuttgart", [
                f"برای ساکنان اشتوتگارت و رایگان: {num('0711 6465120')}. دوشنبه تا جمعه ۱۶ تا ۲۴، شنبه و یکشنبه و تعطیلات ۱۲ تا ۲۴."],
                icon="i-phone", sources=[(STR_KRISE, "Stadt Stuttgart، خدمات اضطراری")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "یک ساعت در هفته که درباره‌ی بهره‌وری نیست. درمانگرهای نیک‌مایند در تهران‌اند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ "
                "بیمه‌ی آلمان پوششش نمی‌دهد، ولی خرجش معمولاً از جلسه‌ی آزاد درمانگر خصوصی در اشتوتگارت کمتر است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('112')} تماس بگیر. Telefonseelsorge ({num('0800 111 0 111')}) شبانه‌روزی است.")
        + f'    {src([(TS_DE, "Hamburg.de، خطوط سراسری")])}\n'
        + reading("برای خواندن", [
            ("/blog/mental-health-after-immigration/", "سلامت روان بعد از مهاجرت: راهنمای ایرانیان خارج از کشور"),
            ("/blog/regret-immigration-germany/", "پشیمانی از مهاجرت به آلمان: از کجا می‌آید و با آن چه کنی"),
            ("/blog/marriage-counseling-iranians-abroad/", "مشاوره ازدواج برای ایرانیان خارج از کشور: زوج‌درمانی آنلاین به فارسی"),
        ])
        + de_others("stuttgart"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "aliakbar-askari", "mohammadhossein-farvardin", "mina-ansari", "nazanin-mirzakhani"]

fa = {
    "path": "cities/stuttgart/index.html",
    "description": "روانشناس ایرانی در اشتوتگارت: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و صف بیمه. برای اضطراب تعدیل در صنعت خودرو، هویتی که به کار بسته است و فشار روی زوج‌ها. خدمت بحران اشتوتگارت و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از اشتوتگارت",
    "tagline": "تو بیشتر از عنوان شغلی‌ات هستی.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع نمی‌خواهد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "درمانگرهایی برای اضطراب کار و فشار روی رابطه",
                   "p": "روان‌درمانگر و زوج‌درمانگر، درمانگر ACT و EFT، و روان‌درمانگرهای فردی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [2, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از اشتوتگارت",
    "faqs": [
        {"q": "از اشتوتگارت چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت اشتوتگارت هماهنگ می‌کنیم."},
        {"q": "درباره‌ی اقامت و قرارداد کار هم راهنمایی می‌کنید؟",
         "a": "نه، کار حقوقی نمی‌کنیم. ولی اضطراب و بی‌خوابی‌ای که این نااطمینانی می‌سازد، و تصمیم‌هایی که باید با ذهن آرام‌تر گرفت، دقیقاً جای درمان است."},
        {"q": "همسرم نمی‌خواهد جلسه بیاید. تنها شروع کنم؟",
         "a": "بله. خیلی وقت‌ها یک نفر شروع می‌کند و بعد، اگر لازم شد، جلسه‌ی زوجی اضافه می‌شود."},
        {"q": "اگر کارم را از دست بدهم، جلسه‌ها را می‌شود کم یا متوقف کرد؟",
         "a": "بله. می‌شود جلسه‌به‌جلسه وقت گرفت و فاصله‌ی جلسه‌ها را خودت تعیین کنی. درباره‌اش با درمانگرت هم حرف بزن تا درمان نیمه‌کاره رها نشود."},
    ],
    "cta": {"eb": "از اشتوتگارت", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو چه چیزی این روزها خوابت را گرفته؛ درمانگری پیشنهاد می‌شود که با همین فشار آشناست."},
}

# ---------------------------------------------------------------- English
E = "City page Stuttgart (EN)"
en_sections = (
    section("city", head(
        "Stuttgart · Baden-Württemberg",
        "A Farsi-speaking therapist in Stuttgart, while the car industry shakes",
        "Online sessions of 45 minutes in Farsi or English, no referral or insurance queue, at a time that suits you.",
        eyebrow_icon="i-map-pin")
        + prose([
            "\"When Mercedes coughs, Stuttgart catches the flu,\" goes the local saying. In September 2025 Bosch announced about 13,000 more job cuts, mainly at its German automotive sites, "
            "around 1,750 of them in Schwieberdingen just outside Stuttgart by 2030. Mercedes-Benz, Porsche, ZF and Mahle have savings programmes too.",
            "For an engineer on a work permit, a restructuring meeting isn't just about the job; it can touch residence, the mortgage and the kids' school. "
            "And if you've always introduced yourself by your job title, the question underneath is who you are without it.",
        ])
        + f'    {src([(BOSCH, "ZDFheute"), (BOSCH_SITES, "Nordkurier, Sept 2025"), (STR_CUTS, "produktion.de"), (STR_GRIPPE, "Nordkurier")])}\n'
        + clock_block("Europe/Berlin", "Stuttgart", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Stuttgart",
        "A city crisis service for evenings and weekends",
        None)
        + cards([
            card("Krisen- und Notfalldienst Stuttgart", [
                f"Free, for Stuttgart residents: {num('0711 6465120')}. Monday to Friday 4 pm to midnight, weekends and holidays noon to midnight."],
                icon="i-phone", lang="en", sources=[(STR_KRISE, "City of Stuttgart")]),
            ours_card("Sessions with NikMind", [
                "One hour a week that isn't about output. The therapists work from Tehran with licences from Iran's Psychology and Counselling Organization or Medical Council; "
                "there's no insurance cover in Germany, but it generally costs less than a private therapist in Stuttgart."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-briefcase", "tone-sand", "Layoffs, or the fear of them",
                  "Not fired yet, but every email from your manager makes your stomach drop. Waiting can be heavier than the event itself.",
                  f"{E} · work", "Individual Therapy", lang="en"),
            topic("i-heart-handshake", "tone-coral", "Couples under money pressure",
                  "One wants to wait it out, the other is looking at other cities or countries. Big decisions made tired turn into fights.",
                  f"{E} · couples", "Couples Therapy",
                  read=("/en/blog/marriage-counseling-iranians-abroad/", "Read: online couples therapy in Farsi"), lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. Telefonseelsorge answers 24/7 on {num('0800 111 0 111')}.")
        + f'    {src([(TS_DE, "Hamburg.de: national crisis lines")])}\n'
        + reading("More to read", [
            ("/en/blog/mental-health-after-immigration/", "Mental Health After Immigration: A Guide for Iranians Abroad"),
            ("/en/blog/regret-immigration-germany/", "Regret Moving to Germany? Where It Comes From and What Helps"),
        ], lang="en")
        + de_others("stuttgart", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/stuttgart/index.html",
    "description": "Farsi-speaking therapist for Iranians in Stuttgart: 45-minute online sessions in Farsi or English, no referral or insurance queue. For layoff anxiety in the car industry, identity tied to work and couples under pressure. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Stuttgart",
    "tagline": "You're more than your job title.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Therapists for work anxiety and relationship strain",
                   "p": "A psychotherapist and couples therapist, an ACT and EFT therapist and individual psychotherapists. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [2, 3, 4],
    "faq_h2": "Common questions from Stuttgart",
    "faqs": [
        {"q": "What times can I book from Stuttgart?",
         "a": "Whenever suits you. When you book, we set the session in Stuttgart time."},
        {"q": "Do you advise on permits or employment contracts?",
         "a": "No, we don't give legal advice. But the anxiety and sleepless nights the uncertainty brings, and the decisions that need a calmer head, are exactly what therapy is for."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "My partner doesn't want to come. Can I start alone?",
         "a": "Yes. Often one person starts, and couples sessions are added later if needed."},
    ],
    "cta": {"eb": "From Stuttgart", "h2": "A free 20-minute conversation",
            "p": "Tell us what's been keeping you up. We'll suggest a therapist who knows that pressure."},
}

PAGES = [fa, en]
