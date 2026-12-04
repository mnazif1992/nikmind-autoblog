from us_common import *

S = "صفحه شهر سان‌فرانسیسکو"
fa_sections = (
    section("city", head(
        "سان‌فرانسیسکو و سیلیکون‌ولی · کالیفرنیا",
        "روانشناس ایرانی در منطقه‌ی خلیج سان‌فرانسیسکو: وقتی اقامتت به کارت بسته است",
        "برای جلسه با روانشناس فارسی‌زبان در سان‌فرانسیسکو، سن‌خوزه یا هر جای منطقه‌ی خلیج لازم نیست منتظر نوبت درمانگر in-network بمانی. "
        "نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد، بدون ارجاع و در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "طبق برآورد مرکز پژوهشی پیو، حدود ۴۰ هزار ایرانی‌آمریکایی در منطقه‌ی شهری سان‌فرانسیسکو و حدود ۳۰ هزار نفر در منطقه‌ی سن‌خوزه زندگی می‌کنند. "
            "در منطقه‌ای که اقتصادش روی فناوری می‌چرخد، کار خیلی‌ها هم به همین صنعت گره خورده؛ در کل آمریکا هم توسعه‌دهنده‌ی نرم‌افزار جزو پنج شغل رایج ایرانی‌آمریکایی‌هاست.",
        ])
        + f'    {src([(PEW, "Pew Research Center، ۲۰۲۶"), (CHAPMAN, "Chapman University، ۲۰۲۶")])}\n'
        + cards([
            card("شصت روز", [
                "اگر با ویزای H-1B کار می‌کنی و تعدیل شوی، طبق قاعده‌ی USCIS حداکثر ۶۰ روز، یا تا پایان اعتبار ویزا اگر زودتر برسد، فرصت داری کار تازه یا تغییر وضعیت را جور کنی. "
                "USCIS خودش تأکید کرده که راه‌های دیگری هم هست و خیلی‌ها به اشتباه خیال می‌کنند فقط باید بروند.",
                "از نگاه روان‌درمانگر، سخت‌ترین قسمت این روزها تصمیم گرفتن زیر ساعت شنی است. اجاره، مدرسه‌ی بچه‌ها و سال‌هایی که پای پرونده‌ی گرین‌کارت گذاشته‌ای، همه با هم روی میز می‌آید "
                "و ذهن مضطرب بدترین سناریو را از همه زودتر پیدا می‌کند. "
                '<a href="/blog/tech-layoff-visa-stress/">بخوان: استرس اخراج و ویزای کاری در آمریکا</a>'],
                n=1, sources=[(USCIS_60, "USCIS، گزینه‌های بعد از پایان کار")]),
            card("درآمد بالا، و باز هم یک قسط عقب", [
                "حقوق‌ها در منطقه‌ی خلیج بالاست و اجاره و هزینه‌ی مهدکودک هم. خیلی از زوج‌ها با دو درآمد هم حس می‌کنند همیشه یک قدم عقب‌اند، "
                "و دعوایی که ظاهرش سر پول است، در واقع دعوا سر امنیت و آینده است. "
                '<a href="/blog/financial-stress-immigrants-usa/">بخوان: استرس مالی بعد از مهاجرت به آمریکا</a>'],
                n=2),
        ])
        + clock_block("America/Los_Angeles", "سان‌فرانسیسکو"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "شماره‌های منطقه‌ی خلیج",
        "هر شهرستان در خودش را دارد",
        "منطقه‌ی خلیج چند شهرستان است و هر کدام خط خودش را دارد. این دو تا برای سان‌فرانسیسکو و سن‌خوزه است؛ کنارشان، جلسه‌ی فارسی ما.")
        + cards([
            card("سان‌فرانسیسکو", [
                f"خط ۲۴ ساعته‌ی دسترسی به خدمات سلامت روان شهر: {num('(415) 255-3737')} یا {num('(888) 246-3333')}. به گفته‌ی خود اداره‌ی بهداشت شهر، با هر زبانی جواب می‌دهند و در صورت نیاز مترجم می‌گیرند. "
                f"خط پیشگیری از خودکشی سان‌فرانسیسکو هم شبانه‌روزی است: {num('(415) 781-0500')}."],
                icon="i-phone", sources=[(SF_ACCESS, "SFDPH، خط دسترسی"), (SF_HELP, "SF.gov")]),
            card("سن‌خوزه و شهرستان سانتا کلارا", [
                f"مرکز تماس سلامت رفتاری شهرستان شبانه‌روزی است: {num('(800) 704-0900')}. اگر شماره‌ات کد ۴۰۸ یا ۶۵۰ یا ۶۶۹ دارد، {num('988')} هم به همین مرکز وصل می‌شود. "
                "برای همه‌ی زبان‌هایی که در این شهرستان حرف زده می‌شود ترجمه دارند."],
                icon="i-phone", sources=[(SCC_BH, "County of Santa Clara، سلامت رفتاری")]),
            card("EAP شرکت", [
                "خیلی از شرکت‌های فناوری برنامه‌ی کمک به کارکنان (EAP) دارند که چند جلسه‌ی رایگان می‌دهد و معمولاً محرمانه است. از منابع انسانی یا سامانه‌ی مزایای کارکنان بپرس."],
                icon="i-briefcase"),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی آمریکا هزینه را نمی‌دهد، "
                "ولی هزینه‌ی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کمتر است. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                f"{S} · راه‌ها"),
        ]),
        cls="section bg-fade-down")
    + section("city-topics", head(
        "موضوع‌های جلسه",
        "سه چیزی که در منطقه‌ی خلیج کم پیش نمی‌آید",
        None, small=True)
        + topics([
            topic("i-briefcase", "tone-sand", "فرسودگی، قبل از اینکه تعدیل شوی",
                  "ددلاین پشت ددلاین، ارزیابی‌های فصلی و ترس از موج بعدی تعدیل. اگر شب‌ها ذهنت خاموش نمی‌شود، این خستگی را با تنبلی یکی نگیر.",
                  f"{S} · فرسودگی", "درمان فردی"),
            topic("i-heart-handshake", "tone-coral", "همسری که با ویزای همراه آمده",
                  "یکی کار و شبکه و دلیل آمدن را دارد، دیگری سال‌های اول را در خانه می‌گذراند و گاهی اجازه‌ی کار ندارد. این عدم تعادل اگر حرفش زده نشود، به دلخوری تبدیل می‌شود.",
                  f"{S} · زوج", "زوج‌درمانی"),
            topic("i-pill", "tone-peach", "بی‌خوابی و اضطرابی که دارو می‌خواهد",
                  "روانپزشک فارسی‌زبان ما ارزیابی می‌کند و برای پزشک خودت در آمریکا گزارش کتبی انگلیسی می‌نویسد، چون نسخه را او باید بنویسد.",
                  f"{S} · روانپزشک", "روانپزشکی",
                  read=("/blog/farsi-speaking-psychiatrist-online/", "بخوان: روانپزشک آنلاین فارسی‌زبان")),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. با {num('988')} زنگ بزن یا پیامک بده؛ در تماس تلفنی می‌توانی مترجم فارسی بخواهی. "
                 f"در سان‌فرانسیسکو خط پیشگیری از خودکشی هم هست: {num('(415) 781-0500')}.")
        + f'    {src([(L988, "988 Lifeline، زبان‌ها"), (SF_HELP, "SF.gov")])}\n'
        + reading("برای خواندن", [
            ("/blog/tech-layoff-visa-stress/", "استرس اخراج و ویزای کاری در آمریکا: هفته‌های اول را چطور بگذرانی"),
            ("/blog/financial-stress-immigrants-usa/", "استرس مالی بعد از مهاجرت به آمریکا: وقتی نگرانی پول خواب و رابطه را می‌گیرد"),
            ("/blog/green-card-waiting-anxiety/", "استرس انتظار گرین کارت: وقتی سال‌ها زندگی‌ات «در جریان بررسی» است"),
        ])
        + us_others("san-francisco"))
)

