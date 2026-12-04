from de_common import *

S = "صفحه شهر مونیخ"
fa_sections = (
    section("city", head(
        "مونیخ · بایرن",
        "روانشناس ایرانی در مونیخ: حقوق خوب، خانه‌ی کوچک، صف طولانی",
        "در مونیخ می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی، بدون اینکه منتظر جای خالی درمانگر طرف قرارداد بیمه بمانی و در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("صفی که بلندتر شده", [
                "طبق تحلیل انجمن پزشکان بیمه‌ی بایرن (KVB)، در ۲۰۲۵ فاصله‌ی بین اولین Sprechstunde و شروع روان‌درمانیِ تأییدشده در بایرن به‌طور میانه ۱۰۸ روز بود؛ در ۲۰۱۹ این عدد ۹۳ روز بود.",
                "یعنی بیشتر از سه ماه بعد از اینکه بالاخره تصمیم گرفته‌ای کمک بگیری."],
                n=1, sources=[(KVB_2026, "KVB، خرداد ۱۴۰۵")]),
            card("گران‌ترین بازار اجاره‌ی آلمان", [
                "مونیخ با فاصله گران‌ترین شهر بزرگ آلمان برای اجاره است. حقوق مهندسی و پزشکی اینجا خوب است، ولی خیلی‌ها با همین حقوق در خانه‌ای زندگی می‌کنند که برای بچه‌ی دوم یا مهمان از ایران جا ندارد. "
                "فشار پول اینجا کمتر از جنس «نداشتن» است و بیشتر از جنس «همیشه حساب کردن»."],
                n=2, sources=[(MUC_RENT, "immowelt، مهر ۱۴۰۵")]),
        ])
        + clock_block("Europe/Berlin", "مونیخ"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-life", head(
        "زندگی‌هایی که در مونیخ زیاد می‌بینیم",
        "سه موقعیت آشنا",
        None)
        + topics([
            topic("i-briefcase", "tone-sand", "مهندسی که همیشه «خوب» است",
                  "در کار موفق است و از بیرون همه‌چیز مرتب به نظر می‌رسد. ولی سال‌هاست برای خودش وقت نگذاشته و بی‌خوابی و تحریک‌پذیری را به حساب «فشار کار» می‌گذارد.",
                  f"{S} · کار", "درمان فردی"),
            topic("i-graduation", "tone-powder", "دانشجو در TUM یا LMU",
                  "در نیم‌سال زمستانی ۲۰۲۴/۲۵، ۵۴۵ دانشجوی ایرانی در دانشگاه‌های مونیخ درس می‌خواندند. خیلی‌هایشان در خوابگاه یا اتاق اشتراکی، با زبان دوم و دور از خانواده، زیر فشار نمره و پول‌اند.",
                  f"{S} · دانشجو", "درمان فردی",
                  read=("/blog/stress-learning-german/", "بخوان: فشار یادگیری زبان آلمانی")),
            topic("i-heart-handshake", "tone-coral", "همسری که با پیوستن خانواده آمده",
                  "یکی با قرارداد کار آمده و هر روز سر کار است؛ دیگری با شغلی در ایران آمده که اینجا هنوز به رسمیت شناخته نشده. نابرابری‌ای که کسی انتخابش نکرده، ولی رابطه را عوض می‌کند.",
                  f"{S} · زوج", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-germany/", "بخوان: مشاوره ازدواج در آلمان")),
        ])
        + f'    {src([(MUC_STUD, "اداره‌ی آمار مونیخ، دانشجویان خارجی ۲۰۲۴/۲۵")])}\n',
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در بایرن",
        "یک خط بحران که با مترجم فارسی جواب می‌دهد",
        "در بایرن چیزی هست که در خیلی از شهرهای آلمان نیست، و بهتر است شماره‌اش در گوشی‌ات باشد.")
        + cards([
            card("Krisendienste Bayern", [
                f"از تیر ۱۴۰۰ شبانه‌روزی و رایگان است: {num('0800 655 3000')}. اگر آلمانی برایت سخت است، بگو «Farsi»؛ "
                "خط بحران بایرن می‌تواند ظرف چند دقیقه مترجم فارسی را به تماس اضافه کند. در موارد لازم تیم سیار هم می‌فرستد."],
                icon="i-phone", sources=[(KD_BAYERN_24, "دولت بایرن، ۱۴۰۰"), (KD_BAYERN, "epd، مترجم در ۱۲۰ زبان")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "خط بحران برای لحظه‌ی سخت است؛ درمان برای هفته‌ها و ماه‌های بعد. تیم ما از تهران کار می‌کند و پروانه‌اش را از سازمان نظام روانشناسی یا نظام پزشکی ایران دارد. "
                "بیمه‌های آلمان این جلسه‌ها را پوشش نمی‌دهند، ولی در مقایسه با قیمت آزاد درمانگر خصوصی در مونیخ، معمولاً کم‌هزینه‌ترند."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('112')} تماس بگیر. Krisendienste Bayern ({num('0800 655 3000')}) شبانه‌روز جواب می‌دهد و می‌شود مترجم فارسی خواست.")
        + reading("برای خواندن", [
            ("/blog/iranian-psychiatrist-germany/", "روانپزشک ایرانی در آلمان: کی لازم است و چه راه‌هایی داری"),
            ("/blog/regret-immigration-germany/", "پشیمانی از مهاجرت به آلمان: از کجا می‌آید و با آن چه کنی"),
            ("/blog/stress-learning-german/", "فشار یادگیری زبان آلمانی: وقتی در زبان تازه حس می‌کنی دوباره بچه شده‌ای"),
        ])
        + de_others("munich"))
)

PICK = ["meysam-nikdanesh", "sadaf-mafhoom", "hani-rahimi", "zahra-asl-soleimani", "sareh-askari"]

fa = {
    "path": "cities/munich/index.html",
    "description": "روانشناس ایرانی در مونیخ: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون صف بیمه و ارجاع. برای فشار کار، دانشجوهای TUM و LMU و زوج‌ها. خط بحران بایرن با مترجم فارسی و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از مونیخ",
    "tagline": "منتظر صف ۱۰۸ روزه نمان.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع نمی‌خواهد. دانشجوها تخفیف دارند و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای فشار کار و درس",
                   "p": "روانشناس سلامت برای استرس و بی‌خوابی، روانشناس‌های بالینی برای اضطراب و افسردگی، و روانپزشک برای وقتی که دارو هم لازم است.",
                   "pick": PICK},
    "reviews": [0, 1, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از مونیخ",
    "faqs": [
        {"q": "از مونیخ چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد، حتی بعد از کار. موقع رزرو، وقت جلسه را با ساعت مونیخ هماهنگ می‌کنیم."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که در داروخانه‌ی آلمان پیچیده شود باید از پزشک دارای مجوز در آلمان یا اتحادیه‌ی اروپا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "تخفیف دانشجویی دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "Krankenkasse یا بیمه‌ی خصوصی هزینه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود بیمه است."},
        {"q": "پدر و مادرم برای چند ماه به مونیخ آمده‌اند و حالشان خوب نیست. آن‌ها هم می‌توانند جلسه بگیرند؟",
         "a": "بله. جلسه به فارسی است و برای پدر و مادرهایی که آلمانی نمی‌دانند، همین مهم‌ترین چیز است. وقت را با ساعت مونیخ هماهنگ می‌کنیم."},
    ],
    "cta": {"eb": "از مونیخ", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو کار است، درس است یا رابطه؛ درمانگری پیشنهاد می‌شود که با همین فشار آشناست."},
}

# ---------------------------------------------------------------- English
E = "City page Munich (EN)"
en_sections = (
    section("city", head(
        "Munich · Bavaria",
        "A Farsi-speaking therapist in Munich, without the 108-day wait",
        "Online sessions of 45 minutes in Farsi or English, with no referral and no wait for an in-network place, at a time that suits you.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("The wait is getting longer", [
                "Bavaria's Association of Statutory Health Insurance Physicians (KVB) found that in 2025 the median gap between a first Sprechstunde and the start of approved psychotherapy was 108 days, up from 93 in 2019."],
                icon="i-clock", lang="en", sources=[(KVB_2026, "KVB, June 2026")]),
            card("A crisis line with a Farsi interpreter", [
                f"Krisendienste Bayern is free and has been open 24/7 since July 2021: {num('0800 655 3000')}. Say \"Farsi\" and they can bring an interpreter onto the call within minutes, "
                "which is worth knowing if your parents are visiting and don't speak German."],
                icon="i-phone", lang="en", sources=[(KD_BAYERN_24, "Bavarian government, 2021"), (KD_BAYERN, "epd: interpreters in 120 languages")]),
            ours_card("Sessions with NikMind", [
                "The team works from Tehran under licences from Iran's Psychology and Counselling Organization or Medical Council. German insurers don't cover it, "
                "though it usually costs less than seeing a private therapist in Munich out of pocket. Students pay less."],
                f"{E} · options", lang="en"),
        ])
        + clock_block("Europe/Berlin", "Munich", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-life", head(
        "Munich life",
        "Germany's most expensive rents, and a lot of high achievers",
        None, small=True)
        + topics([
            topic("i-briefcase", "tone-sand", "Always \"fine\" at work",
                  "A good job in engineering or medicine, a small flat and a long list of things you'll deal with \"later\". Sleep and patience are usually the first to go.",
                  f"{E} · work", "Individual Therapy", lang="en"),
            topic("i-graduation", "tone-powder", "Students at TUM and LMU",
                  "545 Iranian students were enrolled at Munich's universities in winter 2024/25. Many study in a second language, far from family, with money tight in the city's rental market.",
                  f"{E} · students", "Individual Therapy", lang="en"),
        ])
        + f'    {src([(MUC_RENT, "immowelt, Oct 2026"), (MUC_STUD, "Munich Statistical Office")])}\n'
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. Krisendienste Bayern ({num('0800 655 3000')}) answers 24/7, with interpreters.")
        + reading("More to read", [
            ("/en/blog/iranian-psychiatrist-germany/", "Iranian Psychiatrist in Germany: When You Need One and How to Find Care"),
            ("/en/blog/regret-immigration-germany/", "Regret Moving to Germany? Where It Comes From and What Helps"),
        ], lang="en")
        + de_others("munich", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/munich/index.html",
    "description": "Farsi-speaking therapist for Iranians in Munich: 45-minute online sessions in Farsi or English, no referral or insurance queue. For work pressure, students at TUM and LMU, and couples. Bavaria's crisis line has Farsi interpreters. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Munich",
    "tagline": "Don't wait out a 108-day queue.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. Students get a discount and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for work and study pressure",
                   "p": "Dr. Mafhoom works on stress and sleep, three clinical psychologists on anxiety and depression, and Dr. Sareh Askari, a psychiatrist, for when medication is on the table.",
                   "pick": PICK},
    "reviews": [0, 1, 3],
    "faq_h2": "Common questions from Munich",
    "faqs": [
        {"q": "What times can I book from Munich?",
         "a": "Whenever suits you, including after work. When you book, we set the session in Munich time."},
        {"q": "Can your psychiatrist prescribe medication?",
         "a": "A prescription filled at a German pharmacy has to come from a doctor licensed in Germany or the EU. Our psychiatrist can assess you and write an English report for your own doctor."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Do you offer a student discount?",
         "a": "Yes. Ask our team on WhatsApp for the details."},
    ],
    "cta": {"eb": "From Munich", "h2": "A free 20-minute conversation",
            "p": "Tell us whether it's work, study or a relationship. We'll suggest a therapist who knows that pressure."},
}

PAGES = [fa, en]
