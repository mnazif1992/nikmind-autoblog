from de_common import *

S = "صفحه شهر هامبورگ"
fa_sections = (
    section("city", head(
        "هامبورگ · آلمان",
        "روانشناس ایرانی در هامبورگ: جامعه‌ای قدیمی، نسل‌هایی که با هم فرق دارند",
        "اگر در هامبورگ زندگی می‌کنی، می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ فردی، زوجی یا خانوادگی، بدون ارجاع و در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("بیش از دوازده هزار نفر با پاسپورت ایرانی", [
                "آخر ۲۰۲۵، طبق آمار اداره‌ی آمار شمال، ۱۲٬۲۷۱ نفر با تابعیت ایرانی در هامبورگ زندگی می‌کردند. "
                "کسانی که تابعیت آلمان گرفته‌اند در این عدد نیستند؛ فقط در ۲۰۲۵، ۸۶۵ ایرانی در هامبورگ شهروند آلمان شدند و ایرانی‌ها چهارمین گروه تازه‌شهروندان شهر بودند."],
                n=1, sources=[(HH_POP, "Statistikamt Nord، ۲۰۲۶"), (HH_NAT, "Statistikamt Nord، تابعیت ۲۰۲۵")]),
            card("از انبارهای فرش تا خانه‌های امروز", [
                "بعد از تأسیس بندر آزاد هامبورگ در ۱۸۸۸، بازرگانان ایرانی در انبارهای اشپایشراشتات مستقر شدند و تجارت فرش را راه انداختند. "
                "برای همین بعضی خانواده‌های ایرانی هامبورگ سه یا چهار نسل است که اینجا هستند و کنارشان تازه‌واردهایی هستند که همین چند سال پیش آمده‌اند."],
                n=2, sources=[(HH_CARPET, "Key Documents of German-Jewish History، نمایشگاه یهودیان ایرانی هامبورگ")]),
        ])
        + clock_block("Europe/Berlin", "هامبورگ"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-gen", head(
        "از نگاه یک روان‌درمانگر",
        "وقتی «جامعه‌ی ایرانی» یک جامعه نیست",
        None, small=True)
        + prose([
            "در شهری که ایرانی زیاد دارد، انتظار می‌رود کسی تنها نماند. ولی جامعه‌ی ایرانی هامبورگ لایه‌لایه است: خانواده‌هایی که نسل‌ها پیش آمده‌اند و کسب‌وکار خانوادگی دارند، "
            "کسانی که دهه‌ی شصت و هفتاد آمدند، و تازه‌واردهایی که هنوز با زبان و اداره‌ها درگیرند. این گروه‌ها همیشه همدیگر را نمی‌فهمند.",
            "تازه‌وارد گاهی حس می‌کند جمع قدیمی‌ها با چشم ارزیابی نگاهش می‌کند؛ قدیمی‌ها گاهی حس می‌کنند کسی تجربه‌ی سال‌های سختشان را نمی‌بیند. "
            "در خانه‌ها هم همین شکاف پیداست: پدری که مغازه یا شرکت را با زحمت ساخته و انتظار دارد پسر یا دخترش ادامه‌اش دهد، و فرزندی که در هامبورگ بزرگ شده و راه دیگری می‌خواهد.",
            "این‌ها بحران نیستند، ولی اگر حرفشان زده نشود، سال‌ها زیر پوست خانواده می‌مانند. جلسه‌ی خانوادگی یا زوجی به فارسی جایی است که هر نسل بتواند به زبان خودش حرف بزند.",
        ])
        + topics([
            topic("i-briefcase", "tone-sand", "کسب‌وکار خانوادگی",
                  "وقتی کار و خانواده یکی است، دعوای سر کار به سفره‌ی شام می‌رسد و جانشینی به یک سؤال عاطفی تبدیل می‌شود، نه فقط مالی.",
                  f"{S} · خانواده", "درمان فردی"),
            topic("i-baby", "tone-peach", "نوجوانی بین دو فرهنگ",
                  "در مدرسه آلمانی است، در خانه از او انتظار ایرانی‌بودن دارند. درمانگرهای کودک و نوجوان ما با پدر و مادر هم کار می‌کنند.",
                  f"{S} · نوجوان", "کودک و نوجوان",
                  read=("/blog/bilingual-children/", "بخوان: کودک دوزبانه در خانواده‌ی ایرانی مهاجر")),
            topic("i-heart-handshake", "tone-coral", "زوج‌هایی از دو نسل مهاجرت",
                  "یکی در هامبورگ بزرگ شده و دیگری تازه از ایران آمده. عشق هست، ولی تصویرشان از خانواده، پول و خانواده‌ی همسر یکی نیست.",
                  f"{S} · زوج", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-iranians-abroad/", "بخوان: زوج‌درمانی آنلاین به فارسی")),
        ]))
    + section("city-help", head(
        "کمک در هامبورگ",
        "خط بحران شهر شب‌ها و آخر هفته‌ها جواب می‌دهد",
        None)
        + cards([
            card("Hamburgisches Krisentelefon", [
                f"برای ساکنان بزرگسال هامبورگ: {num('040 428 11 3000')}. دوشنبه تا پنج‌شنبه ۱۷ تا ۲۳:۳۰، از جمعه ساعت ۱۷ تا صبح شنبه، و از شنبه ساعت ۱۰ تا صبح یکشنبه جواب می‌دهد. "
                "خارج از این ساعت‌ها Telefonseelsorge شبانه‌روزی است."],
                icon="i-phone", sources=[(HH_KRISE, "Hamburg.de، کمک در بحران")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "جلسه‌ی خانوادگی و زوجی هم آنلاین ممکن است. درمانگرهای ما در تهران‌اند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ "
                "می‌توانید کنار هم جلوی یک صفحه بنشینید یا هر کدام از جای خودتان وصل شوید."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('112')} تماس بگیر. Telefonseelsorge با {num('0800 111 0 111')} یا {num('116 123')} شبانه‌روز جواب می‌دهد.")
        + f'    {src([(TS_DE, "Hamburg.de")])}\n'
        + reading("برای خواندن", [
            ("/blog/marriage-counseling-iranians-abroad/", "مشاوره ازدواج برای ایرانیان خارج از کشور: زوج‌درمانی آنلاین به فارسی"),
            ("/blog/bilingual-children/", "کودک دوزبانه در خانواده‌ی ایرانی مهاجر: زبان، هویت و نگرانی‌های پدر و مادر"),
            ("/blog/culture-shock-germany/", "شوک فرهنگی در آلمان: چیزهایی که ایرانی‌ها را غافلگیر می‌کند و اثرش روی روان"),
        ])
        + de_others("hamburg"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "mohammadreza-mohseni", "fatemeh-abazari", "atefeh-mohammadi", "zahra-rezazadeh", "sareh-askari"]

fa = {
    "path": "cities/hamburg/index.html",
    "description": "روانشناس ایرانی در هامبورگ: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی برای فرد، زوج و خانواده. برای شکاف نسل‌ها، کسب‌وکار خانوادگی و نوجوان بین دو فرهنگ. Hamburgisches Krisentelefon و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هامبورگ",
    "tagline": "هر نسل، به زبان خودش.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است؛ فردی، زوجی یا خانوادگی. ارجاع لازم نیست و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "درمانگرهایی برای خانواده، زوج و نوجوان",
                   "p": "زوج‌درمانگر، مشاور خانواده، درمانگر کودک و نوجوان، روان‌درمانگر و روانپزشک. فهرست کامل در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 2, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از هامبورگ",
    "faqs": [
        {"q": "از هامبورگ چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت هامبورگ هماهنگ می‌کنیم."},
        {"q": "جلسه‌ی خانوادگی با پدر و مادر و فرزند هم آنلاین ممکن است؟",
         "a": "بله. می‌شود همه جلوی یک صفحه بنشینید یا هر کدام از جای خودتان وصل شوید. درمانگر در گفت‌وگوی اول کمک می‌کند ببینید کدام شکل برای شما بهتر است."},
        {"q": "فرزندم آلمانی راحت‌تر حرف می‌زند. مشکلی نیست؟",
         "a": "در جلسه می‌شود فارسی و انگلیسی حرف زد. اگر نوجوان انگلیسی را راحت‌تر می‌داند، موقع رزرو بگو تا درمانگری پیشنهاد شود که جلسه‌ی انگلیسی دارد."},
        {"q": "Krankenkasse هزینه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود بیمه است."},
    ],
    "cta": {"eb": "از هامبورگ", "h2": "از یک گفت‌وگوی رایگان شروع کن",
            "p": "بگو موضوع خودت است، رابطه، یا خانواده؛ در ۲۰ دقیقه درمانگر مناسب پیشنهاد می‌شود."},
}

# ---------------------------------------------------------------- English
E = "City page Hamburg (EN)"
en_sections = (
    section("city", head(
        "Hamburg · Germany",
        "Farsi-speaking therapy in Hamburg, for an Iranian community that goes back to 1888",
        "Individual, couples and family sessions online, 45 minutes, in Farsi or English, with no referral needed and at a time that suits you.",
        eyebrow_icon="i-map-pin")
        + prose([
            "At the end of 2025, 12,271 people with Iranian citizenship lived in Hamburg, and that figure leaves out everyone who has since become German: 865 Iranians were naturalised in Hamburg in 2025 alone. "
            "Iranian merchants have been here since the free port opened in 1888 and they set up the carpet trade in the Speicherstadt warehouses.",
            "So many Hamburg families are now in their third or fourth generation. If you grew up here, you may be the one expected to take over the family business, "
            "or the one translating between parents and the German school, or the partner in a mixed couple trying to explain what \"family\" means in your house. "
            "Our English-speaking therapists work with exactly these in-between places.",
        ])
        + f'    {src([(HH_POP, "Statistikamt Nord, 2026"), (HH_NAT, "Statistikamt Nord, naturalisations 2025"), (HH_CARPET, "Key Documents of German-Jewish History")])}\n'
        + clock_block("Europe/Berlin", "Hamburg", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Hamburg",
        "The city's crisis line covers evenings and weekend nights",
        None)
        + cards([
            card("Hamburgisches Krisentelefon", [
                f"For adults living in Hamburg: {num('040 428 11 3000')}. Monday to Thursday 5 pm to 11:30 pm, Friday 5 pm to Saturday 7:30 am, and Saturday 10 am to Sunday 7:30 am. "
                "Telefonseelsorge is available 24/7 outside those hours."],
                icon="i-phone", lang="en", sources=[(HH_KRISE, "Hamburg.de")]),
            ours_card("Family and couples sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. Family and couples sessions work online too: "
                "sit together in front of one screen, or join from different places."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-briefcase", "tone-sand", "Taking over the family business",
                  "When work and family are the same thing, an argument at the office follows you to dinner, and succession becomes an emotional question as much as a financial one.",
                  f"{E} · family business", "Individual Therapy", lang="en"),
            topic("i-baby", "tone-peach", "Teenagers between two cultures",
                  "German at school, expected to be Iranian at home. Our child and adolescent therapists work with parents too.",
                  f"{E} · teens", "Child & Adolescent", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. Telefonseelsorge answers 24/7 on {num('0800 111 0 111')} or {num('116 123')}.")
        + f'    {src([(TS_DE, "Hamburg.de")])}\n'
        + reading("More to read", [
            ("/en/blog/bilingual-children/", "Raising Bilingual Children in an Iranian Family Abroad: Language, Identity and Common Worries"),
            ("/en/blog/marriage-counseling-iranians-abroad/", "Farsi Speaking Marriage Counselor: Online Couples Therapy for Iranians Abroad"),
        ], lang="en")
        + de_others("hamburg", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/hamburg/index.html",
    "description": "Farsi-speaking therapist for Iranians in Hamburg: 45-minute online sessions in Farsi or English for individuals, couples and families. For generation gaps, family businesses and teens between two cultures. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Hamburg",
    "tagline": "Every generation, in its own language.",
    "subtitle": "Video sessions of 45 minutes for individuals, couples or families. No referral needed, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Therapists for families, couples and teens",
                   "p": "A couples therapist, a family counsellor, a child and adolescent therapist, a psychotherapist and a psychiatrist. The full list is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 2, 4],
    "faq_h2": "Common questions from Hamburg",
    "faqs": [
        {"q": "What times can I book from Hamburg?",
         "a": "Whenever suits you. When you book, we set the session in Hamburg time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can we do a family session with parents and a teenager online?",
         "a": "Yes. You can sit together or join separately. The therapist will help you work out which set-up suits your family in the first conversation."},
        {"q": "Will my Krankenkasse pay?",
         "a": "Usually not, because our therapists are licensed in Iran. If your insurer asks, we can write a letter and session certificates; whether they accept them is up to them."},
    ],
    "cta": {"eb": "From Hamburg", "h2": "Start with a free conversation",
            "p": "Tell us whether it's you, your relationship or your family. In 20 minutes we'll suggest the right therapist."},
}

PAGES = [fa, en]
