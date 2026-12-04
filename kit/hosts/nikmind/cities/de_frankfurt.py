from de_common import *

S = "صفحه شهر فرانکفورت"
fa_sections = (
    section("city", head(
        "فرانکفورت · هسن",
        "روانشناس ایرانی در فرانکفورت: شهر برج‌های اداری، فرودگاه و کارهای عقب‌افتاده",
        "از فرانکفورت می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع، بدون صف بیمه، و در هر ساعتی که برایت راحت است، حتی بعد از یک روز کاری طولانی.",
        eyebrow_icon="i-map-pin")
        + prose([
            "فرانکفورت از بین‌المللی‌ترین شهرهای آلمان است: آخر ۲۰۲۳، ۳۱٫۷ درصد ساکنانش تابعیت خارجی داشتند و از ۱۷۹ کشور دنیا در این شهر کسی زندگی می‌کرد. "
            "اینجا کسی به لهجه‌ات خیره نمی‌شود. ولی وقتی همه از جای دیگری آمده‌اند و هر کس سرش به کار خودش است، دوستی‌ها هم اغلب موقت و کاری می‌مانند.",
        ])
        + f'    {src([(FFM_FOREIGN, "اداره‌ی آمار فرانکفورت، ۲۰۲۴")])}\n'
        + cards([
            card("کاری که تمام نمی‌شود", [
                "بانک، مشاوره، فرودگاه، داروسازی. در خیلی از این شغل‌ها ساعت کار از روی کاغذ معلوم نیست و ایمیل تا نیمه‌شب می‌آید. "
                "کسی که با ویزای کار آمده، معمولاً سخت‌تر می‌تواند «نه» بگوید؛ چون حس می‌کند اقامتش هم به همین کار بند است."],
                n=1, tone="tone-sand"),
            card("کنسولگری‌ای که دیگر نیست", [
                "از آبان ۱۴۰۳ آلمان هر سه سرکنسولگری ایران را، از جمله کنسولگری فرانکفورت، بست و فقط سفارت برلین باز ماند. "
                "برای خیلی‌ها کارهای اداری مربوط به ایران، از تمدید گذرنامه تا وکالت‌نامه برای کارهای پدر و مادر، حالا سفر و هماهنگی بیشتری می‌خواهد. "
                "دلشوره‌ی این کارهای کوچک وقتی با نگرانی برای خانواده جمع شود، کم نیست."],
                n=2, tone="tone-powder", sources=[(CONSULATES, "AP، آبان ۱۴۰۳")]),
            card("فرودگاهی که هم استقبال است، هم بدرقه", [
                "در فرانکفورت فرودگاه جزئی از زندگی روزمره است: پدر و مادری که برای چند ماه آمده‌اند و حالا برمی‌گردند، دوستی که برای همیشه رفته، و چمدانی که هر بار سنگین‌تر بسته می‌شود. "
                '<a href="/blog/homesickness-family-after-immigration/">بخوان: دلتنگی خانواده بعد از مهاجرت</a>'],
                n=3, tone="tone-coral"),
        ])
        + clock_block("Europe/Berlin", "فرانکفورت"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "کمک در فرانکفورت",
        "خدمت بحران شهر از عصر تا نیمه‌شب",
        "فرانکفورت از ۱۹۹۸ خدمت بحران روانی‌اجتماعی دارد که بیشتر ساعت‌هایی را پوشش می‌دهد که مطب‌ها بسته‌اند.")
        + cards([
            card("Psychosozialer Krisendienst Frankfurt", [
                f"{num('069 611375')}: دوشنبه تا جمعه ۱۷ تا ۱ بامداد، شنبه و یکشنبه و تعطیلات ۹ تا ۱ بامداد. برای تماس پزشکی در شب و آخر هفته هم راهنمایی می‌کند."],
                icon="i-phone", sources=[(FFM_KRISE, "دانشگاه گوته فرانکفورت"), (FFM_1998, "پارلمان هسن، ۱۴۰۴")]),
            card("Telefonseelsorge", [
                f"سراسری، رایگان و شبانه‌روزی: {num('0800 111 0 111')} یا {num('0800 111 0 222')}."],
                icon="i-phone", sources=[(TS_DE, "Hamburg.de، خطوط سراسری")]),
        ])
        + inline_cta("یک ساعت در هفته، به زبان خودت",
                     "درمانگرهای نیک‌مایند در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. Krankenkasse معمولاً هزینه را نمی‌دهد، "
                     "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آلمان کم‌هزینه‌تر است.",
                     f"{S} · میانه", "سلام، از فرانکفورت پیام می‌دهم و درباره‌ی جلسه سؤال دارم.")
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('112')} تماس بگیر. Krisendienst فرانکفورت ({num('069 611375')}) عصرها و آخر هفته جواب می‌دهد و Telefonseelsorge ({num('0800 111 0 111')}) شبانه‌روزی است.")
        + reading("برای خواندن", [
            ("/blog/homesickness-family-after-immigration/", "دلتنگی خانواده بعد از مهاجرت: چرا گاهی شدیدتر می‌شود و چه کمکی می‌کند"),
            ("/blog/culture-shock-germany/", "شوک فرهنگی در آلمان: چیزهایی که ایرانی‌ها را غافلگیر می‌کند و اثرش روی روان"),
            ("/blog/iranian-psychiatrist-germany/", "روانپزشک ایرانی در آلمان: کی لازم است و چه راه‌هایی داری"),
        ])
        + de_others("frankfurt"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "zahra-rezazadeh", "ali-nazemzadeh", "mohammadreza-mohseni", "sareh-askari"]

fa = {
    "path": "cities/frankfurt/index.html",
    "description": "روانشناس ایرانی در فرانکفورت: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و صف بیمه. برای فرسودگی کاری، دلتنگی و دلشوره‌ی کارهای اداری ایران بعد از بسته شدن کنسولگری. Krisendienst فرانکفورت و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از فرانکفورت",
    "tagline": "بعد از آخرین جلسه‌ی کاری، یک جلسه برای خودت.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع نمی‌خواهد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "درمانگرهایی برای فرسودگی، اضطراب و رابطه",
                   "p": "روان‌درمانگر، درمانگر فردی، زوج‌درمانگر و روانپزشک. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 2, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از فرانکفورت",
    "faqs": [
        {"q": "از فرانکفورت چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد، حتی بعد از کار یا وقت ناهار. موقع رزرو، وقت جلسه را با ساعت فرانکفورت هماهنگ می‌کنیم."},
        {"q": "کارفرمایم برنامه‌ی کمک به کارکنان (EAP) دارد. باز هم با شما جلسه بگیرم؟",
         "a": "EAP معمولاً چند جلسه‌ی کوتاه می‌دهد. اگر می‌خواهی درمان را بلندمدت‌تر و به فارسی ادامه دهی، می‌شود با ما جلسه داشت. اگر کارفرما مدرکی بخواهد، گواهی جلسه می‌نویسیم."},
        {"q": "جلسه محرمانه است؟ کارفرما خبردار می‌شود؟",
         "a": "نه. جلسه‌ها ضبط نمی‌شوند و پرونده فقط در اختیار درمانگر است. ما با کارفرمای تو تماسی نداریم، مگر اینکه خودت گواهی بخواهی."},
        {"q": "اگر جلسه‌ی اول را دوست نداشتم چه؟",
         "a": "بگو. درمانگر را بی‌هزینه عوض می‌کنیم و اگر بازپرداخت بخواهی، ظرف ۷۲ ساعت انجامش می‌دهیم."},
    ],
    "cta": {"eb": "از فرانکفورت", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده."},
}

# ---------------------------------------------------------------- English
E = "City page Frankfurt (EN)"
en_sections = (
    section("city", head(
        "Frankfurt · Hesse",
        "A Farsi-speaking therapist in Frankfurt, after the last meeting of the day",
        "Online sessions of 45 minutes in Farsi or English, with no referral or insurance queue, at whatever time suits you.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("One of Germany's most international cities", [
                "At the end of 2023, 31.7% of Frankfurt's residents held a foreign passport, from 179 countries. Nobody stares at your accent, but friendships often stay work-shaped."],
                n=1, lang="en", sources=[(FFM_FOREIGN, "Frankfurt Statistics, 2024")]),
            card("No more consulate in town", [
                "Since November 2024, Germany has closed all three Iranian consulates, including Frankfurt's, leaving only the embassy in Berlin. "
                "If you're the one handling a parent's paperwork in Iran, that is one more errand that now takes a trip and a lot of coordination."],
                n=2, lang="en", sources=[(CONSULATES, "AP, Oct 2024")]),
        ])
        + clock_block("Europe/Berlin", "Frankfurt", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Frankfurt",
        "A city crisis service for evenings and weekends",
        None)
        + cards([
            card("Psychosozialer Krisendienst Frankfurt", [
                f"{num('069 611375')}: Monday to Friday 5 pm to 1 am, weekends and holidays 9 am to 1 am. Running since 1998."],
                icon="i-phone", lang="en", sources=[(FFM_KRISE, "Goethe University Frankfurt"), (FFM_1998, "Hesse state parliament, 2025")]),
            ours_card("Sessions with NikMind", [
                "Licensed in Iran by the Psychology and Counselling Organization or the Medical Council, our therapists work from Tehran. There's no Krankenkasse cover, "
                "but the fee is usually below a private session in Frankfurt. Nothing is recorded, and your employer never hears from us."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-briefcase", "tone-sand", "Burnout in finance and consulting",
                  "Emails after midnight and a permit tied to the job make it hard to say no. Therapy is one hour a week that isn't about performance.",
                  f"{E} · work", "Individual Therapy", lang="en"),
            topic("i-users", "tone-mint", "Second generation",
                  "Parents who still think in Farsi, a life that runs in German and English. Sessions in English if that's easier.",
                  f"{E} · identity", "Individual Therapy", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. Telefonseelsorge answers 24/7 on {num('0800 111 0 111')}.")
        + f'    {src([(TS_DE, "Hamburg.de: national crisis lines")])}\n'
        + reading("More to read", [
            ("/en/blog/homesickness-family-after-immigration/", "How to Deal With Homesickness Abroad When You Miss Your Family"),
            ("/en/blog/culture-shock-germany/", "Culture Shock in Germany: What Surprises Iranians and How It Affects You"),
        ], lang="en")
        + de_others("frankfurt", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/frankfurt/index.html",
    "description": "Farsi-speaking therapist for Iranians in Frankfurt: 45-minute online sessions in Farsi or English, no referral or insurance queue. For burnout, homesickness and family worries. Frankfurt's crisis service and a free first conversation.",
    "h1_sub": "Online sessions in Farsi, from Frankfurt",
    "tagline": "After the last meeting of the day, one for you.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Therapists for burnout, anxiety and relationships",
                   "p": "A psychotherapist, an individual therapist, a couples therapist and a psychiatrist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 2, 4],
    "faq_h2": "Common questions from Frankfurt",
    "faqs": [
        {"q": "What times can I book from Frankfurt?",
         "a": "Whenever suits you, including after work or at lunchtime. When you book, we set the session in Frankfurt time."},
        {"q": "Is it confidential? Will my employer know?",
         "a": "No. Sessions are never recorded and your file stays with your therapist. We don't contact employers unless you ask us for a certificate."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "What if I don't click with the first therapist?",
         "a": "Tell us and we'll switch you for free. Refunds, if you ask for one, go through within 72 hours."},
    ],
    "cta": {"eb": "From Frankfurt", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
