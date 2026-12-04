from nord_common import *

S = "صفحه کشور دانمارک"

fa_sections = (
    section("city", head(
        "دانمارک",
        "روانشناس ایرانی در دانمارک، در کشوری که ایرانی‌هایش جوان‌تر شده‌اند",
        "از کپنهاگ، آرهوس، اودنسه، آلبورگ یا هر شهر دیگری در دانمارک می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ "
        "بدون ارجاع پزشک، به فارسی یا انگلیسی، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + prose([
            "طبق داده‌های DST، مهر ۱۴۰۵ در دانمارک <b>۲۳٬۳۳۷</b> مهاجر ایرانی و ۵٬۴۹۱ فرزندِ دانمارک‌زاده‌شان زندگی می‌کردند. "
            "پنج سال قبل عدد مهاجرها ۱۷٬۸۸۱ بود؛ یعنی حدود ۳۰ درصد رشد در پنج سال، بعد از رشدی آرام‌تر در پنج سالِ پیش از آن (۱۵٬۸۱۷ در ۲۰۱۶).",
            "بیشترِ ورودهای این سال‌ها با اقامت تحصیلی بوده است. وزارت مهاجرت دانمارک به پارلمان گفته ورود ایرانی‌ها با اقامت تحصیلی از ۲۵۹ مورد در ۲۰۱۹ به ۲٬۳۲۰ در ۲۰۲۴ رسید؛ از ۲٬۷۹۴ ورود ایرانی در آن سال. "
            'نسلی که دهه‌ی شصت به‌عنوان پناهنده آمد، حالا کنار نسلی زندگی می‌کند که با کوله‌پشتی و پذیرش دانشگاه آمده. <a href="/cities/copenhagen/">صفحه‌ی کپنهاگ</a> بیشتر درباره‌ی همین نسل دوم است.',
        ])
        + f'    {src([(DST_IRAN, "DST، جدول FOLK1C، مهر ۱۴۰۵"), (DST_2021, "DST، ۲۰۱۶ و ۲۰۲۱"), (DK_STUDY, "وزارت مهاجرت دانمارک، ۱۴۰۴")])}\n',
        comment="COUNTRY: DENMARK")
    + section("country-rules", head(
        "چیزهایی که در همه‌ی دانمارک یکی است",
        "روانشناس با ارجاع، و یک تغییر بزرگ برای دانشجوها",
        None)
        + cards([
            card("روانشناس و روانپزشک", [
                "با ارجاع پزشک عمومی، برای گروه‌های مشخص (از جمله اضطراب و افسردگی خفیف تا متوسط) بخشی از هزینه‌ی روانشناس پرداخت می‌شود و برای ۱۸ تا ۲۴ ساله‌ها درمان رایگان است. "
                "از ۹ مهر ۱۴۰۵ این درمانِ رایگان را منطقه‌ها می‌دهند و جوان‌ها حق دارند ظرف ۳۰ روز شروع کنند. روانپزشک با ارجاع رایگان است."],
                n=1, sources=[(DK_PSY, "borger.dk"), (DK_1824, "Region Midtjylland")]),
            card("دانشجوها از ۹ مهر ۱۴۰۵", [
                "برای دانشجوهای غیراروپایی لیسانس و فوق‌لیسانس که از این تاریخ درخواست می‌دهند، اقامت جست‌وجوی کار بعد از تحصیل یک سال شده (به جای سه سال) و همسر دیگر به‌عنوان همراه اقامت نمی‌گیرد. دکترا شامل نیست."],
                n=2, sources=[(DK_SIRI, "SIRI")]),
        ])
        + cards([ours_card("جلسه با نیک‌مایند از دانمارک", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ sygesikring هزینه را نمی‌دهد. "
            "در عوض ارجاع لازم نیست، به زبان خودت حرف می‌زنی و روانپزشک‌های ما در صورت نیاز برای پزشک خودت گزارش کتبی انگلیسی می‌نویسند.",
            'از دانمارک چند راه برای پرداخت داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · قواعد")])
        + crisis("اگر در خطری",
                 f"در همه‌ی دانمارک {num('112')} شماره‌ی اورژانس است. برای کمک فوری غیرجانی، در منطقه‌ی پایتخت {num('1813')} و در Sjælland {num('1818')} را بگیر. "
                 f"Livslinien با {num('70 201 201')} هر روز از ۱۱ صبح تا ۵ بامداد جواب می‌دهد.")
        + f'    {src([(DK_1818, "Region Hovedstaden و Region Sjælland"), (DK_LINES, "sundhed.dk")])}\n'
        + reading("درباره‌ی زندگی در دانمارک", [
            ("/blog/loneliness-after-immigration/", "تنهایی بعد از مهاجرت: چرا سراغت می‌آید و چه کمکی می‌کند"),
            ("/blog/long-distance-relationship-immigration/", "رابطه از راه دور بعد از مهاجرت: چطور نگهش داری و کی نگران شوی"),
            ("/blog/culture-shock-after-immigration/", "شوک فرهنگی بعد از مهاجرت: مراحلش، غافلگیری‌ها و راه سازگاری"),
        ])
        + others("شهرها و کشورهای نزدیک", [("/cities/copenhagen/", "کپنهاگ"), ("/cities/malmo/", "مالمو"), ("/countries/sweden/", "سوئد"),
                                         ("/countries/norway/", "نروژ"), ("/countries/germany/", "آلمان"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "mohammad-ghazanfari", "atefeh-mohammadi", "mohammadreza-mohseni", "nazanin-mirzakhani"]

fa = {
    "path": "countries/denmark/index.html",
    "description": "روانشناس ایرانی در دانمارک: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی یا انگلیسی از هر شهر، بدون ارجاع پزشک. موج تازه‌ی دانشجوها، قواعد مهر ۱۴۰۵، روانشناس رایگان ۱۸ تا ۲۴ سال، خط Livslinien و صفحه‌ی کپنهاگ.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای دانمارک",
    "tagline": "دو نسل ایرانی در یک کشور کوچک؛ جلسه برای هر دو.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، زوج‌درمانگر و درمانگر کودک و نوجوان. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [1, 2, 3],
    "faq_h2": "پرسش‌های ایرانی‌های دانمارک",
    "faqs": [
        {"q": "sygesikring یا بیمه هزینه‌ی جلسه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای نیک‌مایند پروانه‌ی ایران را دارند. اگر کارفرما یا بیمه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "از دانمارک چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت دانمارک هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از دانمارک پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت ارزی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "در آرهوس دانشجو هستم و همسرم در ایران مانده؛ زوج‌درمانی از راه دور ممکن است؟",
         "a": "بله. هر کدام از جای خودتان وصل می‌شوید. دانشجوها هم تخفیف دارند؛ شرایطش را در واتس‌اپ بپرس."},
        {"q": "روانپزشک شما می‌تواند دارو بنویسد؟",
         "a": "نسخه‌ای که داروخانه‌ی دانمارک قبول کند باید از پزشک دارای مجوز در دانمارک یا اتحادیه‌ی اروپا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
    ],
    "cta": {"eb": "از دانمارک", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و کجای دانمارکی؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page Denmark (EN)"
en_sections = (
    section("city", head(
        "Denmark",
        "Farsi-speaking therapists across Denmark",
        "From Copenhagen, Aarhus, Odense, Aalborg or anywhere else in Denmark, NikMind offers 45-minute online sessions in Farsi or English with no referral, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "Statistics Denmark counted 23,337 immigrants from Iran and 5,491 Danish-born descendants in October 2026. The immigrant figure was 17,881 five years earlier and 15,817 in 2016: "
            "growth sped up to about 30% in five years, and most Iranian arrivals in those years came on study permits (2,320 of 2,794 in 2024).",
            'If your parents came as refugees in the 1980s, you may now share the country with a very different, younger wave of Iranians. See our <a href="/en/cities/copenhagen/">Copenhagen page</a> for more on them.',
        ])
        + f'    {src([(DST_IRAN, "DST, FOLK1C"), (DST_2021, "DST, 2016 and 2021"), (DK_STUDY, "Ministry of Immigration, 2025")])}\n',
        comment="COUNTRY: DENMARK")
    + section("country-rules", head(
        "The same everywhere in Denmark",
        "Psychologists with a referral, free if you're young",
        None)
        + cards([
            card("Psychologists and psychiatrists", [
                "With a GP referral, part of a psychologist's fee is covered for set groups, including mild to moderate anxiety and depression. For 18 to 24-year-olds it's free, and since October 2026 the regions must start treatment within 30 days. "
                "Psychiatrists are free with a referral."],
                n=1, lang="en", sources=[(DK_PSY, "borger.dk"), (DK_1824, "Region Midtjylland")]),
            card("Students since 1 October 2026", [
                "Non-EU bachelor's and master's students applying from that date get one year, not three, to look for work after graduating, and partners can no longer come as accompanying family. PhD students are exempt."],
                n=2, lang="en", sources=[(DK_SIRI, "SIRI")]),
            ours_card("Therapy with NikMind from Denmark", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so sygesikring won't pay. "
                "No referral needed, and our psychiatrists can write an English report for your own doctor.",
                'There are several ways to pay from Denmark; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"Across Denmark, {num('112')} is the emergency number. For urgent help that isn't life-threatening, call {num('1813')} in the Capital Region or {num('1818')} in Zealand. "
                 f"Livslinien ({num('70 201 201')}) answers daily from 11:00 to 05:00.")
        + f'    {src([(DK_1818, "Capital Region and Region Zealand"), (DK_LINES, "sundhed.dk")])}\n'
        + reading("About life in Denmark", [
            ("/en/blog/loneliness-after-immigration/", "Loneliness After Moving Abroad: Why It Happens and What Helps"),
            ("/en/blog/long-distance-relationship-immigration/", "Long Distance Relationship After Moving Abroad: What Helps and What to Watch For"),
        ], lang="en")
        + others("Nearby", [("/en/cities/copenhagen/", "Copenhagen"), ("/en/cities/malmo/", "Malmö"), ("/en/countries/sweden/", "Sweden"),
                            ("/en/countries/norway/", "Norway"), ("/en/countries/germany/", "Germany"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/denmark/index.html",
    "description": "Farsi-speaking therapists for Iranians across Denmark: 45-minute online sessions in Farsi or English from any city, no referral. A new wave of students, the October 2026 rules, free psychologists for 18–24s, Livslinien and a Copenhagen page.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Denmark",
    "tagline": "Two generations of Iranians in one small country.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "Psychotherapists, a couples therapist and a child and adolescent therapist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [1, 2, 3],
    "faq_h2": "Questions from Iranians in Denmark",
    "faqs": [
        {"q": "Will sygesikring or my insurer pay for sessions?",
         "a": "Usually not, because NikMind's therapists are licensed in Iran. If your employer or insurer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What time are sessions from Denmark?",
         "a": "Whenever suits you. When you book, we set the session in Danish time."},
        {"q": "How do I pay from Denmark?",
         "a": "There are several ways: foreign currency, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can your psychiatrist prescribe for me?",
         "a": "A prescription a Danish pharmacy will accept has to come from a doctor licensed in Denmark or the EU. Our psychiatrist can assess you and write an English report for your own doctor."},
    ],
    "cta": {"eb": "From Denmark", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and where in Denmark you are. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
