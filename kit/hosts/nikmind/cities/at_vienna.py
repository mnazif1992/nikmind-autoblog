from de_common import *

S = "صفحه شهر وین"
fa_sections = (
    section("city", head(
        "وین · اتریش",
        "روانشناس ایرانی در وین: شهر خوش‌زندگی، با مردمی که دیر گرم می‌شوند",
        "از وین می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع پزشک و بدون صف Kassenplatz، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("کیفیت زندگی بالا، دوستی سخت", [
                "وین سال‌هاست در رتبه‌بندی‌های کیفیت زندگی بالاست. ولی در نظرسنجی سالانه‌ی InterNations در ۲۰۲۲، وین در شاخص دوستانه‌بودن مردم آخرین شهر فهرست بود: "
                "۴۶ درصد خارجی‌های ساکن وین گفتند مردم با خارجی‌ها رفتار غیردوستانه‌ای دارند؛ میانگین جهانی ۱۸ درصد بود.",
                "برای ایرانی‌ای که به گرمای جمع عادت دارد، این سردی اول به حساب «فرهنگ» گذاشته می‌شود، و بعد آرام‌آرام به حساب خودش: «لابد من مشکلی دارم.»"],
                icon="i-users", sources=[(VIE_FRIENDLY, "The Local Austria، InterNations ۲۰۲۲")]),
            card("شهری که گذرگاه بود", [
                "از ۲۰۰۰ تا امسال، بیش از ۳۳ هزار نفر از اقلیت‌های دینی ایران از مسیر وین برای اسکان در آمریکا گذشتند. این برنامه در بهمن ۱۴۰۴ بسته شد. "
                "خیلی از خانواده‌های ایرانی وین هنوز کسی را دارند که در این مسیر جا مانده، یا خودشان ماه‌ها در وین منتظر مانده‌اند و بعد ماندگار شده‌اند."],
                icon="i-globe", sources=[(VIE_LAUTENBERG, "HIAS، بهمن ۱۴۰۴")]),
        ])
        + clock_block("Europe/Vienna", "وین"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "کمک در وین",
        "از ۱۴۰۴، درمان روانشناسی بالینی با بیمه رایگان شد",
        "این خبر خوبی است و ارزش دارد بدانی.")
        + cards([
            card("Kassenplatz برای درمان روانشناسی بالینی", [
                "از اواخر ژانویه‌ی ۲۰۲۶ درمان روانشناسی بالینی در اتریش با بیمه‌ی دولتی و بدون هزینه ارائه می‌شود و ثبت‌نامش از طریق سکوی psyhelp است. "
                "در وین ۱۴۵ روانشناس در این برنامه‌اند و در صد روز اول حدود ۲٬۲۵۰ نفر ثبت‌نام کردند. ده جلسه‌ی اول نیاز به تأیید بیمه ندارد و فعلاً انتظار تا شروع درمان حداکثر چهار هفته است."],
                n=1, sources=[(VIE_KASSE, "ORF Wien، اردیبهشت ۱۴۰۵")]),
            card("خط شبانه‌روزی PSD", [
                f"Sozialpsychiatrischer Notdienst وین برای بحران‌های جدی روانی شبانه‌روز جواب می‌دهد: {num('01 31330')}. "
                f"مرکز مداخله در بحران (Kriseninterventionszentrum) هم روزهای کاری با {num('01 406 95 95')} در دسترس است."],
                n=2, sources=[(VIE_PSD, "PSD Wien، خرداد ۱۴۰۵"), (VIE_KIZ, "Kriseninterventionszentrum")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "اگر می‌خواهی به زبان خودت حرف بزنی، یا درمان آلمانی برایت هنوز سنگین است، جلسه‌ی آنلاین فارسی کنار گزینه‌های محلی هست. "
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. ÖGK هزینه‌ی جلسه را نمی‌دهد."],
                f"{S} · راه‌ها"),
        ])
        + topics([
            topic("i-users", "tone-mint", "تنهایی در شهر آرام",
                  "همه‌چیز سر جایش است، از مترو تا بیمه. ولی کسی نیست که بدون وقت قبلی در خانه‌ات را بزند.",
                  f"{S} · تنهایی", "روان‌شناسی مهاجرت",
                  read=("/blog/loneliness-after-immigration/", "بخوان: تنهایی بعد از مهاجرت")),
            topic("i-moon", "tone-powder", "سوگ و دلتنگی از دور",
                  "عزیزی در ایران بیمار است یا از دست رفته و تو نمی‌توانی آنجا باشی. سوگی که مراسم ندارد، راحت تمام نمی‌شود.",
                  f"{S} · سوگ", "درمان فردی",
                  read=("/blog/homesickness-family-after-immigration/", "بخوان: دلتنگی خانواده بعد از مهاجرت")),
            topic("i-baby", "tone-peach", "بچه‌ای که آلمانیِ اتریشی حرف می‌زند",
                  "در مدرسه یک زبان، در خانه زبانی دیگر. درمانگرهای کودک و نوجوان ما با پدر و مادر هم کار می‌کنند.",
                  f"{S} · کودک", "کودک و نوجوان",
                  read=("/blog/bilingual-children/", "بخوان: کودک دوزبانه")),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('112')} تماس بگیر. PSD وین ({num('01 31330')}) و Telefonseelsorge ({num('142')}) شبانه‌روز جواب می‌دهند.")
        + f'    {src([(VIE_KIZ, "Kriseninterventionszentrum، شماره‌های اضطراری")])}\n'
        + reading("برای خواندن", [
            ("/blog/loneliness-after-immigration/", "تنهایی بعد از مهاجرت: چرا سراغت می‌آید و چه کمکی می‌کند"),
            ("/blog/stress-learning-german/", "فشار یادگیری زبان آلمانی: وقتی در زبان تازه حس می‌کنی دوباره بچه شده‌ای"),
            ("/blog/homesickness-family-after-immigration/", "دلتنگی خانواده بعد از مهاجرت: چرا گاهی شدیدتر می‌شود و چه کمکی می‌کند"),
        ])
        + others("شهرها و کشورهای نزدیک", [("/countries/austria/", "روانشناس ایرانی در اتریش"), ("/cities/munich/", "مونیخ"), ("/cities/zurich/", "زوریخ"),
                                          ("/cities/berlin/", "برلین"), ("/countries/germany/", "آلمان"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "zahra-rezazadeh", "elham-shariati", "negin-milani", "fariba-kamali"]

fa = {
    "path": "cities/vienna/index.html",
    "description": "روانشناس ایرانی در وین: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و صف Kassenplatz. برای تنهایی، سوگ از دور و کودک دوزبانه. Kassenplatz روانشناسی بالینی، PSD وین و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از وین",
    "tagline": "در شهری که دیر گرم می‌شود، جایی برای حرف زدن.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع نمی‌خواهد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای تنهایی، سوگ و خانواده",
                   "p": "روان‌درمانگر، درمانگر تحلیلی، روانشناس بالینی و درمانگر کودک و نوجوان. دکتر نیک‌دانش و دکتر رضازاده جلسه‌ی انگلیسی هم دارند.",
                   "pick": PICK},
    "reviews": [0, 1, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از وین",
    "faqs": [
        {"q": "از وین چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت وین هماهنگ می‌کنیم."},
        {"q": "حالا که درمان روانشناسی در اتریش رایگان شده، چرا با شما جلسه بگیرم؟",
         "a": "اگر آلمانی‌ات برای حرف زدن از احساسات کافی است و جای خالی پیدا کردی، گزینه‌ی محلی خیلی خوب است. جلسه‌ی فارسی برای وقتی است که می‌خواهی به زبان خودت حرف بزنی؛ می‌شود هر دو را هم‌زمان داشت."},
        {"q": "ÖGK هزینه‌ی جلسه را برمی‌گرداند؟",
         "a": "نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه یا کارفرما مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "تخفیف دانشجویی دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "بعد از جلسه‌ی اول، مجبورم ادامه بدهم؟",
         "a": "نه. اگر درمانگر به دلت ننشست، بی‌هزینه عوضش می‌کنیم؛ اگر هم بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از وین", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در وین چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع آشناست."},
}

# ---------------------------------------------------------------- English
E = "City page Vienna (EN)"
en_sections = (
    section("city", head(
        "Vienna · Austria",
        "A Farsi-speaking therapist in Vienna, a liveable city that's slow to warm up",
        "Online sessions of 45 minutes in Farsi or English, with no referral and no wait for a Kassenplatz, at a time that suits you.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Vienna does well on quality of life, but in InterNations' 2022 survey it came last for friendliness: 46% of foreign residents said locals were unfriendly towards foreigners, against 18% worldwide. "
            "If you grew up between an Iranian family's warmth and Austrian reserve, you probably know both sides of that.",
            "Vienna was also, for 25 years, the waiting room for Iranian religious minorities heading to the US: more than 33,000 people passed through before the programme closed in February 2026. "
            "Some families stayed; some are still separated.",
        ])
        + f'    {src([(VIE_FRIENDLY, "The Local Austria, 2022"), (VIE_LAUTENBERG, "HIAS, Feb 2026")])}\n'
        + clock_block("Europe/Vienna", "Vienna", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Vienna",
        "Free clinical psychology is new in 2026",
        None)
        + cards([
            card("Clinical psychology on the Kasse", [
                "Since late January 2026, clinical-psychological treatment is free on Austrian statutory insurance, booked through psyhelp. Vienna has 145 psychologists in the scheme; "
                "about 2,250 people registered in the first 100 days, the first ten sessions need no approval, and the wait is currently up to four weeks."],
                icon="i-check-circle", lang="en", sources=[(VIE_KASSE, "ORF Wien, May 2026")]),
            card("PSD Vienna, 24/7", [
                f"The Sozialpsychiatrischer Notdienst answers around the clock: {num('01 31330')}. The Kriseninterventionszentrum is on {num('01 406 95 95')} on weekdays."],
                icon="i-phone", lang="en", sources=[(VIE_PSD, "PSD Wien"), (VIE_KIZ, "Kriseninterventionszentrum")]),
            ours_card("Sessions with NikMind", [
                "If you'd rather talk in Farsi, or in English with someone who knows Iranian families, online sessions sit alongside local options. "
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council; ÖGK won't pay for sessions."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-moon", "tone-powder", "Grief at a distance",
                  "Someone you love in Iran is ill, or has died, and you can't be there. Grief without a funeral to go to tends to stay open longer.",
                  f"{E} · grief", "Individual Therapy",
                  read=("/en/blog/homesickness-family-after-immigration/", "Read: Homesickness Abroad"), lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. PSD Vienna ({num('01 31330')}) and Telefonseelsorge ({num('142')}) answer 24/7.")
        + f'    {src([(VIE_KIZ, "Kriseninterventionszentrum: emergency numbers")])}\n'
        + reading("More to read", [
            ("/en/blog/loneliness-after-immigration/", "Loneliness After Moving Abroad: Why It Happens and What Helps"),
            ("/en/blog/bilingual-children/", "Raising Bilingual Children in an Iranian Family Abroad: Language, Identity and Common Worries"),
        ], lang="en")
        + others("Nearby", [("/en/countries/austria/", "Farsi-speaking therapists in Austria"), ("/en/cities/munich/", "Munich"), ("/en/cities/zurich/", "Zurich"),
                            ("/en/cities/berlin/", "Berlin"), ("/en/countries/germany/", "Germany"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/vienna/index.html",
    "description": "Farsi-speaking therapist for Iranians in Vienna: 45-minute online sessions in Farsi or English, no referral or Kassenplatz wait. For loneliness, grief from a distance and bilingual children. Free clinical psychology on the Kasse, PSD Vienna and a free first conversation.",
    "h1_sub": "Online sessions in Farsi, from Vienna",
    "tagline": "In a city that's slow to warm up, somewhere to talk.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for loneliness, grief and family",
                   "p": "A psychotherapist, an analytic therapist, a clinical psychologist and a child and adolescent therapist. Dr. Nikdanesh and Dr. Rezazadeh also hold sessions in English.",
                   "pick": PICK},
    "reviews": [0, 1, 4],
    "faq_h2": "Common questions from Vienna",
    "faqs": [
        {"q": "What times can I book from Vienna?",
         "a": "Whenever suits you. When you book, we set the session in Vienna time."},
        {"q": "Clinical psychology is free in Austria now. Why see you?",
         "a": "If your German works for talking about feelings and you find a place, the local option is a very good one. Sessions with us are for when you want to talk in Farsi, or with someone who knows Iranian families; you can have both."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Will ÖGK reimburse sessions?",
         "a": "No, because our therapists are licensed in Iran. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
    ],
    "cta": {"eb": "From Vienna", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Vienna. We'll suggest a therapist who knows that kind of thing."},
}

PAGES = [fa, en]
