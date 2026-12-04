from de_common import *

S = "صفحه شهر کلن"
fa_sections = (
    section("city", head(
        "کلن · نوردراین‑وستفالن",
        "روانشناس ایرانی در کلن: سال‌ها ماندن، و هنوز منتظر بودن",
        "در کلن می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع و بدون صف بیمه، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("۶٬۰۸۵ ایرانی با تابعیت ایران", [
                "آخر ۲۰۲۴، طبق اداره‌ی آمار نوردراین‑وستفالن، ۶٬۰۸۵ نفر با تابعیت ایرانی در کلن زندگی می‌کردند؛ تقریباً همان عدد سال قبل. "
                "جمع ایرانی کلن بیشتر جاافتاده است تا تازه‌وارد: کسانی که سال‌هاست اینجا درس خوانده‌اند، کار کرده‌اند و خانواده ساخته‌اند."],
                n=1, sources=[(NRW_POP, "IT.NRW، جمعیت خارجی ۲۰۲۳ و ۲۰۲۴")]),
            card("حدود دوازده ماه انتظار، فقط برای وقت", [
                "شهر کلن خودش نوشته است که به خاطر حجم بالای درخواست‌ها، انتظار برای گرفتن وقت تابعیت در حال حاضر حدود ۱۲ ماه است؛ تازه بعد از آن بررسی پرونده شروع می‌شود."],
                n=2, sources=[(CGN_NAT, "Stadt Köln، تابعیت")]),
        ])
        + clock_block("Europe/Berlin", "کلن"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-wait", head(
        "از نگاه یک روان‌درمانگر",
        "زندگی‌ای که «تقریباً» تمام است",
        None, small=True)
        + prose([
            "کسی که شش هفت سال در کلن زندگی کرده، زبانش خوب است، کار دارد و مالیات می‌دهد، از بیرون «جاافتاده» است. ولی تا وقتی تابعیت نیامده، هنوز چیزهایی معلق است: "
            "سفری که برای دیدن خانواده باید با احتیاط برنامه‌ریزی شود، تصمیمی برای خرید خانه یا بچه‌دار شدن که «بعد از پاسپورت» گذاشته شده، و احساسی مبهم که هنوز کاملاً اجازه‌ی ماندن نداری.",
            "این انتظارِ طولانی کم‌کم رنگ همه‌چیز را عوض می‌کند. آدم بی‌حوصله‌تر می‌شود، با همسرش سر چیزهای کوچک بحث می‌کند و خودش هم نمی‌داند چرا. "
            "در جلسه سعی می‌کنیم زندگی را از حالت «بعداً» بیرون بیاوریم: چه چیزهایی همین حالا، با همین کاغذها، شدنی است. "
            '<a href="/blog/auslanderbehorde-stress-germany/">بخوان: استرس اداره اتباع آلمان</a>',
        ])
        + topics([
            topic("i-graduation", "tone-powder", "دانشجویی که ماند",
                  "برای ارشد آمده بود و حالا کار دارد. دوستان دوره‌ی دانشگاه یکی‌یکی رفته‌اند و شبکه‌ی آدم‌ها باید از نو ساخته شود.",
                  f"{S} · دانشجو", "درمان فردی",
                  read=("/blog/moving-abroad-alone/", "بخوان: مهاجرت به تنهایی")),
            topic("i-heart-handshake", "tone-coral", "زوجی که تصمیم‌ها را عقب انداخته",
                  "بچه، خانه، شهر بعدی. وقتی همه‌چیز به یک نامه بسته است، رابطه هم در حالت انتظار می‌ماند.",
                  f"{S} · زوج", "زوج‌درمانی"),
            topic("i-moon", "tone-sand", "دلتنگی‌ای که با سال‌ها کم نشده",
                  "پدر و مادری که پیرتر می‌شوند و فاصله‌ای که با هیچ پروازی کوتاه نمی‌شود.",
                  f"{S} · دلتنگی", "روان‌شناسی مهاجرت",
                  read=("/blog/homesickness-family-after-immigration/", "بخوان: دلتنگی خانواده بعد از مهاجرت")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در کلن",
        "شب و آخر هفته کجا بروی",
        "کلن خط بحران شبانه‌روزیِ جداگانه ندارد. این‌ها راه‌هایی است که خود شهر معرفی می‌کند.")
        + cards([
            card("روز: Sozialpsychiatrischer Dienst", [
                "در ساعت اداری، اگر پزشک معالجت در دسترس نیست، خدمات روان‌پزشکی‑اجتماعی شهر کلن در هر منطقه کمک و ارجاع می‌دهد."],
                icon="i-users", sources=[(CGN_KRISE, "Stadt Köln، کمک در بحران")]),
            card("شب و آخر هفته", [
                f"Ärztlicher Bereitschaftsdienst با {num('116117')}، و بخش اورژانس کلینیک‌های روان‌پزشکی کلن که شبانه‌روز باز است. Telefonseelsorge هم با {num('0800 111 0 111')} شبانه‌روز جواب می‌دهد."],
                icon="i-moon", sources=[(CGN_KRISE, "Stadt Köln"), (TS_DE, "Hamburg.de، خطوط سراسری")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "جلسه‌ای که منتظر هیچ نامه‌ای نیست. درمانگرها از تهران کار می‌کنند و مجوزشان از سازمان نظام روانشناسی یا نظام پزشکی ایران است؛ "
                "بیمه‌ی آلمان پولش را نمی‌دهد، ولی معمولاً از نرخ آزاد روانشناس خصوصی در کلن پایین‌تر است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('112')} تماس بگیر یا به اورژانس نزدیک‌ترین کلینیک روان‌پزشکی برو.")
        + reading("برای خواندن", [
            ("/blog/auslanderbehorde-stress-germany/", "استرس اداره اتباع آلمان: وقتی زندگی‌ات منتظر یک نوبت و یک نامه است"),
            ("/blog/moving-abroad-alone/", "مهاجرت به تنهایی: بین آزادی و تنهایی، چطور آدم‌هایت را پیدا کنی"),
            ("/blog/regret-immigration-germany/", "پشیمانی از مهاجرت به آلمان: از کجا می‌آید و با آن چه کنی"),
        ])
        + de_others("cologne"))
)

PICK = ["meysam-nikdanesh", "zahra-asl-soleimani", "elham-shariati", "arman-khazaei", "mohammadhossein-farvardin"]

fa = {
    "path": "cities/cologne/index.html",
    "description": "روانشناس ایرانی در کلن: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و صف بیمه. برای انتظار طولانی اقامت و تابعیت، دلتنگی و رابطه. کمک شبانه در کلن و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از کلن",
    "tagline": "زندگی را برای بعد از پاسپورت نگه ندار.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع نمی‌خواهد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "درمانگرهایی برای انتظار، دلتنگی و رابطه",
                   "p": "روانشناس بالینی، درمانگر تحلیلی و روان‌درمانگرهایی که با ACT و EFT کار می‌کنند. فهرست کامل در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از کلن",
    "faqs": [
        {"q": "از کلن چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت کلن هماهنگ می‌کنیم."},
        {"q": "برای اضطراب پرونده‌ی اقامت یا تابعیت هم جلسه می‌گیرند؟",
         "a": "بله. ما کار حقوقی نمی‌کنیم، ولی اضطراب انتظار، بی‌خوابی و تنشی که در خانه می‌سازد، چیزهایی است که در جلسه رویشان کار می‌کنیم."},
        {"q": "Krankenkasse هزینه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود بیمه است."},
        {"q": "تخفیف دانشجویی دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "همسرم آلمانی است. می‌توانیم با هم جلسه بیاییم؟",
         "a": "بله. زوج‌درمانی را می‌شود به انگلیسی هم داشت؛ موقع رزرو بگو تا درمانگری پیشنهاد شود که جلسه‌ی انگلیسی دارد."},
    ],
    "cta": {"eb": "از کلن", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو چه چیزی در حالت انتظار مانده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده."},
}

# ---------------------------------------------------------------- English
E = "City page Cologne (EN)"
en_sections = (
    section("city", head(
        "Cologne · North Rhine-Westphalia",
        "A Farsi-speaking therapist in Cologne, for lives on hold",
        "Online sessions of 45 minutes in Farsi or English, no referral or insurance queue, at a time that suits you.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Cologne had 6,085 residents with Iranian citizenship at the end of 2024, about the same as a year earlier: a settled community more than a new one. "
            "The city itself says the wait just for a naturalisation appointment is currently around 12 months.",
            "If you're in a mixed couple waiting for a spouse's papers, or a second-generation Iranian whose parents are still \"waiting to decide\", "
            "you'll know how a long wait seeps into everything else. We work on what can happen now, with the papers you already have.",
        ])
        + f'    {src([(NRW_POP, "IT.NRW, 2025"), (CGN_NAT, "City of Cologne: naturalisation")])}\n'
        + clock_block("Europe/Berlin", "Cologne", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Cologne",
        "Where to go at night",
        "Cologne has no separate 24-hour crisis line. These are the routes the city itself lists.")
        + cards([
            card("Nights and weekends", [
                f"The medical on-call service on {num('116117')}, and the emergency departments of Cologne's psychiatric clinics, which are open around the clock. "
                f"In the daytime, the city's Sozialpsychiatrischer Dienst helps if your own doctor can't be reached. Telefonseelsorge: {num('0800 111 0 111')}, 24/7."],
                icon="i-moon", lang="en", sources=[(CGN_KRISE, "City of Cologne"), (TS_DE, "Hamburg.de")]),
            ours_card("Sessions with NikMind", [
                "One thing that doesn't wait on a letter. Our therapists are in Tehran, licensed by Iran's Psychology and Counselling Organization or Medical Council; "
                "German insurance won't pay, but it's usually cheaper than a private therapist in Cologne at full price."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-graduation", "tone-powder", "The student who stayed",
                  "You came for a master's and now you have a job. The friends from your course have moved on, one by one, and you're rebuilding your circle from scratch.",
                  f"{E} · after study", "Individual Therapy",
                  read=("/en/blog/loneliness-after-immigration/", "Read: Loneliness After Moving Abroad"), lang="en"),
            topic("i-heart-handshake", "tone-coral", "A German partner, an Iranian family",
                  "Couples sessions in English work well when one of you doesn't speak Farsi. Holidays, money and how much family gets a say are the usual starting points.",
                  f"{E} · couples", "Couples Therapy", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')} or go to the nearest psychiatric emergency department.")
        + reading("More to read", [
            ("/en/blog/auslanderbehorde-stress-germany/", "Ausländerbehörde Stress: Coping When Your Life Waits on an Appointment"),
            ("/en/blog/homesickness-family-after-immigration/", "How to Deal With Homesickness Abroad When You Miss Your Family"),
        ], lang="en")
        + de_others("cologne", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/cologne/index.html",
    "description": "Farsi-speaking therapist for Iranians in Cologne: 45-minute online sessions in Farsi or English, no referral or insurance queue. For long waits for permits and citizenship, homesickness and relationships. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Cologne",
    "tagline": "Don't put your life on hold until the passport comes.",
    "subtitle": "45-minute video sessions you can book without a referral. Your first 20-minute conversation costs nothing.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Therapists for waiting, homesickness and relationships",
                   "p": "A clinical psychologist, an analytic therapist and psychotherapists working with ACT and EFT. The full list is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "Common questions from Cologne",
    "faqs": [
        {"q": "What times can I book from Cologne?",
         "a": "Whenever suits you. When you book, we set the session in Cologne time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Do you help with immigration paperwork?",
         "a": "No, we don't give legal advice. But the anxiety of waiting, the sleepless nights and the tension it brings home are things we work on in sessions."},
        {"q": "Will my Krankenkasse pay?",
         "a": "Usually not, because our therapists are licensed in Iran. If your insurer asks, we can write a letter and session certificates; whether they accept them is up to them."},
    ],
    "cta": {"eb": "From Cologne", "h2": "A free 20-minute conversation",
            "p": "Tell us what's been on hold. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
