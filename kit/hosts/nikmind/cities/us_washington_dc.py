from us_common import *

S = "صفحه شهر واشنگتن دی‌سی"
fa_sections = (
    section("city", head(
        "واشنگتن دی‌سی، مریلند و ویرجینیا",
        "روانشناس ایرانی در واشنگتن: برای شهری که کارش سیاست است و دلش در تهران",
        "از دی‌سی، شمال ویرجینیا یا مونتگومری کانتی می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع و در هر ساعتی که برایت راحت است. "
        "جلسه ضبط نمی‌شود و آنچه می‌گویی بین تو و درمانگر می‌ماند.",
        eyebrow_icon="i-map-pin")
        + prose([
            "طبق برآورد مرکز پژوهشی پیو، حدود ۴۰ هزار ایرانی‌آمریکایی در منطقه‌ی شهری واشنگتن زندگی می‌کنند و فقط ایالت ویرجینیا حدود ۳۰ هزار نفر را در خودش دارد. "
            "اینجا ایران برای خیلی‌ها فقط وطن نیست، موضوع کار هم هست: در اندیشکده، رسانه، دولت فدرال یا شرکتی که پیمانکار دولت است.",
        ])
        + f'    {src([(PEW, "Pew Research Center، ۲۰۲۶")])}\n'
        + cards([
            card("فرمی که درباره‌ی مادرت می‌پرسد", [
                "برای گرفتن مجوز امنیتی (security clearance) باید تماس‌های خارجی‌ات را اعلام کنی، و پدر و مادری که در ایران زندگی می‌کنند جزو همین‌هاست. "
                "رأی‌هایی که دفتر رسیدگی و تجدیدنظر وزارت دفاع آمریکا (DOHA) منتشر کرده نشان می‌دهد خانواده‌ی ساکن ایران زیر عنوان «نفوذ خارجی» بررسی می‌شود؛ "
                "در بعضی پرونده‌ها مجوز داده شده و در بعضی نه.",
                "این را روان‌درمانگر از زاویه‌ی دیگری می‌بیند: کسی که کم‌کم تماس با خانه را کم می‌کند، هر تماس تصویری را در ذهنش گزارش می‌دهد، "
                "و بعد از خودش بابت این فاصله شرمنده است. دوری از خانواده سخت است؛ دوری‌ای که آدم احساس می‌کند مجبور است انتخابش کند، سخت‌تر."],
                n=1, sources=[(DOHA_GRANT, "DOHA، پرونده‌ای که مجوز داده شد"), (DOHA_DENY, "DOHA، پرونده‌ای که مجوز داده نشد")]),
            card("سالی که کار دولتی دیگر امن نبود", [
                "به نوشته‌ی واشنگتن تایمز از گزارش مؤسسه‌ی بروکینگز، دی‌سی و شهرستان‌های اطرافش در مریلند و ویرجینیا سال ۲۰۲۵ را با حدود ۵۶ هزار شغل کمتر تمام کردند؛ "
                "۵۴ هزار نفرشان کارمند فدرال بودند.",
                "برای خانواده‌ای که سال‌ها روی ثبات کار دولتی حساب کرده بود، این ضربه هم مالی است و هم هویتی. "
                '<a href="/blog/financial-stress-immigrants-usa/">بخوان: استرس مالی بعد از مهاجرت به آمریکا</a>'],
                n=2, sources=[(DC_JOBS, "Washington Times، از Brookings")]),
        ])
        + clock_block("America/New_York", "واشنگتن"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "سه حوزه، سه شماره",
        "دی‌سی، مریلند یا ویرجینیا؟",
        "منطقه‌ی واشنگتن سه حوزه‌ی جداست و هر کدام خط شبانه‌روزی خودش را دارد. این سه، برای جاهایی است که ایرانی‌ها بیشتر زندگی می‌کنند.")
        + cards([
            card("خود دی‌سی", [
                f"خط Access HelpLine اداره‌ی سلامت رفتاری دی‌سی: {num('1-888-793-4357')}. شبانه‌روزی است و هم در بحران کمک می‌کند و هم برای شروع درمان ادامه‌دار."],
                icon="i-phone", sources=[(DC_ACCESS, "DC Department of Behavioral Health")]),
            card("مونتگومری کانتی، مریلند", [
                f"مرکز بحران شهرستان، رایگان و شبانه‌روزی: {num('240-777-4000')}. بدون وقت قبلی هم می‌شود حضوری به ساختمانش در راکویل رفت، و تیم سیار در کل شهرستان دارد."],
                icon="i-phone", sources=[(MONT_CRISIS, "Montgomery County")]),
            card("فرفکس و فالز چرچ، ویرجینیا", [
                f"خدمات اورژانس Community Services Board، شبانه‌روزی: {num('703-573-5679')}."],
                icon="i-phone", sources=[(FFX_CSB, "Fairfax County CSB")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. "
                "جلسه ضبط نمی‌شود، پرونده محرمانه است و فقط در اختیار درمانگر خودت است. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. {num('988')} همیشه جواب می‌دهد و در تماس تلفنی می‌شود مترجم فارسی خواست.")
        + f'    {src([(L988, "988 Lifeline، زبان‌ها")])}\n'
        + topics([
            topic("i-briefcase", "tone-sand", "کار از دست رفته، و هویتی که با آن رفت",
                  "وقتی کاری که سال‌ها تو را تعریف می‌کرد تمام می‌شود، سؤال «حالا من کی هستم؟» گاهی از سؤال پول هم سنگین‌تر است.",
                  f"{S} · کار", "درمان فردی",
                  read=("/blog/tech-layoff-visa-stress/", "بخوان: استرس اخراج و ویزای کاری در آمریکا")),
            topic("i-globe", "tone-powder", "اخبار ایران، هر روز و از نزدیک",
                  "وقتی کار تو خواندن و تحلیل خبرهای ایران است، خاموش کردن ذهن بعد از ساعت کاری ممکن نیست. جلسه جایی است برای حال خودت، نه تحلیل.",
                  f"{S} · اخبار", "درمان فردی"),
        ])
        + reading("برای خواندن", [
            ("/blog/cant-see-family-visa-usa/", "سال‌ها ندیدن خانواده به خاطر ویزا: وقتی نه تو می‌توانی بروی، نه آن‌ها بیایند"),
            ("/blog/financial-stress-immigrants-usa/", "استرس مالی بعد از مهاجرت به آمریکا: وقتی نگرانی پول خواب و رابطه را می‌گیرد"),
            ("/blog/homesickness-family-after-immigration/", "دلتنگی خانواده بعد از مهاجرت: چرا گاهی شدیدتر می‌شود و چه کمکی می‌کند"),
        ])
        + us_others("washington-dc"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "mohammad-ghazanfari", "mina-ansari", "ali-nazemzadeh", "farimah-zare"]

fa = {
    "path": "cities/washington-dc/index.html",
    "description": "روانشناس ایرانی در واشنگتن دی‌سی، مریلند و شمال ویرجینیا: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، محرمانه و بدون ضبط، بدون ارجاع و در هر ساعتی که راحتی. خط‌های بحران دی‌سی، مونتگومری و فرفکس. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از واشنگتن",
    "tagline": "جایی برای حرف‌هایی که در فرم‌ها جا نمی‌شوند.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است، ضبط نمی‌شود و ارجاع لازم ندارد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج روانشناس برای اضطراب، فشار کار و دوری",
                   "p": "روانشناس‌های بالینی و درمانگر فردی، برای اضطرابی که با کار و خبر بالا و پایین می‌شود. دکتر نیک‌دانش و دکتر غضنفری جلسه به انگلیسی هم دارند. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 2, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از واشنگتن",
    "faqs": [
        {"q": "از واشنگتن چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت واشنگتن هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "جلسه‌ها ضبط می‌شوند؟ اطلاعاتم کجا می‌ماند؟",
         "a": "جلسه‌ها ضبط نمی‌شوند. پرونده و یادداشت‌ها محرمانه‌اند و فقط در اختیار درمانگر خودت. پرونده تا یک سال بعد از آخرین جلسه نگه داشته می‌شود و اگر بخواهی، زودتر پاک می‌شود."},
        {"q": "جلسه‌ها روی چه بستری برگزار می‌شود؟",
         "a": "جلسه‌های آنلاین ما روی Google Meet برگزار می‌شود. اگر با دستگاه یا حساب کاری‌ات راحت نیستی، از گوشی یا کامپیوتر شخصی وصل شو."},
        {"q": "جلسه به انگلیسی هم دارید؟",
         "a": "بله. دکتر میثم نیک‌دانش، دکتر زهرا رضازاده و دکتر محمد غضنفری جلسه به انگلیسی هم دارند. موقع رزرو بگو."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از واشنگتن", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان و محرمانه",
            "p": "بگو چه چیزی این روزها سنگین است. درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده، در ساعتی که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "City page Washington DC (EN)"
en_sections = (
    section("city", head(
        "Washington DC, Maryland & Virginia",
        "A Farsi-speaking therapist in the DC area, in confidence",
        "From DC, Northern Virginia or Montgomery County you can book 45-minute online sessions with NikMind, in Farsi or English, with no referral and at a time that suits you. "
        "Sessions are never recorded.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("When the form asks about your mother", [
                "About 40,000 Iranian Americans live in the Washington metro area, Pew estimates. Many work in government, policy or for federal contractors, where a security clearance means listing foreign contacts, "
                "parents in Iran included. Published Defense Department hearing decisions show family in Iran reviewed as \"foreign influence\", with some clearances granted and some denied. "
                "Some people end up calling home less and feeling guilty about it. That's worth talking through."],
                n=1, lang="en", sources=[(PEW, "Pew Research Center, 2026"), (DOHA_GRANT, "DOHA decision (granted)"), (DOHA_DENY, "DOHA decision (denied)")]),
            card("The year federal work stopped feeling safe", [
                "The DC area ended 2025 with about 56,000 fewer jobs, 54,000 of them federal, according to a Brookings analysis reported by the Washington Times. Losing a job that defined you hits identity as well as income."],
                n=2, lang="en", sources=[(DC_JOBS, "Washington Times, from Brookings")]),
        ])
        + clock_block("America/New_York", "Washington", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Three jurisdictions, three lines",
        "DC, Maryland or Virginia?",
        None)
        + cards([
            card("DC", [f"DC Department of Behavioral Health Access HelpLine, 24/7: {num('1-888-793-4357')}."],
                 icon="i-phone", lang="en", sources=[(DC_ACCESS, "DC DBH")]),
            card("Montgomery County, MD", [f"Free 24/7 Crisis Center: {num('240-777-4000')}, with walk-in help in Rockville and mobile teams."],
                 icon="i-phone", lang="en", sources=[(MONT_CRISIS, "Montgomery County")]),
            card("Fairfax & Falls Church, VA", [f"CSB Emergency Services, 24/7: {num('703-573-5679')}."],
                 icon="i-phone", lang="en", sources=[(FFX_CSB, "Fairfax County CSB")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. Records are confidential and seen only by your therapist, "
                "and the first 20-minute conversation is free."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. Call or text {num('988')} any time; phone callers can ask for a Farsi interpreter.")
        + f'    {src([(L988, "988 Lifeline: languages")])}\n'
        + topics([
            topic("i-globe", "tone-powder", "When Iran is your job",
                  "If you read, write or brief on Iran all day, switching off at six isn't realistic. A session is a place for how you are, not for analysis.",
                  f"{E} · news", "Individual Therapy", lang="en"),
            topic("i-briefcase", "tone-sand", "After a layoff",
                  "When the work that defined you ends, \"who am I now?\" can weigh more than the money. Partners often carry it too.",
                  f"{E} · work", "Individual Therapy",
                  read=("/en/blog/tech-layoff-visa-stress/", "Read: Layoff and work-visa stress"), lang="en"),
        ])
        + reading("More to read", [
            ("/en/blog/cant-see-family-visa-usa/", "Not Seeing Family for Years Because of Visa Rules: Living With the Distance"),
            ("/en/blog/financial-stress-immigrants-usa/", "Financial Stress Immigrants USA: How Money Worry Hits Sleep and Relationships"),
        ], lang="en")
        + us_others("washington-dc", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/washington-dc/index.html",
    "description": "Farsi-speaking therapist for Iranians in Washington DC, Maryland and Northern Virginia: confidential 45-minute online sessions, never recorded, in Farsi or English, no referral. DC, Montgomery and Fairfax crisis lines. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Washington DC",
    "tagline": "Room for what doesn't fit on a form.",
    "subtitle": "Video sessions of 45 minutes, never recorded, no referral needed. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five psychologists for anxiety, work pressure and distance",
                   "p": "Clinical psychologists and an individual therapist for anxiety that rises and falls with work and the news. Dr. Nikdanesh and Dr. Ghazanfari also see clients in English. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 2, 4],
    "faq_h2": "Common questions from the DC area",
    "faqs": [
        {"q": "What times can I book from DC?",
         "a": "Whenever suits you. When you book, we set the session in Washington time, so you don't have to work out the time difference."},
        {"q": "Are sessions recorded? Who sees my records?",
         "a": "Sessions are never recorded. Records and notes are confidential and seen only by your therapist. They're kept for one year after your last session, or deleted sooner if you ask."},
        {"q": "What platform do you use?",
         "a": "Online sessions run on Google Meet. If you'd rather not use a work device or account, join from a personal phone or computer."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English. Mention it when you book."},
        {"q": "Will you ever contact my employer?",
         "a": "No. We don't contact employers, and nothing about your sessions leaves NikMind unless you ask us to write something for you. Questions about what a clearance form asks are for your security officer or a lawyer; we can't advise on those."},
    ],
    "cta": {"eb": "From Washington", "h2": "A free, confidential 20-minute conversation",
            "p": "Tell us what's been weighing on you. We'll suggest a therapist who has worked with the same thing, at a time that suits you."},
}

PAGES = [fa, en]
