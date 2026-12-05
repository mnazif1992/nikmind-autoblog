from nord_common import *

S = "صفحه شهر مالمو"
fa_sections = (
    section("city", head(
        "مالمو · سوئد",
        "روانشناس ایرانی در مالمو، برای زندگی‌ای که روی پل می‌گذرد",
        "از مالمو، لوند یا هلسینگبوری می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع و صف، در هر ساعتی که برایت راحت است. "
        "حتی اگر روزهایت در کپنهاگ می‌گذرد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "آخر ۲۰۲۵، طبق آمار SCB، ۴٬۵۰۴ نفر متولد ایران در مالمو و ۱٬۵۱۸ نفر در لوند زندگی می‌کردند. در کل استان اسکونه عدد به ۹٬۰۹۴ می‌رسد؛ سال ۲۰۰۰ این عدد ۵٬۱۰۰ بود.",
            "چیزی که مالمو را از بقیه‌ی شهرهای سوئد جدا می‌کند، پل است. گزارش ۲۰۲۶ منطقه‌ی اسکونه می‌گوید در ۲۰۲۴ حدود ۲۱ هزار نفر در سوئد زندگی می‌کردند و هر روز برای کار به شرق دانمارک می‌رفتند؛ ۱۰ درصد بیشتر از سال قبلش، و بیشترشان بین ۲۵ تا ۵۴ ساله.",
        ])
        + f'    {src([(SCB_2025, "SCB، جدول TAB6646"), (SCB_2025_SUB, "SCB، لوند"), (SCB_2000, "SCB، سال ۲۰۰۰"), (ORESUND_2026, "Region Skåne، گزارش رفت‌وآمد اورسوند ۲۰۲۶")])}\n'
        + clock_block("Europe/Stockholm", "مالمو"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-bridge", head(
        "یک روز، دو کشور",
        "اگر کارت آن طرف آب است",
        "مالمو و کپنهاگ را یک پل به هم وصل می‌کند؛ ولی روزِ کسی که هر دو را زندگی می‌کند، خیلی بلندتر از طول این پل است.")
        + steps([
            ("کارت شناسایی در ایستگاه Hyllie",
             "سوئد از ۲۰۱۵ در مرز داخلی با دانمارک کنترل گذاشته و از آن موقع هر شش ماه دوباره تمدیدش کرده؛ آخرین تصمیم دولت، که آبان ۱۴۰۵ اعلام شد، کنترل را تا ۲۱ اردیبهشت ۱۴۰۶ نگه می‌دارد. "
             "برای کسی که هر روز رد می‌شود، این یعنی صفِ پیش‌بینی‌ناپذیر و این حس کوچک ولی دائمی که «باید ثابت کنم اجازه دارم اینجا باشم»."),
            ("سه زبان پیش از ناهار",
             "جلسه‌ی کاری به دانمارکی یا انگلیسی، مدرسه‌ی بچه به سوئدی، تلفن مادر به فارسی. خستگیِ زبانی واقعی است و اغلب به اسم «بی‌حوصلگی» یا «زودرنجی» دیده می‌شود."),
            ("کسی که در خانه می‌ماند",
             "وقتی یک نفر هر روز به کپنهاگ می‌رود و دیگری در مالمو کار یا شبکه‌ای ندارد، فاصله فقط جغرافیایی نیست. "
             "زوج‌درمانی به فارسی کمک می‌کند این عدم‌تعادل پیش از آن‌که به دلخوری تبدیل شود دیده شود."),
        ])
        + f'    {src([(SE_BORDER, "دولت سوئد، ۱۴۰۵"), (SE_BORDER_10Y, "Riksdagen")])}\n'
        + topics([
            topic("i-graduation", "tone-mint", "دانشجوی لوند",
                  "شهر کوچک دانشگاهی، دوستانی که هر ترم عوض می‌شوند و پولی که از ایران دیر می‌رسد. دانشجوها در نیک‌مایند تخفیف دارند.",
                  f"{S} · دانشجو", "درمان فردی",
                  read=("/blog/moving-abroad-alone/", "بخوان: مهاجرت به تنهایی")),
            topic("i-heart", "tone-powder", "دلتنگی",
                  "شهری که از ایران خیلی دور نیست اگر با هواپیما حساب کنی، و خیلی دور است وقتی عید را تنها می‌گذرانی.",
                  f"{S} · دلتنگی", "درمان فردی",
                  read=("/blog/homesickness-family-after-immigration/", "بخوان: دلتنگی خانواده بعد از مهاجرت")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در مالمو",
        "اورژانس روانپزشکی مالمو شبانه‌روزی است",
        None)
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('112')} را بگیر. اورژانس روانپزشکی بزرگسالان مالمو شبانه‌روز باز است؛ برای زیر ۱۸ سال، اورژانس BUP مالمو که به همه‌ی اسکونه خدمت می‌دهد. "
                 f"Mind Självmordslinjen با {num('90101')} و چت mind.se هم همیشه جواب می‌دهد.")
        + f'    {src([(MMO_AKUT, "1177 Skåne، اورژانس روانپزشکی بزرگسالان"), (MMO_BUP, "1177 Skåne، اورژانس BUP"), (SE_MIND, "Mind")])}\n'
        + cards([
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "مهم نیست امروز در مالمو هستی یا پشت میزت در کپنهاگ؛ جلسه آنلاین است و از هر دو طرف پل وصل می‌شوی. درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. "
                "بیمه‌ی سوئد یا دانمارک هزینه را نمی‌دهد، ولی جلسه معمولاً از جلسه‌ی خصوصی بی‌پوشش ارزان‌تر است."],
                f"{S} · راه‌ها"),
        ])
        + reading("برای خواندن", [
            ("/blog/long-distance-relationship-immigration/", "رابطه از راه دور بعد از مهاجرت: چطور نگهش داری و کی نگران شوی"),
            ("/blog/making-friends-in-sweden/", "دوست پیدا کردن در سوئد: وقتی دعوتی که منتظرش هستی نمی‌رسد"),
        ])
        + near("malmo", ["se", "dk"], "شهرهای دیگر سوئد و آن طرف پل"))
)