PICK = ["meysam-nikdanesh", "hani-rahimi", "farimah-zare", "aliakbar-askari", "mina-ansari", "sareh-askari"]

fa = {
    "path": "cities/san-francisco/index.html",
    "description": "روانشناس ایرانی در سان‌فرانسیسکو و سیلیکون‌ولی: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و بدون صف in-network، در هر ساعتی که راحتی. برای فشار کار، ویزا و رابطه. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از منطقه‌ی خلیج",
    "tagline": "وقتی کار و اقامت به هم گره خورده‌اند، جایی لازم است که فقط درباره‌ی خودت باشد.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. اگر نمی‌دانی با کدام درمانگر شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "درمانگرهایی برای فشار کار، رابطه و اضطراب",
                   "p": "درمانگرهایی که با اضطراب و فرسودگی کار می‌کنند، زوج‌درمانگر، و روانپزشک برای ارزیابی دارویی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از منطقه‌ی خلیج",
    "faqs": [
        {"q": "از سان‌فرانسیسکو چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت سان‌فرانسیسکو هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "تازه تعدیل شده‌ام و حالم خوب نیست؛ زود جلسه می‌گیرید؟",
         "a": "در واتس‌اپ بگو شرایطت فوری است تا زودترین وقت خالی را برایت بگذاریم. اگر همین حالا در خطری، با ۹۸۸ یا ۹۱۱ تماس بگیر."},
        {"q": "شرکتم EAP دارد؛ با شما هم می‌توانم جلسه داشته باشم؟",
         "a": "بله. EAP معمولاً فقط درمانگرهای شبکه‌ی خودش را می‌پذیرد، ولی هیچ‌چیز مانع نیست که درمان به فارسی را با ما ادامه بدهی. اگر شرکت یا بیمه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که در داروخانه‌ی آمریکا پیچیده می‌شود باید از پزشک دارای مجوز آمریکا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از منطقه‌ی خلیج", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو این روزها کدام سنگین‌تر است: کار، ویزا، پول یا رابطه. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "City page San Francisco (EN)"
en_sections = (
    section("city", head(
        "San Francisco Bay Area · California",
        "A Farsi-speaking therapist in the Bay Area, without the in-network wait",
        "If you're in San Francisco, San Jose or anywhere around the Bay and want a therapist who speaks Farsi, NikMind offers 45-minute online sessions with no referral, "
        "at a time that suits you. Dr. Meysam Nikdanesh also sees clients in English.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("Sixty days", [
                "On an H-1B, a layoff starts a grace period of up to 60 days, or until your authorized stay ends if that comes sooner, to line up a new employer or a change of status. "
                "USCIS itself points out that many people wrongly assume leaving is the only option.",
                "What a therapist sees in those weeks is decision-making under an hourglass: rent, the kids' school and years of green-card progress all land on the table at once, "
                "and an anxious mind finds the worst case first. "
                '<a href="/en/blog/tech-layoff-visa-stress/">Read: H1B layoff stress</a>'],
                n=1, lang="en", sources=[(USCIS_60, "USCIS: options after termination")]),
            card("A community of engineers", [
                f"Pew estimates about {num('40,000')} Iranian Americans in the San Francisco metro and {num('30,000')} in the San Jose metro. "
                "Nationally, software developer is among the five most common jobs for Iranian Americans. Which also means the person you'd vent to about work is often in the same industry, or the same company."],
                n=2, lang="en", sources=[(PEW, "Pew Research Center, 2026"), (CHAPMAN, "Chapman University, 2026")]),
        ])
        + clock_block("America/Los_Angeles", "San Francisco", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Bay Area numbers",
        "Each county has its own front door",
        "The Bay Area is several counties, each with its own line. These two cover San Francisco and San Jose.")
        + cards([
            card("San Francisco", [
                f"The city's 24-hour behavioral health access line: {num('(415) 255-3737')} or {num('(888) 246-3333')}; the health department says it can take calls in any language. "
                f"San Francisco Suicide Prevention answers 24/7 on {num('(415) 781-0500')}."],
                icon="i-phone", lang="en", sources=[(SF_ACCESS, "SFDPH: access line"), (SF_HELP, "SF.gov")]),
            card("San Jose and Santa Clara County", [
                f"The county's behavioral health call center is open 24/7 on {num('(800) 704-0900')}; from a 408, 650 or 669 number, {num('988')} reaches the same center. "
                "Translation is available in every language spoken in the county."],
                icon="i-phone", lang="en", sources=[(SCC_BH, "County of Santa Clara")]),
            ours_card("Online sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. US insurance won't pay, "
                "but a session usually costs less than an uncovered private session in the US. You can use your company's EAP sessions first and continue with us in Farsi."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. Call or text {num('988')}; phone callers can ask for a Farsi interpreter.")
        + f'    {src([(L988, "988 Lifeline: languages")])}\n'
        + reading("Further reading", [
            ("/en/blog/tech-layoff-visa-stress/", "H1B Layoff Stress: Getting Through the First Weeks After Losing Your Job"),
            ("/en/blog/green-card-waiting-anxiety/", "Green Card Waiting Anxiety: How to Live While Your Case Is Pending"),
            ("/en/blog/financial-stress-immigrants-usa/", "Financial Stress Immigrants USA: How Money Worry Hits Sleep and Relationships"),
        ], lang="en")
        + us_others("san-francisco", "en"))
)

en = {
    "path": "en/cities/san-francisco/index.html",
    "description": "Farsi-speaking therapist for Iranians in San Francisco and Silicon Valley: 45-minute online sessions with no referral and no in-network wait, at a time that suits you. For work, visa and relationship stress.",
    "h1_sub": "Online sessions in Farsi, from the Bay Area",
    "tagline": "When your job and your visa are tied together, you need one hour that's only about you.",
    "subtitle": "Video sessions of 45 minutes with no referral. If you're not sure which therapist to start with, the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Therapists for work stress, relationships and anxiety",
                   "p": "Therapists who work with anxiety and burnout, a couples therapist and a psychiatrist for medication questions. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "Common questions from the Bay Area",
    "faqs": [
        {"q": "What times can I book from San Francisco?",
         "a": "Whenever suits you. When you book, we set the session in San Francisco time, so you don't have to work out the time difference."},
        {"q": "I've just been laid off and I'm not doing well. How soon can I get a session?",
         "a": "Tell us on WhatsApp that it's urgent and we'll find you the earliest open slot. If you're in danger right now, call 988 or 911."},
        {"q": "My company has an EAP. Can I still see you?",
         "a": "Yes. EAPs usually only cover their own network, but nothing stops you from continuing therapy in Farsi with us. If your employer or insurer asks, we can write a letter and session certificates."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English. Mention it when you book."},
        {"q": "Can your psychiatrist prescribe for me?",
         "a": "A prescription filled in the US has to come from a US-licensed prescriber. Our psychiatrist assesses you and writes an English report for your doctor."},
    ],
    "cta": {"eb": "From the Bay Area", "h2": "A free 20-minute conversation",
            "p": "Tell us which is heaviest right now: work, the visa, money or your relationship. We suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
