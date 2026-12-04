from nord_common import *

S = "صفحه شهر گوتنبرگ"
fa_sections = (
    section("city", head(
        "گوتنبرگ · سوئد",
        "روانشناس ایرانی در گوتنبرگ، شهری که ایرانی‌هایش از استکهلم بیشترند",
        "از گوتنبرگ، مولندال یا کونگسباکا می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع vårdcentral، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("۱۳٬۳۳۲ در برابر ۱۲٬۴۱۹", [
                "خیلی‌ها فکر می‌کنند بزرگ‌ترین جمع ایرانی سوئد در شهر استکهلم است. آمار SCB چیز دیگری می‌گوید: آخر ۲۰۲۵ در کمون گوتنبرگ ۱۳٬۳۳۲ نفر متولد ایران زندگی می‌کردند و در کمون استکهلم ۱۲٬۴۱۹ نفر. "
                "سال ۲۰۰۰ هم همین‌طور بود: ۹٬۴۱۸ در برابر ۸٬۴۰۵."],
                n=1, sources=[(SCB_2025, "SCB، جدول TAB6646"), (SCB_2000, "SCB، سال ۲۰۰۰")]),
            card("جامعه‌ای که جا افتاده", [
                "رشد گوتنبرگ آرام‌تر از استکهلم بوده؛ یعنی بخش بزرگی از ایرانی‌های این شهر سال‌هاست اینجا هستند، بچه‌هایشان اینجا بزرگ شده‌اند و حالا خودشان پدر و مادرند. "
                "از نگاه یک درمانگر، دغدغه‌ی چنین جمعی کمتر «تازه رسیده‌ام» است و بیشتر سؤال‌های میان‌سالی: رابطه‌ای که بعد از بیست سال خسته شده، نوجوانی که به زبان دیگری فکر می‌کند، و این‌که «حالا که ماندیم، چه ساخته‌ایم؟»"],
                n=2),
        ])
        + clock_block("Europe/Stockholm", "گوتنبرگ"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-pressure", head(
        "شهر ولوو",
        "وقتی «پروژه‌ات تمام شد» یعنی کارت تمام شد",
        None)
        + prose([
            "ستاد Volvo Cars و بیشتر بخش‌های توسعه‌ی محصول، بازاریابی و اداری‌اش در گوتنبرگ است. خرداد ۱۴۰۴ شرکت اعلام کرد حدود سه هزار موقعیت را کم می‌کند: "
            "حدود ۱٬۲۰۰ شغل اداری در سوئد و نزدیک هزار نقش که دست مشاوران قراردادی بود، و بیشترِ این مشاوران هم در سوئد کار می‌کردند.",
            "بخشی از مهندس‌های گوتنبرگ از طریق شرکت‌های مشاوره روی پروژه‌های همین صنعت کار می‌کنند. زندگی مشاور قراردادی ریتم خودش را دارد: "
            "هر چند ماه یک پروژه، و همیشه این سؤال که بعدی کی و کجاست. وقتی پروژه بسته می‌شود، کسی رسماً «اخراج» نشده، ولی تو فردا جایی برای رفتن نداری؛ "
            "و توضیح دادنش به خانواده‌ای که در ایران فکر می‌کند «در ولوو کار می‌کنی» سخت‌تر از خود اتفاق است.",
        ])
        + f'    {src([(VOLVO_PR, "Volvo Cars، اطلاعیه‌ی خرداد ۱۴۰۴"), (VOLVO_HQ, "Volvo Cars، محل ستاد و بخش‌ها")])}\n'
        + topics([
            topic("i-briefcase", "tone-sand", "بین دو پروژه",
                  "روزهای بی‌کاری که اسمش «bench» است، و حسی که آرام‌آرام از «منتظرم» به «به درد نمی‌خورم» می‌رسد. می‌شود این دو را از هم جدا کرد.",
                  f"{S} · کار", "درمان فردی"),
            topic("i-users", "tone-mint", "زوجی که بیست سال است اینجاست",
                  "بچه‌ها بزرگ شده‌اند و حالا دو نفر در خانه مانده‌اند که مدت‌هاست فقط درباره‌ی بچه‌ها حرف زده‌اند. زوج‌درمانی به فارسی برای پیدا کردن دوباره‌ی همدیگر.",
                  f"{S} · زوج", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-iranians-abroad/", "بخوان: مشاوره ازدواج برای ایرانیان خارج")),
            topic("i-heart", "tone-powder", "دوستی‌ای که دیر شکل می‌گیرد",
                  "همکار سوئدی سال‌هاست مهربان است ولی هیچ‌وقت تو را به خانه‌اش دعوت نکرده. این را با «من مشکل دارم» یکی نگیر.",
                  f"{S} · تنهایی", "درمان فردی",
                  read=("/blog/making-friends-in-sweden/", "بخوان: دوست پیدا کردن در سوئد")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در گوتنبرگ",
        "شب و آخر هفته، Östra باز است",
        None)
        + cards([
            card("اورژانس روانپزشکی Östra", [
                "اورژانس روانپزشکی بیمارستان Östra (Sahlgrenska) شبانه‌روز و همه‌ی روزهای هفته به بزرگسالان ۱۸ سال به بالا خدمت می‌دهد. "
                f"اگر مطمئن نیستی باید بروی یا نه، اول با {num('1177')} تماس بگیر."],
                icon="i-phone", sources=[(GBG_AKUT, "1177 Västra Götaland")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "در شهری که ایرانی‌ها زیادند، پیدا کردن کسی که فارسی بفهمد ولی آشنای آشنا نباشد کار ساده‌ای نیست. درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. "
                "منطقه هزینه را نمی‌دهد، ولی جلسه معمولاً از جلسه‌ی خصوصی بی‌پوشش در گوتنبرگ ارزان‌تر است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('112')} را بگیر. Mind Självmordslinjen با {num('90101')} و Hjälplinjen با {num('90390')} هر دو شبانه‌روزی‌اند.")
        + f'    {src([(SE_MIND, "Mind"), (SE_LINES, "Karolinska Institutet، فهرست خطوط کمک")])}\n'
        + reading("برای خواندن", [
            ("/blog/making-friends-in-sweden/", "دوست پیدا کردن در سوئد: وقتی دعوتی که منتظرش هستی نمی‌رسد"),
            ("/blog/bilingual-children/", "کودک دوزبانه در خانواده‌ی ایرانی مهاجر: زبان، هویت و نگرانی‌های پدر و مادر"),
        ])
        + near("gothenburg", ["se", "no", "dk"], "شهرهای دیگر سوئد و نزدیک‌ها"))
)

PICK = ["meysam-nikdanesh", "nima-khazri", "mohammadreza-mohseni", "farimah-farhangi", "fatemeh-shabani"]

fa = {
    "path": "cities/gothenburg/index.html",
    "description": "روانشناس ایرانی در گوتنبرگ: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع vårdcentral. برای فشار کار مشاوره‌ای و تعدیل‌ها، رابطه‌ی زوج‌های قدیمی و دوستی‌های دیرجوش. اورژانس Östra و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از گوتنبرگ",
    "tagline": "فارسی‌زبان، ولی بیرون از حلقه‌ی آشناهای گوتنبرگ.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند و ارجاع لازم ندارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای کار، رابطه و میان‌سالی",
                   "p": "روان‌درمانگر، زوج‌درمانگر، درمانگر تحلیلی و روانشناس بالینی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 2, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از گوتنبرگ",
    "faqs": [
        {"q": "از گوتنبرگ چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت گوتنبرگ هماهنگ می‌کنیم."},
        {"q": "در گوتنبرگ همه همدیگر را می‌شناسند؛ از کجا مطمئن باشم حرفم جایی نمی‌رود؟",
         "a": "درمانگرهای ما در تهران‌اند و در حلقه‌ی آشناهای تو نیستند. جلسه‌ها ضبط نمی‌شوند، روی Google Meet برگزار می‌شوند و یادداشت‌ها فقط دست درمانگر است."},
        {"q": "پروژه‌ام تمام شده و هنوز کار تازه ندارم؛ جلسه در این فاصله کمک می‌کند؟",
         "a": "می‌تواند کمک کند تا این دوره را بدون فروریختن اعتمادبه‌نفس بگذرانی: خواب، روزهای بی‌برنامه، حرف زدن با خانواده و تصمیم درباره‌ی قدم بعدی."},
        {"q": "پسرم نوجوان است و فارسی را فقط می‌فهمد؛ درمانگر کودک و نوجوان دارید؟",
         "a": "بله. درمانگرهای کودک و نوجوان ما با خود نوجوان و با پدر و مادر کار می‌کنند. اگر نوجوان راحت‌تر انگلیسی حرف می‌زند، موقع رزرو بگو."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از گوتنبرگ", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در گوتنبرگ چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Gothenburg (EN)"
en_sections = (
    section("city", head(
        "Gothenburg · Sweden",
        "A Farsi-speaking therapist in Gothenburg, Sweden's most Iranian city",
        "From Gothenburg, Mölndal or Kungsbacka, NikMind offers 45-minute online sessions in Farsi or English with no referral, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Measured by municipality, Gothenburg, not Stockholm, has Sweden's largest Iran-born population: 13,332 people at the end of 2025 against 12,419 in Stockholm, according to SCB. "
            "It has been that way since at least 2000. Plenty of people who grew up here as children of those first arrivals are now raising children of their own.",
            "Being part of a large, settled community has its comforts. It can also mean that finding someone who understands Farsi but sits outside your circle is harder than it sounds.",
        ])
        + f'    {src([(SCB_2025, "SCB, table TAB6646"), (SCB_2000, "SCB, 2000")])}\n'
        + clock_block("Europe/Stockholm", "Gothenburg", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-pressure", head(
        "Work in a Volvo town",
        "When the assignment ends",
        None)
        + cards([
            card("3,000 roles, many of them consultants", [
                "In May 2025 Volvo Cars, whose head office and R&D are mainly in Gothenburg, announced about 3,000 fewer positions: roughly 1,200 jobs in Sweden and about 1,000 roles held by consultants, most of them Sweden-based.",
                "Consultants rarely get 'fired'. The project just ends, and with it the routine, the colleagues and the sense of being useful. If that has happened to you, it can feel like a private failure. It usually isn't."],
                icon="i-briefcase", lang="en", sources=[(VOLVO_PR, "Volvo Cars, May 2025"), (VOLVO_HQ, "Volvo Cars")]),
            card("Mixed couples, twenty years in", [
                "Kids grown, two people left at the kitchen table, one Swedish and one Iranian, both tired. Couples sessions in English work well when only one of you speaks Farsi."],
                icon="i-users", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. The psychiatric emergency unit at Östra Hospital is open 24/7 for adults; call {num('1177')} if you're unsure where to go. "
                 f"Mind's suicide line ({num('90101')}) answers day and night in Swedish or English.")
        + f'    {src([(GBG_AKUT, "1177 Västra Götaland"), (SE_LINES_EN, "UNHCR Sweden")])}\n'
        + cards([ours_card("Sessions with NikMind", [
            "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so the region won't pay. "
            "One session usually costs less than an uncovered private one in Gothenburg."],
            f"{E} · options", lang="en")])
        + reading("More to read", [
            ("/en/blog/making-friends-in-sweden/", "Making Friends in Sweden: When the Invitation Never Comes"),
            ("/en/blog/marriage-counseling-iranians-abroad/", "Farsi Speaking Marriage Counselor: Online Couples Therapy for Iranians Abroad"),
        ], lang="en")
        + near("gothenburg", ["se", "no", "dk"], "More in Sweden and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/gothenburg/index.html",
    "description": "Farsi-speaking therapist in Gothenburg: 45-minute online sessions in Farsi or English, no referral. For consultants between projects, long marriages and a big community where everyone knows everyone. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Gothenburg",
    "tagline": "Someone who speaks Farsi, outside your Gothenburg circle.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for work, couples and midlife",
                   "p": "A psychotherapist, a couples therapist, an analytic therapist and a clinical psychologist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 2, 4],
    "faq_h2": "Common questions from Gothenburg",
    "faqs": [
        {"q": "What times can I book from Gothenburg?",
         "a": "Whenever suits you. When you book, we set the session in Swedish time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Everyone knows everyone here. How private is this?",
         "a": "Your therapist works in Tehran, well outside your circle. Sessions aren't recorded, they run on Google Meet, and notes stay with your therapist."},
        {"q": "My consulting project ended and I haven't found the next one. Can sessions help?",
         "a": "They can help you get through the gap without losing your footing: sleep, structure, what to tell family, and how to decide what comes next."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Changing therapist is free; just say so. If you'd like a refund for a session, it goes through within 72 hours."},
    ],
    "cta": {"eb": "From Gothenburg", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Gothenburg. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