PICK = ["meysam-nikdanesh", "aliakbar-askari", "nazanin-mirzakhani", "ali-nazemzadeh", "zahra-asl-soleimani"]

fa = {
    "path": "cities/malmo/index.html",
    "description": "روانشناس ایرانی در مالمو: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، از مالمو، لوند یا محل کارت در کپنهاگ. برای رفت‌وآمد روزانه روی پل، خستگی سه‌زبانه، رابطه و دانشجوهای لوند. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از مالمو",
    "tagline": "کار آن طرف پل، خانه این طرف؛ جلسه هر دو طرف.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند و ارجاع لازم ندارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای خستگی، رابطه و تنهایی",
                   "p": "روان‌درمانگر و زوج‌درمانگر، درمانگر فردی و روانشناس بالینی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 1, 2],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از مالمو",
    "faqs": [
        {"q": "از مالمو چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت مالمو هماهنگ می‌کنیم؛ مالمو و کپنهاگ هم‌ساعت‌اند."},
        {"q": "در مالمو زندگی می‌کنم و در کپنهاگ کار؛ می‌توانم از محل کار وصل شوم؟",
         "a": "بله، از هر جایی که اینترنت و کمی حریم خصوصی داشته باشی. خیلی‌ها یک اتاق جلسه‌ی خالی یا ساعت ناهار را انتخاب می‌کنند."},
        {"q": "همسرم دانمارکی است؛ زوج‌درمانی به انگلیسی دارید؟",
         "a": "بله. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی دارند. موقع رزرو بگو تا هماهنگ شود."},
        {"q": "دانشجوی لوند هستم؛ تخفیف دانشجویی شامل من می‌شود؟",
         "a": "بله، دانشجوهای لوند و دانشگاه مالمو هم. عکس کارت دانشجویی‌ات را در واتس‌اپ بفرست تا تخفیف اعمال شود."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "کافی است بگویی؛ درمانگر دیگری بدون هزینه معرفی می‌شود. اگر جلسه‌ای به دردت نخورد و پولت را خواستی، ظرف ۷۲ ساعت برمی‌گردد."},
    ],
    "cta": {"eb": "از مالمو", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در مالمو، یا روی پل، چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Malmo (EN)"
en_sections = (
    section("city", head(
        "Malmö · Sweden",
        "A Farsi-speaking therapist in Malmö, on either side of the bridge",
        "From Malmö, Lund or your desk in Copenhagen, NikMind offers 45-minute online sessions in Farsi or English with no referral, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("21,000 daily crossings", [
                "Region Skåne's 2026 commuting report counts about 21,000 people who lived in Sweden and worked in eastern Denmark in 2024, up 10% on the year before. "
                "Most are between 25 and 54. Swedish border checks on arrivals from Denmark, in place since 2015, have been renewed in six-month steps ever since."],
                n=1, lang="en", sources=[(ORESUND_2026, "Region Skåne, 2026"), (SE_BORDER, "Government of Sweden, 2026"), (SE_BORDER_10Y, "Riksdagen")]),
            card("A smaller community", [
                "SCB counted 4,504 Iran-born residents in Malmö and 1,518 in Lund at the end of 2025. Small enough that a Farsi-speaking therapist nearby may well know your family."],
                n=2, lang="en", sources=[(SCB_2025, "SCB"), (SCB_2025_SUB, "SCB, Lund")]),
        ])
        + clock_block("Europe/Stockholm", "Malmö", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Malmö",
        "What tends to come up here",
        None)
        + topics([
            topic("i-users", "tone-mint", "Swedish, Danish, Iranian",
                  "Mixed couples across two Nordic languages and Farsi at home. Sessions in English give everyone the same footing.",
                  f"{E} · couples", "Couples Therapy", lang="en",
                  read=("/en/blog/marriage-counseling-iranians-abroad/", "Read: Online Couples Therapy for Iranians Abroad")),
            topic("i-briefcase", "tone-sand", "The commute that eats the day",
                  "Two systems, two languages, one train. Fatigue that looks like irritability is often just that: fatigue.",
                  f"{E} · work", "Individual Therapy", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. Malmö's adult psychiatric emergency unit is open 24/7, and the child and adolescent unit serves all of Skåne. "
                 f"Mind's suicide line answers on {num('90101')}, day and night, in Swedish or English.")
        + f'    {src([(MMO_AKUT, "1177 Skåne"), (SE_LINES_EN, "UNHCR Sweden")])}\n'
        + cards([ours_card("Sessions with NikMind", [
            "Online, so it doesn't matter which side of the bridge you're on that day. Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council; "
            "Swedish and Danish insurers won't pay, but a session usually costs less than an uncovered private one."],
            f"{E} · options", lang="en")])
        + reading("More to read", [
            ("/en/blog/long-distance-relationship-immigration/", "Long Distance Relationship After Moving Abroad: What Helps and What to Watch For"),
            ("/en/blog/making-friends-in-sweden/", "Making Friends in Sweden: When the Invitation Never Comes"),
        ], lang="en")
        + near("malmo", ["se", "dk"], "More in Sweden and across the bridge", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/malmo/index.html",
    "description": "Farsi-speaking therapist in Malmö: 45-minute online sessions in Farsi or English, from Malmö, Lund or your office in Copenhagen. For bridge commuters, mixed couples and Lund students. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Malmö",
    "tagline": "Work on one side, home on the other. Sessions on both.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for fatigue, couples and loneliness",
                   "p": "A psychotherapist and couples therapist, individual therapists and a clinical psychologist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 1, 2],
    "faq_h2": "Common questions from Malmö",
    "faqs": [
        {"q": "What times can I book from Malmö?",
         "a": "Whenever suits you. When you book, we set the session in Malmö time, which is the same as Copenhagen."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "I live in Malmö but work in Copenhagen. Can I join from the office?",
         "a": "Yes, from anywhere with internet and a bit of privacy. Many people book an empty meeting room or their lunch break."},
        {"q": "I'm a student in Lund. Is there a discount?",
         "a": "Yes, Lund and Malmö University students included. Send a photo of your student card on WhatsApp and we'll apply it."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "We'll move you to another therapist at no cost. And if a session didn't work for you, the refund is processed within 72 hours."},
    ],
    "cta": {"eb": "From Malmö", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy, in Malmö or on the bridge. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
