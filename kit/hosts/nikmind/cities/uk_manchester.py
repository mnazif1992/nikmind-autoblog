from eu_common import *

S = "صفحه شهر منچستر"
fa_sections = (
    section("city", head(
        "منچستر · بریتانیا",
        "روانشناس ایرانی در منچستر، برای ماه‌هایی که منتظر نامه‌ی Home Office هستی",
        "در منچستر و شهرهای اطرافش می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع GP، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "منچستر برای بعضی از ایرانی‌ها انتخاب نبوده؛ جایی بوده که فرستاده شده‌اند. طبق آمار وزارت کشور بریتانیا، اوایل مهر ۱۴۰۵ در شمال غرب انگلستان از هر ۱۰ هزار نفر "
            "۲۵ نفر پناهجوی تحت حمایت بودند، بعد از شمال شرق بیشترین نسبت در کشور. خود منچستر با ۱٬۷۱۵ نفر جزو پنج شهری است که بیشترین پناهجو را جا داده‌اند.",
            "ایران هم در آمار همان فصل جزو شش ملیتی است که بیشترین درخواست پناهندگی را در بریتانیا داده‌اند. پشت این عددها آدم‌هایی هستند که در یک خانه‌ی اشتراکی یا هتل، "
            "روزها را با چک کردن ایمیل و شمردن ماه‌ها می‌گذرانند.",
        ])
        + f'    {src([(ASY_SUPPORT, "Home Office، مهر ۱۴۰۵"), (ASY_CLAIMS, "Home Office، درخواست‌های پناهندگی")])}\n'
        + clock_block("Europe/London", "منچستر"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-wait", head(
        "از نگاه یک درمانگر",
        "انتظار، فقط صبر کردن نیست",
        "این‌ها چیزهایی است که در این دوره زیاد پیش می‌آید و می‌شود در جلسه رویش کار کرد.")
        + steps([
            ("بیکاری اجباری",
             "پناهجو فقط وقتی می‌تواند درخواست اجازه‌ی کار بدهد که ۱۲ ماه بدون تقصیر خودش منتظر تصمیم مانده باشد، و تازه آن هم فقط برای شغل‌های فهرست Immigration Salary List. "
             "برای کسی که در ایران مهندس یا معلم بوده، این ماه‌ها حس بی‌مصرف بودن می‌آورد و خواب و اشتها را به هم می‌ریزد."),
            ("مسیری که هنوز در بدن مانده",
             "کسی که از کانال مانش با قایق رد شده، گاهی ماه‌ها بعد هم با صدای آب یا تاریکی شب آرام نمی‌گیرد. کابوس، پریدن از خواب و فرار از یادآوری‌ها نشانه‌هایی است که درمان می‌تواند کمشان کند."),
            ("پزشک و پرستاری که منتظر است",
             "از ۶ فروردین ۱۴۰۵ پزشک‌ها، پرستارها و دیگر کادر درمانِ پناهجو بعد از ۱۲ ماه حق کار دارند. اگر از این گروهی، شاید حالا با سؤال تازه‌ای روبه‌رویی: از کجا دوباره شروع کنم؟"),
        ])
        + f'    {src([(ASY_PTW, "GOV.UK، کار در دوران پناهجویی"), (ASY_PTW_HEALTH, "NHS Employers")])}\n'
        + cards([ours_card("چرا جلسه‌ی فارسی کمک می‌کند", [
            "گفتن بعضی چیزها با مترجم یا به زبانی که هنوز کامل نیست سخت است. با درمانگر نیک‌مایند می‌توانی به زبان خودت حرف بزنی. "
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ NHS هزینه‌ی جلسه را نمی‌دهد."],
            f"{S} · انتظار")]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در منچستر بزرگ",
        "خط ۰۸۰۰ بسته شد؛ حالا ۱۱۱ و پیامک",
        None)
        + cards([
            card("NHS 111 و پیامک فوری", [
                f"از آبان ۱۴۰۴ خط ۰۸۰۰ سلامت روان منچستر بزرگ بسته شده است. حالا {num('111')} را می‌گیری و گزینه‌ی سلامت روان را انتخاب می‌کنی. "
                f"اگر حرف زدن سخت است، شبانه‌روز می‌توانی به {num('07480 635134')} پیامک بدهی."],
                icon="i-phone", sources=[(GM_TEXT, "GMMH")]),
            card("فضاهای کمک در محله", [
                "هر بخش منچستر بزرگ یک فضای حضوری برای بحران دارد که سازمان‌های محلی اداره‌اش می‌کنند؛ جایی که می‌شود بدون نوبت رفت و با کسی حرف زد. ساعت‌ها فرق می‌کند."],
                icon="i-map-pin", sources=[(GM_SPACES, "GM Integrated Care")]),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('999')} تماس بگیر. Samaritans با {num('116 123')} شبانه‌روز و رایگان جواب می‌دهد.")
        + f'    {src([(NHS_LINES, "NHS، خطوط کمک")])}\n'
        + reading("برای خواندن", [
            ("/blog/mental-health-after-immigration/", "سلامت روان بعد از مهاجرت: راهنمای ایرانیان خارج از کشور"),
            ("/blog/anxiety-after-immigration/", "اضطراب بعد از مهاجرت: چرا می‌آید و چه کاری از دستت برمی‌آید"),
            ("/blog/homesickness-family-after-immigration/", "دلتنگی خانواده بعد از مهاجرت: چرا گاهی شدیدتر می‌شود و چه کمکی می‌کند"),
        ])
        + near("manchester", ["uk"], "شهرهای دیگر بریتانیا"))
)

PICK = ["meysam-nikdanesh", "yousef-asmari", "hani-rahimi", "nazanin-mirzakhani", "mohammad-ghazanfari"]

fa = {
    "path": "cities/manchester/index.html",
    "description": "روانشناس ایرانی در منچستر: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی برای ماه‌های انتظار پناهندگی، بیکاری اجباری و خاطره‌ی مسیر. ۱۱۱ و پیامک فوری منچستر بزرگ، و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از منچستر",
    "tagline": "وقتی زندگی منتظر یک نامه است، لازم نیست تنها منتظر بمانی.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند و ارجاع لازم ندارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و برای دانشجوها تخفیف داریم.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای انتظار، اضطراب و تروما",
                   "p": "روانشناس‌های بالینی و روان‌درمانگرهایی که با اضطراب، افسردگی و تجربه‌های سخت کار می‌کنند.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "پرسش‌های رایج از منچستر",
    "faqs": [
        {"q": "از منچستر چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت منچستر هماهنگ می‌کنیم."},
        {"q": "پرونده‌ی پناهندگی‌ام هنوز باز است؛ جلسه با شما رویش اثری دارد؟",
         "a": "جلسه‌ها محرمانه‌اند، ضبط نمی‌شوند و یادداشت‌ها فقط در اختیار درمانگر است. ما درباره‌ی پرونده مشاوره‌ی حقوقی نمی‌دهیم؛ برای آن با وکیل یا سازمان‌های کمک‌رسان حرف بزن."},
        {"q": "اگر برای جلسه پول کافی نداشته باشم چه؟",
         "a": "در گفت‌وگوی رایگان اول وضعیتت را بگو. برای دانشجوها تخفیف داریم و درباره‌ی راه‌های دیگر هم در واتس‌اپ صحبت می‌کنیم."},
        {"q": "کابوس‌ها و پریدن از خواب از مسیر آمدن است؛ کار درمانگر چیست؟",
         "a": "اول کمک به آرام‌تر شدن بدن و خواب، بعد اگر آماده بودی، کار روی خود خاطره. اگر لازم باشد، روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش انگلیسی می‌نویسد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از منچستر", "h2": "از یک گفت‌وگوی ۲۰ دقیقه‌ای شروع کن",
            "p": "به زبان خودت بگو این ماه‌ها چطور گذشته؛ درمانگری پیشنهاد می‌شود که با همین تجربه‌ها آشناست."},
}

# ---------------------------------------------------------------- English
E = "City page Manchester (EN)"
en_sections = (
    section("city", head(
        "Manchester · United Kingdom",
        "A Farsi-speaking therapist in Manchester, while life waits on a Home Office decision",
        "Wherever you are in Greater Manchester, NikMind offers 45-minute online sessions in Farsi or English with no GP referral, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("The North West hosts more than its share", [
                "At the end of September 2026 the North West had 25 supported asylum seekers per 10,000 residents, second only to the North East, and Manchester itself housed 1,715. Iran is one of the six nationalities making the most asylum claims in the UK.",
                "Some Iranians in Manchester came on student or work visas; others came by small boat and were dispersed here. Both can end up in the same waiting room of uncertainty."],
                n=1, lang="en", sources=[(ASY_SUPPORT, "Home Office, Sept 2026"), (ASY_CLAIMS, "Home Office, asylum claims")]),
            card("Twelve months before you can even ask to work", [
                "People seeking asylum can only apply for permission to work after waiting 12 months through no fault of their own, and then mostly for Immigration Salary List jobs. Since 26 March 2026, doctors, nurses and other health professionals can work after 12 months.",
                "For a trained engineer, teacher or nurse, that year can feel like losing yourself. It's a common thread in sessions, alongside sleep problems and memories of the journey."],
                n=2, lang="en", sources=[(ASY_PTW, "GOV.UK"), (ASY_PTW_HEALTH, "NHS Employers")]),
        ])
        + clock_block("Europe/London", "Manchester", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Greater Manchester",
        "The 0800 line has gone; 111 and a text line replace it",
        None)
        + cards([
            card("NHS 111 and urgent text support", [
                f"Greater Manchester's 0800 mental health helpline closed in November 2025. Call {num('111')} and choose the mental health option, or text {num('07480 635134')}, 24/7."],
                icon="i-phone", lang="en", sources=[(GM_TEXT, "GMMH")]),
            card("Community crisis spaces", [
                "Each borough has a drop-in space run by local organisations where you can talk to someone without an appointment. Opening times vary."],
                icon="i-map-pin", lang="en", sources=[(GM_SPACES, "GM Integrated Care")]),
            ours_card("Sessions with NikMind", [
                "Some things are hard to say through an interpreter. Our therapists, based in Tehran and licensed by Iran's Psychology and Counselling Organization or Medical Council, work in Farsi or English. The NHS won't cover sessions."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('999')}. Samaritans answer free, 24/7, on {num('116 123')}.")
        + f'    {src([(NHS_LINES, "NHS: helplines")])}\n'
        + reading("More to read", [
            ("/en/blog/mental-health-after-immigration/", "Mental Health After Immigration: A Guide for Iranians Abroad"),
            ("/en/blog/anxiety-after-immigration/", "Anxiety After Immigration: Why It Happens and What Helps"),
        ], lang="en")
        + near("manchester", ["uk"], "More in the UK", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/manchester/index.html",
    "description": "Farsi-speaking therapist in Manchester: 45-minute online sessions in Farsi or English for the months of asylum waiting, enforced idleness and memories of the journey. NHS 111 and Greater Manchester's text line. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Manchester",
    "tagline": "When life is waiting on a letter, you don't have to wait alone.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for waiting, anxiety and trauma",
                   "p": "Clinical psychologists and psychotherapists who work with anxiety, low mood and hard experiences.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "Common questions from Manchester",
    "faqs": [
        {"q": "What times can I book from Manchester?",
         "a": "Whenever suits you. When you book, we set the session in UK time."},
        {"q": "My asylum case is still open. Is therapy confidential?",
         "a": "Yes. Sessions aren't recorded and notes stay with your therapist. We don't give legal advice; for your case, speak to a solicitor or an advice organisation."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "I can't afford much right now. What can I do?",
         "a": "Tell us in the free first conversation. Students get a discount, and we can talk through options on WhatsApp."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it's processed within 72 hours."},
    ],
    "cta": {"eb": "From Manchester", "h2": "Start with a free 20-minute conversation",
            "p": "Tell us, in your own language, how these months have been. We'll suggest a therapist who knows this kind of experience."},
}

PAGES = [fa, en]
