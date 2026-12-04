from nord_common import *

S = "صفحه شهر کپنهاگ"
fa_sections = (
    section("city", head(
        "کپنهاگ · دانمارک",
        "روانشناس ایرانی در کپنهاگ، برای دانشجوها و کسانی که با آن‌ها آمده‌اند",
        "از کپنهاگ، فردریکسبرگ یا هر جای منطقه‌ی پایتخت می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع پزشک عمومی، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("از ۲۵۹ به ۲٬۳۲۰", [
                "وزارت مهاجرت دانمارک در پاسخ به پارلمان، ورودهای ایرانی‌ها را بر اساس نوع اقامت شمرده است: ورود با اقامت تحصیلی در ۲۰۱۹، ۲۵۹ مورد بود و در ۲۰۲۴ به ۲٬۳۲۰ رسید؛ "
                "حدود نُه برابر. این عدد ورودها را می‌شمارد، نه آدم‌ها را، ولی جهت را روشن نشان می‌دهد.",
                "نتیجه را در آمار جمعیت هم می‌شود دید: طبق داده‌های DST، مهر ۱۴۰۵ در منطقه‌ی پایتخت ۱۱٬۹۹۹ مهاجر ایرانی و ۲٬۹۲۸ فرزندِ دانمارک‌زاده‌شان زندگی می‌کردند؛ در خود کمون کپنهاگ ۳٬۶۱۰ و ۱٬۱۱۲ نفر."],
                icon="i-graduation", sources=[(DK_STUDY, "وزارت مهاجرت دانمارک، پاسخ به پارلمان، ۱۴۰۴"), (DST_IRAN, "DST، جدول FOLK1C، مهر ۱۴۰۵")]),
        ])
        + clock_block("Europe/Copenhagen", "کپنهاگ"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-students", head(
        "قانون ۹ مهر",
        "دانشجو آمدن به دانمارک از پاییز ۱۴۰۵ عوض شده",
        None)
        + prose([
            "طبق اطلاعیه‌ی SIRI، برای دانشجوهای غیراروپایی دوره‌های لیسانس و فوق‌لیسانس که از ۹ مهر ۱۴۰۵ به بعد درخواست داده‌اند، دو چیز تغییر کرده است: "
            "اقامتِ جست‌وجوی کار بعد از فارغ‌التحصیلی از سه سال به یک سال رسیده، و همسر یا شریک زندگی دیگر نمی‌تواند به‌عنوان همراه اقامت بگیرد. دانشجوهای دکترا شامل این تغییر نیستند.",
        ])
        + f'    {src([(DK_SIRI, "SIRI، ۸ مهر ۱۴۰۵")])}\n'
        + steps([
            ("زوج‌هایی که یکی‌شان آن طرف مانده",
             "برای خیلی‌ها برنامه این بود که با هم بیایند. حالا یکی در کپنهاگ درس می‌خواند و دیگری در تهران منتظر است. رابطه‌ی راه دور با اختلاف ساعت و تماس تصویری، مهارتی است که می‌شود یادش گرفت."),
            ("ساعتی که از روز اول شروع به کار می‌کند",
             "وقتی می‌دانی بعد از مدرک فقط یک سال برای پیدا کردن کار داری، ترم اول هم زیر سایه‌ی ترم آخر می‌گذرد. اضطراب آینده می‌تواند تمرکزِ همین امروز را بگیرد."),
            ("کسانی که پیش از قانون آمده‌اند",
             "اگر پیش از ۹ مهر آمده‌ای، قواعد قبلی برایت می‌ماند؛ ولی دیدنِ دوستی که حالا نمی‌تواند خانواده‌اش را بیاورد، حس گناه بازمانده را هم با خودش دارد."),
        ])
        + topics([
            topic("i-users", "tone-mint", "رابطه از راه دور",
                  "زوج‌درمانی آنلاین، حتی وقتی یکی از شما در ایران است و دیگری در کپنهاگ.",
                  f"{S} · زوج", "زوج‌درمانی",
                  read=("/blog/long-distance-relationship-immigration/", "بخوان: رابطه از راه دور بعد از مهاجرت")),
            topic("i-graduation", "tone-sand", "فشار درس و کار",
                  "کلاس به انگلیسی، کار پاره‌وقت، و دانمارکی‌ای که هنوز جا نیفتاده. اگر خوابت به‌هم ریخته، زودتر حرف بزن.",
                  f"{S} · دانشجو", "درمان فردی",
                  read=("/blog/moving-abroad-alone/", "بخوان: مهاجرت به تنهایی")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در کپنهاگ",
        "اگر ۱۸ تا ۲۴ ساله‌ای، روانشناس رایگان داری",
        None)
        + cards([
            card("روانشناس با ارجاع پزشک", [
                "در دانمارک با ارجاع پزشک عمومی، برای چند گروه مشخص (از جمله اضطراب و افسردگی خفیف تا متوسط) بخشی از هزینه‌ی روانشناس پرداخت می‌شود. اگر ۱۸ تا ۲۴ ساله‌ای و اضطراب یا افسردگی خفیف تا متوسط داری، درمان رایگان است؛ "
                "از ۹ مهر ۱۴۰۵ این درمان را منطقه‌ها می‌دهند و حق داری ظرف ۳۰ روز شروع کنی. روانپزشک هم با ارجاع رایگان است."],
                icon="i-stethoscope", sources=[(DK_PSY, "borger.dk"), (DK_1824, "Region Midtjylland، مهر ۱۴۰۵")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ sygesikring هزینه را نمی‌دهد. "
                "ولی ارجاع لازم نیست، به فارسی حرف می‌زنی و جلسه معمولاً از جلسه‌ی خصوصی بی‌پوشش در کپنهاگ ارزان‌تر است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('112')} را بگیر. در منطقه‌ی پایتخت {num('1813')} (به دانمارکی و انگلیسی) راهنمایی‌ات می‌کند و اورژانس روانپزشکی Psykiatrisk Center København "
                 f"شبانه‌روز باز است: {num('38 64 73 60')}. Livslinien با {num('70 201 201')} هر روز از ۱۱ صبح تا ۵ بامداد جواب می‌دهد.")
        + f'    {src([(CPH_AKUT, "Region Hovedstaden"), (DK_1813, "UNHCR Denmark"), (DK_LINES, "sundhed.dk")])}\n'
        + reading("برای خواندن", [
            ("/blog/long-distance-relationship-immigration/", "رابطه از راه دور بعد از مهاجرت: چطور نگهش داری و کی نگران شوی"),
            ("/blog/anxiety-after-immigration/", "اضطراب بعد از مهاجرت: چرا می‌آید و چه کاری از دستت برمی‌آید"),
        ])
        + near("copenhagen", ["dk", "se", "no"], "کشور دانمارک و شهرهای نزدیک"))
)

PICK = ["meysam-nikdanesh", "mohammad-ghazanfari", "negin-milani", "mohammadhossein-farvardin", "hadis-negahdari"]

fa = {
    "path": "cities/copenhagen/index.html",
    "description": "روانشناس ایرانی در کپنهاگ: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع پزشک. برای دانشجوها، زوج‌هایی که قانون تازه جدایشان کرده و اضطراب یک‌ساله‌ی کاریابی. خط 1813، تخفیف دانشجویی و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از کپنهاگ",
    "tagline": "درس اینجا، دل جای دیگر؛ حرفش را به فارسی بزن.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند و ارجاع لازم ندارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای اضطراب، رابطه از راه دور و فشار درس",
                   "p": "روان‌درمانگرهای EFT و ACT، روانشناس بالینی و روانشناس سلامت. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [2, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از کپنهاگ",
    "faqs": [
        {"q": "از کپنهاگ چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت کپنهاگ هماهنگ می‌کنیم."},
        {"q": "همسرم به خاطر قانون تازه نتوانست بیاید؛ می‌توانیم با هم جلسه داشته باشیم؟",
         "a": "بله. زوج‌درمانی آنلاین است؛ هر کدام از جای خودتان وصل می‌شوید، یکی در کپنهاگ و یکی در ایران."},
        {"q": "تخفیف دانشجویی چطور است؟",
         "a": "دانشجوها تخفیف دارند. در واتس‌اپ بپرس تا با کارت دانشجویی یا نامه‌ی دانشگاه هماهنگ شود."},
        {"q": "۲۳ ساله‌ام؛ روانشناس رایگان دانمارک بهتر نیست؟",
         "a": "اگر ارجاع پزشک می‌گیری و به انگلیسی یا دانمارکی راحتی، حتماً از آن استفاده کن. اگر می‌خواهی به فارسی حرف بزنی یا تا رسیدن نوبت کسی کنارت باشد، ما هستیم."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از کپنهاگ", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در کپنهاگ چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Copenhagen (EN)"
en_sections = (
    section("city", head(
        "Copenhagen · Denmark",
        "A Farsi-speaking therapist in Copenhagen, for students and the people they left behind",
        "From Copenhagen, Frederiksberg or anywhere in the Capital Region, NikMind offers 45-minute online sessions in Farsi or English with no GP referral, at a time that suits you. "
        "The first 20-minute conversation is free and students get a discount.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Denmark's immigration ministry told parliament that Iranian arrivals on study permits rose from 259 in 2019 to 2,320 in 2024. "
            "Statistics Denmark counted 11,999 Iran-born residents and 2,928 Danish-born descendants in the Capital Region in October 2026.",
            "Then the rules changed. For non-EU bachelor's and master's students applying from 1 October 2026, partners can no longer come as accompanying family, "
            "and the job-seeking stay after graduation is one year instead of three. PhD students are not affected.",
        ])
        + f'    {src([(DK_STUDY, "Ministry of Immigration, 2025"), (DST_IRAN, "DST, FOLK1C"), (DK_SIRI, "SIRI, 30 Sept 2026")])}\n'
        + clock_block("Europe/Copenhagen", "Copenhagen", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Copenhagen",
        "Free if you're 18 to 24",
        None)
        + topics([
            topic("i-users", "tone-mint", "Couples split by the rules",
                  "One of you in Copenhagen, one still in Iran. Online couples sessions work from both ends.",
                  f"{E} · couples", "Couples Therapy", lang="en",
                  read=("/en/blog/long-distance-relationship-immigration/", "Read: Long Distance Relationship After Moving Abroad")),
            topic("i-graduation", "tone-sand", "A one-year clock",
                  "Knowing you'll have twelve months to find work after graduating can cast a shadow over every semester before it.",
                  f"{E} · students", "Individual Therapy", lang="en"),
        ])
        + cards([
            card("Danish psychologists", [
                "With a GP referral, part of a psychologist's fee is covered for set groups, including mild to moderate anxiety and depression. If you're 18 to 24 with mild to moderate anxiety or depression it's free, and since October 2026 the regions must start treatment within 30 days. "
                "Psychiatrists are free with a referral."],
                icon="i-stethoscope", lang="en", sources=[(DK_PSY, "borger.dk"), (DK_1824, "Region Midtjylland")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so your sygesikring won't pay. "
                "No referral, though, and a session usually costs less than an uncovered private one in Copenhagen."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. In the Capital Region, {num('1813')} answers in Danish and English, and the psychiatric emergency unit at "
                 f"Psykiatrisk Center København is open 24/7 on {num('38 64 73 60')}. Livslinien ({num('70 201 201')}) answers daily from 11:00 to 05:00.")
        + f'    {src([(CPH_AKUT, "Region Hovedstaden"), (DK_1813, "UNHCR Denmark"), (DK_LINES, "sundhed.dk")])}\n'
        + reading("More to read", [
            ("/en/blog/long-distance-relationship-immigration/", "Long Distance Relationship After Moving Abroad: What Helps and What to Watch For"),
            ("/en/blog/moving-abroad-alone/", "Moving Abroad Alone: Freedom, Loneliness and Finding Your People"),
        ], lang="en")
        + near("copenhagen", ["dk", "se", "no"], "Denmark and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/copenhagen/index.html",
    "description": "Farsi-speaking therapist in Copenhagen: 45-minute online sessions in Farsi or English, no GP referral. For students, couples separated by the October 2026 rules and the one-year job hunt. 1813, student discount and first conversation free.",
    "h1_sub": "Online sessions in Farsi, from Copenhagen",
    "tagline": "Studying here, heart elsewhere.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for anxiety, long-distance couples and study pressure",
                   "p": "EFT and ACT therapists, a clinical psychologist and a health psychologist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [2, 3, 4],
    "faq_h2": "Common questions from Copenhagen",
    "faqs": [
        {"q": "What times can I book from Copenhagen?",
         "a": "Whenever suits you. When you book, we set the session in Copenhagen time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "My partner couldn't join me because of the new rules. Can we do sessions together?",
         "a": "Yes. Couples sessions are online, so each of you joins from where you are."},
        {"q": "How does the student discount work?",
         "a": "Ask on WhatsApp and we'll confirm it with your student card or a university letter."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Tell us and we'll switch you to someone else, free. A refund for a session you weren't happy with goes through within 72 hours."},
    ],
    "cta": {"eb": "From Copenhagen", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Copenhagen. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
