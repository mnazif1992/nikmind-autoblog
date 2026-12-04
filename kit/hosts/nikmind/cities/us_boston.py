from us_common import *

S = "صفحه شهر بوستون"
fa_sections = (
    section("city", head(
        "بوستون و کمبریج · ماساچوست",
        "روانشناس ایرانی در بوستون: برای دانشجو، پژوهشگر و پزشکی که از نو شروع کرده",
        "در بوستون بیمه داشتن با نوبت داشتن فرق دارد. نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد، بدون ارجاع و بدون اینکه منتظر نوبت درمانگرِ طرف قرارداد بیمه بمانی، در هر ساعتی که برایت راحت است. "
        "دانشجوها تخفیف دارند.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("ایالتی که از هر شش دانشجو، یکی خارجی است", [
                "ماساچوست بیش از ۸۲ هزار دانشجوی بین‌المللی دارد و نسبت دانشجوی خارجی به کل دانشجوهایش، ۱۷٫۶ درصد، از همه‌ی ایالت‌های آمریکا بیشتر است.",
                "کنار هاروارد و ام‌آی‌تی درس خواندن یعنی هر روز خودت را با باهوش‌ترین آدم‌هایی که دیده‌ای مقایسه کنی. "
                "برای دانشجوی ایرانی که برای رسیدن به اینجا سال‌ها جنگیده، این مقایسه زود به یک صدای آشنا تبدیل می‌شود: «من را اشتباهی پذیرفته‌اند و به‌زودی همه می‌فهمند.» "
                '<a href="/blog/imposter-syndrome-international-students/">بخوان: سندرم ایمپاستر در دانشجویان ایرانی</a>'],
                n=1, sources=[(MA_INTL, "Boston Indicators، ۲۰۲۵")]),
            card("بیمه هست، نوبت نیست", [
                "در ماساچوست بیمه داشتن به معنی نوبت فوری نیست. طبق گزارش آبان ۱۴۰۵ انجمن مراقبت سلامت رفتاری ماساچوست (ABH)، "
                "در مراکز سلامت روانی که لیست انتظار داشتند، بزرگسالان در ۲۰۲۴ به‌طور متوسط ۸٫۶ هفته برای اولین ارزیابی صبر کردند؛ برای کودکان این عدد ۱۹٫۱ هفته بود.",
                "دو ماه صبر برای کسی که هر شب بی‌خوابی دارد یا پیش از دفاع رساله‌اش وا رفته، زمان کمی نیست."],
                n=2, sources=[(MA_WAIT, "ABH، Access in Crisis، ۲۰۲۶")]),
        ])
        + clock_block("America/New_York", "بوستون"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-life", head(
        "سه زندگی آشنا در بوستون",
        "از آزمایشگاه تا بیمارستان",
        "سه موقعیت که در شهرهای دانشگاهی آمریکا آشناست. شاید یکی‌شان قصه‌ی تو باشد.")
        + topics([
            topic("i-graduation", "tone-powder", "دکترا و پست‌داک",
                  "استاد راهنمایی که آینده‌ات دست اوست، مقاله‌ای که چاپ نمی‌شود، و خانواده‌ای که سال‌هاست ندیده‌ای. فشاری که بیرون فقط «سرش شلوغ است» دیده می‌شود.",
                  f"{S} · دکترا", "درمان فردی",
                  read=("/blog/phd-student-mental-health-usa/", "بخوان: سلامت روان دانشجویان دکتری ایرانی در آمریکا")),
            topic("i-stethoscope", "tone-sand", "پزشکی که دوباره رزیدنت شده",
                  "در ایران سال‌ها طبابت کرده‌ای و حالا شیفت‌های طولانی رزیدنتی را از نو شروع کرده‌ای. خستگی بدن یک طرف است؛ تحقیرشدنِ آرام طرف دیگر.",
                  f"{S} · پزشکان", "درمان فردی",
                  read=("/blog/iranian-doctors-residency-stress-usa/", "بخوان: فشار رزیدنتی پزشکان ایرانی در آمریکا")),
            topic("i-heart-handshake", "tone-coral", "زوجی که یکی‌شان درس می‌خواند",
                  "یکی تا نیمه‌شب در آزمایشگاه است، دیگری در آپارتمان کوچک و گران منتظر. رابطه هم مثل رساله، وقت و توجه می‌خواهد.",
                  f"{S} · زوج", "زوج‌درمانی"),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در ماساچوست",
        "یک خط ایالتی که بیمه نمی‌خواهد",
        None)
        + cards([
            card("خط سلامت رفتاری ماساچوست (BHHL)", [
                f"شبانه‌روزی، رایگان و محرمانه است و بیمه نمی‌خواهد: تماس یا پیامک به {num('833-773-2445')}. "
                "ترجمه‌ی هم‌زمان به بیش از ۲۰۰ زبان دارد و هم در بحران کمک می‌کند و هم برای پیدا کردن درمانگر."],
                icon="i-phone", sources=[(MA_BHHL, "Mass.gov، خدمات بحران"), (MA_BHHL_FAQ, "Mass.gov، راهنمای سلامت روان")]),
            card("مرکز مشاوره‌ی دانشگاه", [
                "اگر دانشجو یا پست‌داکی، اول سراغ مرکز مشاوره‌ی دانشگاهت برو؛ معمولاً رایگان است و بیمه‌ی دانشجویی را می‌شناسد. "
                "برای درمانی که بلندمدت و به فارسی ادامه پیدا کند، می‌شود کنارش با ما جلسه داشت."],
                icon="i-graduation"),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی آمریکا هزینه را نمی‌دهد، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کم‌هزینه‌تر است و دانشجوها تخفیف دارند."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. خط سلامت رفتاری ماساچوست ({num('833-773-2445')}) و {num('988')} شبانه‌روز جواب می‌دهند؛ "
                 "در ۹۸۸ می‌توانی مترجم فارسی بخواهی.")
        + f'    {src([(MA_BHHL, "Mass.gov"), (L988, "988 Lifeline، زبان‌ها")])}\n'
        + reading("برای خواندن", [
            ("/blog/imposter-syndrome-international-students/", "سندرم ایمپاستر در دانشجویان ایرانی: وقتی سر کلاس‌های بوستون حس می‌کنی اشتباهی آمده‌ای"),
            ("/blog/phd-student-mental-health-usa/", "سلامت روان دانشجویان دکتری ایرانی در آمریکا: از استاد راهنما تا سال‌ها دوری از خانه"),
            ("/blog/iranian-doctors-residency-stress-usa/", "فشار رزیدنتی پزشکان ایرانی در آمریکا: شروع دوباره بعد از سال‌ها طبابت"),
        ])
        + us_others("boston"))
)

