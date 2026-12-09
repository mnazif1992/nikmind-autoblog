from de_common import *

S = "صفحه شهر برلین"
fa_sections = (
    section("city", head(
        "برلین · آلمان",
        "روانشناس ایرانی در برلین، در شهری که نیمی از خانه‌هایش یک‌نفره است",
        "از برلین می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع Hausarzt و بدون صف Krankenkasse، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "طبق نتایج اولیه‌ی ریزسرشماری ۲۰۲۵، در برلین از هر دو خانه یکی فقط یک ساکن دارد: ۹۷۷ هزار خانه‌ی یک‌نفره از حدود ۱٫۹۵ میلیون. "
            "در فریدریش‌هاین‑کرویتسبرگ این سهم به ۵۹٫۲ درصد می‌رسد.",
            "برای کسی که از خانه‌ای پرجمعیت در تهران یا شیراز آمده، این عدد فقط آمار نیست. در برلین تنها زندگی کردن عادی است و کسی آن را نشانه‌ی مشکل نمی‌داند؛ "
            "برای همین تنهایی اینجا بی‌صدا جا می‌افتد. روزها با کار و کلاس زبان پر می‌شود و شب‌ها کسی نیست که بپرسد امروز چطور گذشت. "
            "از نگاه یک درمانگر، خطرش این است که آدم وسط شهری شلوغ و پر از اتفاق، ماه‌ها با هیچ‌کس درباره‌ی خودش حرف نزند و متوجهش هم نشود. "
            '<a href="/blog/loneliness-in-berlin/">بخوان: تنهایی در برلین</a>',
        ])
        + f'    {src([(BER_SINGLE, "اداره‌ی آمار برلین‑براندنبورگ، ۲۰۲۶")])}\n'
        + cards([
            card("پاسپورت آلمانی می‌آید، حس خانه نه لزوماً", [
                "در ۲۰۲۵ در برلین ۱٬۶۱۹ ایرانی تابعیت آلمان گرفتند؛ تقریباً دو برابر سال قبل (۸۷۲ نفر). ایرانی‌ها پنجمین گروه بزرگ تازه‌شهروندان برلین بودند.",
                "خیلی‌ها سال‌ها برای این روز صبر کرده‌اند و انتظار دارند با آمدنش چیزی در دل هم جا بیفتد. گاهی می‌افتد؛ گاهی آدم تازه می‌فهمد مسئله فقط کاغذ نبود. "
                "این فاصله‌ی بین «دیگر رسماً مال اینجایم» و «هنوز حسش نمی‌کنم» چیزی است که در درمان می‌شود رویش کار کرد."],
                icon="i-shield-check", sources=[(BER_NAT, "اداره‌ی آمار برلین‑براندنبورگ، تابعیت ۲۰۲۵")]),
        ])
        + clock_block("Europe/Berlin", "برلین"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-life", head(
        "سه روایت از برلین",
        "آزادی‌ای که گاهی سنگین می‌شود",
        "برلین شهر آدم‌هایی است که آمده‌اند تا خودشان باشند. همین آزادی، اگر کسی کنارت نباشد، می‌تواند خسته‌ات کند.")
        + topics([
            topic("i-briefcase", "tone-sand", "استارتاپ و قرارداد موقت",
                  "کار در شرکتی که هر چند ماه تیمش عوض می‌شود، ویزایی که به همان کار بسته است، و نامه‌هایی از Landesamt für Einwanderung که باید به‌موقع جوابشان را بدهی.",
                  f"{S} · کار", "درمان فردی",
                  read=("/blog/auslanderbehorde-stress-germany/", "بخوان: استرس اداره اتباع آلمان")),
            topic("i-heart", "tone-powder", "هنرمند و آزادکار",
                  "آمده‌ای که بی‌سانسور بنویسی، بسازی یا بخوانی. ولی درآمد نامنظم است، مخاطب فارسی‌زبان کم است و گاهی شک می‌کنی که این همه هزینه ارزشش را داشت یا نه.",
                  f"{S} · آزادکار", "درمان فردی"),
            topic("i-users", "tone-mint", "زوج‌ها در آپارتمان کوچک",
                  "یکی زودتر آلمانی یاد گرفته و جمع خودش را پیدا کرده، دیگری هنوز در خانه است. در برلین هر کدام می‌توانند زندگی جدایی بسازند؛ سؤال این است که هنوز با هم هستید یا فقط کنار هم.",
                  f"{S} · زوج", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-iranians-abroad/", "بخوان: زوج‌درمانی آنلاین به فارسی")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در برلین",
        "برلین یک خدمت بحران شبانه‌روزی دارد",
        None)
        + cards([
            card("Berliner Krisendienst", [
                f"رایگان، شبانه‌روزی و در صورت تمایل بی‌نام است. تلفن اطلاعات و ارجاع: {num('030 390 63 00')}. از ساعت ۱۶ می‌شود حضوری یا تصویری هم مشاوره گرفت. "
                "زبان مشاوره معمولاً آلمانی است."],
                icon="i-phone", sources=[(BER_KRISE, "Berlin.de، کمک در برلین"), (BER_LANG, "Willkommenszentrum Berlin")]),
            card("Sprechstunde و صف Krankenkasse", [
                "با بیمه‌ی دولتی می‌توانی بدون ارجاع وقت Sprechstunde بگیری. ولی از گفت‌وگوی اول تا شروع درمان، طبق برآورد اتاق روان‌درمانگران آلمان، به‌طور متوسط حدود ۱۴۲ روز طول می‌کشد."],
                icon="i-clock", sources=[(BMG_SPRECH, "وزارت بهداشت آلمان"), (BPTK_WAIT, "Apotheken Umschau، به نقل از BPtK")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "لازم نیست ماه‌های صف را تنها بگذرانی. درمانگرهای نیک‌مایند در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ "
                "Krankenkasse هزینه‌شان را نمی‌دهد، ولی یک جلسه معمولاً از جلسه‌ی خصوصی و بی‌بیمه در برلین ارزان‌تر تمام می‌شود."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('112')} تماس بگیر. Berliner Krisendienst ({num('030 390 63 00')}) و Telefonseelsorge ({num('0800 111 0 111')}) شبانه‌روز جواب می‌دهند.")
        + f'    {src([(BER_KRISE, "Berlin.de"), (TS_DE, "Hamburg.de، خطوط بحران سراسری")])}\n'
        + reading("برای خواندن", [
            ("/blog/loneliness-in-berlin/", "تنهایی در برلین: وقتی شهر پر از آدم است ولی کسی را نداری"),
            ("/blog/stress-learning-german/", "فشار یادگیری زبان آلمانی: وقتی در زبان تازه حس می‌کنی دوباره بچه شده‌ای"),
            ("/blog/auslanderbehorde-stress-germany/", "استرس اداره اتباع آلمان: وقتی زندگی‌ات منتظر یک نوبت و یک نامه است"),
        ])
        + de_others("berlin"))
)

PICK = ["meysam-nikdanesh", "mohammadhossein-farvardin", "negin-milani", "farimah-farhangi", "nima-khazri"]

fa = {
    "path": "cities/berlin/index.html",
    "description": "روانشناس ایرانی در برلین: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع Hausarzt و صف Krankenkasse. برای تنهایی، فشار کار و اقامت، و رابطه. Berliner Krisendienst و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از برلین",
    "tagline": "در شهری که خیلی‌ها تنها زندگی می‌کنند، لازم نیست تنها حرف بزنی.",
    "subtitle": "جلسه‌ها تصویری‌اند و ۴۵ دقیقه طول می‌کشند. ارجاع لازم نیست، اولین گفت‌وگوی ۲۰ دقیقه‌ای رایگان است و برای دانشجوها تخفیف داریم.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای تنهایی، رابطه و کار",
                   "p": "روان‌درمانگرهایی که با ACT و EFT، رویکرد تحلیلی و درمان رابطه کار می‌کنند. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 2, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از برلین",
    "faqs": [
        {"q": "از برلین چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت برلین هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "وقتی در صف Krankenkasse هستم، می‌توانم با شما جلسه داشته باشم؟",
         "a": "بله. خیلی‌ها ماه‌های انتظار را با جلسه‌ی فارسی می‌گذرانند. وقتی درمان در آلمان شروع شد، بهتر است هر دو درمانگر در جریان باشند."},
        {"q": "Krankenkasse هزینه را برمی‌گرداند؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه یا کارفرما مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "تنهایی‌ام آن‌قدر جدی است که برایش جلسه بگیرم؟",
         "a": "اگر چند هفته است که بی‌حوصلگی، کم‌خوابی یا بی‌انگیزگی رهایت نمی‌کند، بله. لازم نیست صبر کنی تا «به اندازه‌ی کافی بد» شود. در گفت‌وگوی رایگان اول می‌شود دید از کجا شروع کنیم."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از برلین", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در برلین چه چیزی سنگین شده است؛ درمانگری پیشنهاد می‌شود که با همین موضوع آشناست."},
}

# ---------------------------------------------------------------- English
E = "City page Berlin (EN)"
en_sections = (
    section("city", head(
        "Berlin · Germany",
        "A Farsi-speaking therapist in Berlin, the city where half of all homes have one person in them",
        "NikMind offers 45-minute online sessions in Farsi or English from anywhere in Berlin, with no Hausarzt referral and no Krankenkasse queue, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("977,000 one-person households", [
                "First results of the 2025 microcensus show that one in two Berlin households has a single resident: 977,000 out of about 1.95 million. In Friedrichshain-Kreuzberg it's 59.2%.",
                "Living alone is ordinary here, which is exactly why loneliness can settle in without anyone noticing, including you. "
                '<a href="/en/blog/loneliness-in-berlin/">Read: Loneliness in Berlin</a>'],
                n=1, lang="en", sources=[(BER_SINGLE, "Statistics Berlin-Brandenburg, 2026")]),
            card("Citizenship doubled, belonging didn't automatically follow", [
                "In 2025, 1,619 Iranians became German citizens in Berlin, almost twice as many as the year before (872). They were the city's fifth-largest group of new citizens.",
                "For the children of those families, and for mixed couples, the question is often less about papers and more about which parts of two cultures to keep."],
                n=2, lang="en", sources=[(BER_NAT, "Statistics Berlin-Brandenburg, naturalisations 2025")]),
        ])
        + clock_block("Europe/Berlin", "Berlin", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Berlin",
        "A 24-hour crisis service, and a long queue for therapy",
        None)
        + cards([
            card("Berliner Krisendienst", [
                f"Free, round the clock and anonymous if you prefer. Information and referral: {num('030 390 63 00')}. From 4 pm you can also go in person or book a video session. Counselling is usually in German."],
                icon="i-phone", lang="en", sources=[(BER_KRISE, "Berlin.de"), (BER_LANG, "Willkommenszentrum Berlin")]),
            card("Sprechstunde, then the wait", [
                "With statutory insurance you can book a Sprechstunde without a referral, but the German Chamber of Psychotherapists puts the average gap between first conversation and the start of therapy at about 142 days."],
                icon="i-clock", lang="en", sources=[(BMG_SPRECH, "Federal Ministry of Health"), (BPTK_WAIT, "Apotheken Umschau, citing BPtK")]),
            ours_card("Sessions with NikMind", [
                "You don't have to spend the waiting months on your own. Our therapists are based in Tehran, licensed by Iran's Psychology and Counselling Organization or Medical Council; "
                "your Krankenkasse won't cover them, but a session generally comes in below an uninsured private session in Berlin."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-users", "tone-mint", "Mixed couples and second generation",
                  "One partner grew up in Germany, the other in Iran, and the same evening can mean two different things. A session in English or Farsi, whichever suits you both.",
                  f"{E} · couples", "Couples Therapy",
                  read=("/en/blog/marriage-counseling-iranians-abroad/", "Read: online couples therapy in Farsi"), lang="en"),
            topic("i-briefcase", "tone-sand", "Work and permits",
                  "Short contracts, a residence permit tied to your job and letters from the immigration office that need answering on time.",
                  f"{E} · work", "Individual Therapy",
                  read=("/en/blog/auslanderbehorde-stress-germany/", "Read: Ausländerbehörde Stress"), lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. Berliner Krisendienst ({num('030 390 63 00')}) and Telefonseelsorge ({num('0800 111 0 111')}) answer 24/7.")
        + f'    {src([(BER_KRISE, "Berlin.de"), (TS_DE, "Hamburg.de: national crisis lines")])}\n'
        + reading("More to read", [
            ("/en/blog/loneliness-in-berlin/", "Loneliness in Berlin: When the City Is Full but You Have No One"),
            ("/en/blog/stress-learning-german/", "Stress Learning German? Why It Wears You Out and How to Keep Going"),
        ], lang="en")
        + de_others("berlin", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/berlin/index.html",
    "description": "Farsi-speaking therapist for Iranians in Berlin: 45-minute online sessions in Farsi or English, no Hausarzt referral or Krankenkasse queue. For loneliness, work and permits, and relationships. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Berlin",
    "tagline": "In a city where many live alone, you don't have to talk alone.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for loneliness, relationships and work",
                   "p": "Psychotherapists working with ACT and EFT, analytic therapy and relationships. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 2, 3],
    "faq_h2": "Common questions from Berlin",
    "faqs": [
        {"q": "What times can I book from Berlin?",
         "a": "Whenever suits you. When you book, we set the session in Berlin time."},
        {"q": "Can I see you while I wait for a Krankenkasse place?",
         "a": "Yes. Many people use the waiting months for sessions in Farsi. Once local therapy starts, it helps if both therapists know."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Will my Krankenkasse reimburse sessions?",
         "a": "Usually not, because our therapists are licensed in Iran. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it's processed within 72 hours."},
    ],
    "cta": {"eb": "From Berlin", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Berlin. We'll suggest a therapist who knows that kind of thing."},
}

PAGES = [fa, en]