PICK = ["meysam-nikdanesh", "sadaf-mafhoom", "yousef-asmari", "saeedeh-izadi", "sareh-askari"]

fa = {
    "path": "cities/boston/index.html",
    "description": "روانشناس ایرانی در بوستون و کمبریج: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و نوبت بیمه، با تخفیف دانشجویی. برای سندرم ایمپاستر، فشار دکترا و رزیدنتی، و رابطه. خط سلامت رفتاری ماساچوست. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از بوستون",
    "tagline": "برای حرف زدن به فارسی، منتظر نوبت بیمه نمان.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. دانشجوها تخفیف دارند و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای فشار درس و کار",
                   "p": "روانشناس سلامت برای استرس و بی‌خوابی، روانشناس‌های بالینی برای اضطراب و افسردگی، و روانپزشک برای وقتی که دارو هم لازم است. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از بوستون",
    "faqs": [
        {"q": "از بوستون چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد، حتی بعد از شیفت بیمارستان یا آزمایشگاه. موقع رزرو، وقت جلسه را با ساعت بوستون هماهنگ می‌کنیم."},
        {"q": "تخفیف دانشجویی دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "بیمه‌ی دانشجویی‌ام هزینه را می‌دهد؟",
         "a": "معمولاً نه. اگر بیمه یا دانشگاه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "می‌توانم هم‌زمان پیش مشاور دانشگاه هم بروم؟",
         "a": "بله. خیلی‌ها برای کارهای کوتاه و اداری از مرکز دانشگاه کمک می‌گیرند و درمان اصلی را به فارسی با ما ادامه می‌دهند. بهتر است هر دو درمانگر در جریان باشند."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از بوستون", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو درس است، کار است یا رابطه؛ درمانگری پیشنهاد می‌شود که با همین فشار آشناست."},
}

# ---------------------------------------------------------------- English
E = "City page Boston (EN)"
en_sections = (
    section("city", head(
        "Boston & Cambridge · Massachusetts",
        "A Farsi-speaking therapist in Boston, without waiting for an in-network slot",
        "Being insured in Massachusetts doesn't mean getting seen soon. NikMind offers 45-minute online sessions in Farsi or English, with no referral and no wait for an in-network therapist, at a time that suits you. "
        "Students get a discount.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("Covered, but still waiting", [
                "A November 2026 brief from the Association for Behavioral Healthcare found that, at Massachusetts mental health centers with waitlists, adults waited an average of 8.6 weeks "
                "for a first assessment in 2024, and children 19.1 weeks."],
                n=1, lang="en", sources=[(MA_WAIT, "ABH, Access in Crisis, 2026")]),
            card("One in six students is international", [
                "Massachusetts has more than 82,000 international students, and at 17.6% of enrolment the highest share of any state. "
                "Imposter syndrome is common among them, and it isn't only theirs: children of immigrants at the same universities often feel it too. "
                '<a href="/en/blog/imposter-syndrome-international-students/">Read: Imposter syndrome in Iranian students</a>'],
                n=2, lang="en", sources=[(MA_INTL, "Boston Indicators, 2025")]),
        ])
        + clock_block("America/New_York", "Boston", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Massachusetts",
        "A state line that doesn't ask for insurance",
        None)
        + cards([
            card("Massachusetts Behavioral Health Help Line", [
                f"Free, confidential and 24/7, with no insurance needed: call or text {num('833-773-2445')}. Interpretation in 200+ languages, for crises and for finding ongoing care."],
                icon="i-phone", lang="en", sources=[(MA_BHHL, "Mass.gov")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. US insurance won't pay, but sessions usually cost less "
                "than an uncovered private session in the US, and students get a discount."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-stethoscope", "tone-sand", "Residents and doctors starting over",
                  "Years of practice in Iran, then residency again in the US. Long shifts are one part of it; feeling quietly demoted is the other.",
                  f"{E} · doctors", "Individual Therapy",
                  read=("/en/blog/iranian-doctors-residency-stress-usa/", "Read: Residency Stress for Iranian Doctors in the USA"), lang="en"),
            topic("i-graduation", "tone-powder", "PhD and postdoc years",
                  "An advisor who holds your future, a paper that won't get accepted, and family you haven't seen in years. From the outside it just looks like being busy.",
                  f"{E} · PhD", "Individual Therapy", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. The Behavioral Health Help Line ({num('833-773-2445')}) and {num('988')} answer 24/7.")
        + f'    {src([(MA_BHHL, "Mass.gov"), (L988, "988 Lifeline")])}\n'
        + reading("More to read", [
            ("/en/blog/imposter-syndrome-international-students/", "Imposter Syndrome International Students Feel in Boston's Top Universities"),
            ("/en/blog/phd-student-mental-health-usa/", "PhD Student Mental Health USA: Advisors, Funding and Years Away From Home"),
        ], lang="en")
        + us_others("boston", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/boston/index.html",
    "description": "Farsi-speaking therapist for Iranians in Boston and Cambridge: 45-minute online sessions with no referral or in-network wait, and a student discount. For imposter syndrome, PhD and residency pressure, and relationships. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Boston",
    "tagline": "Talking to someone shouldn't wait for an in-network slot.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. Students get a discount and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for study and work pressure",
                   "p": "A health psychologist for stress and sleep, clinical psychologists for anxiety and low mood, and a psychiatrist for when medication may help. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 3, 4],
    "faq_h2": "Common questions from Boston",
    "faqs": [
        {"q": "What times can I book from Boston?",
         "a": "Whenever suits you, including after a hospital or lab shift. When you book, we set the session in Boston time."},
        {"q": "Do you offer a student discount?",
         "a": "Yes. Ask our team on WhatsApp for the details."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English. Mention it when you book."},
        {"q": "Will my student insurance cover it?",
         "a": "Usually not. If your insurer or university asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "Can I see you alongside my university counselling service?",
         "a": "Yes. Some people use campus services for short-term or practical help and keep longer-term therapy in Farsi with us. It helps if both therapists know."},
    ],
    "cta": {"eb": "From Boston", "h2": "A free 20-minute conversation",
            "p": "Tell us whether it's study, work or a relationship. We'll suggest a therapist who knows that kind of pressure."},
}

PAGES = [fa, en]
