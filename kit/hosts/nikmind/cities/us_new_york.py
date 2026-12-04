from us_common import *

S = "صفحه شهر نیویورک"
fa_sections = (
    section("city", head(
        "نیویورک، لانگ‌آیلند و نیوجرسی",
        "روانشناس ایرانی در نیویورک: برای شهری که هیچ‌وقت کُند نمی‌شود",
        "در نیویورک می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع، بدون رفت‌وآمد در شهر، و در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("۱٫۴ درصد", [
                "در پیمایش مسکن ۲۰۲۳ شهر نیویورک، فقط ۱٫۴ درصد آپارتمان‌های اجاره‌ای خالی بود؛ کمترین رقم از ۱۹۶۸ تا حالا. "
                "برای آپارتمان‌های زیر ۲٬۴۰۰ دلار این عدد حتی به زیر یک درصد رسیده بود.",
                "عدد خشکی است، ولی در زندگی روزمره معنایش آشناست: هم‌خانه‌ای که دلت نمی‌خواهد، رفت‌وآمد طولانی، دو شغل، و این حس که اگر یک لحظه بایستی عقب می‌افتی. "
                "فرسودگی در نیویورک معمولاً شکل تنبلی ندارد؛ شکل کسی را دارد که هیچ‌وقت نمی‌ایستد. "
                '<a href="/blog/burnout-in-new-york/">بخوان: فرسودگی کاری مهاجران در نیویورک</a>'],
                n=1, sources=[(NYC_VAC, "NYC HPD، پیمایش مسکن ۲۰۲۳")]),
            card("۴۵ هزار نفر در یک منطقه‌ی شلوغ", [
                "مرکز پژوهشی پیو جمعیت ایرانی‌آمریکایی منطقه‌ی شهری نیویورک را حدود ۴۵ هزار نفر برآورد می‌کند؛ بعد از لس‌آنجلس، بیشتر از هر منطقه‌ی شهری دیگر آمریکا. "
                "ولی در شهری به این بزرگی، این جمع پخش است: از منهتن و بروکلین تا لانگ‌آیلند و نیوجرسی."],
                n=2, sources=[(PEW, "Pew Research Center، ۲۰۲۶")]),
        ])
        + clock_block("America/New_York", "نیویورک"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-generations", head(
        "گریت‌نک، لانگ‌آیلند",
        "جامعه‌ای نزدیک، و نسلی که راه خودش را می‌خواهد",
        None)
        + prose([
            "گریت‌نک، در ساحل شمالی لانگ‌آیلند، یکی از شناخته‌شده‌ترین محله‌های یهودیان ایرانی در دنیاست. دو جامعه‌ی مشهدی و تهرانی دارد "
            "و بیشترشان در سال‌های بعد از انقلاب، به‌خصوص در دهه‌ی ۱۹۸۰، به آنجا رسیدند. "
            "به نوشته‌ی لانگ‌آیلند پرس، ازدواج از راه آشنایی خانواده‌ها هنوز رایج است و طلاق «هنوز نسبتاً کم است»؛ بیست سال پیش تقریباً شنیده نمی‌شد. "
            "همان گزارش می‌گوید نسل‌های جوان‌تر کمتر به آن محله بسته‌اند و بعضی خانواده‌های جوان به حومه‌های دیگر یا فلوریدا می‌روند.",
        ])
        + f'    {src([(GN_LIP, "Long Island Press، ۲۰۲۵")])}\n'
        + topics([
            topic("i-heart-handshake", "tone-coral", "تصمیم درباره‌ی ازدواج، وقتی همه نظر دارند",
                  "انتخاب همسر، ماندن در رابطه‌ای که خوب نیست، یا فکرِ جدایی، وقتی جمع اطرافت کوچک و نزدیک است. جلسه جایی است که فقط نظر خودت مهم است.",
                  f"{S} · رابطه", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-iranians-abroad/", "بخوان: مشاوره ازدواج برای ایرانیان خارج از کشور")),
            topic("i-users", "tone-mint", "بین انتظار خانواده و زندگی خودت",
                  "برای جوانی که هم خانواده‌اش را دوست دارد و هم نمی‌خواهد زندگی‌اش را از روی نقشه‌ی آن‌ها بسازد. این دو با هم جمع می‌شوند، ولی معمولاً نه بدون کمک.",
                  f"{S} · نسل دوم", "درمان فردی",
                  read=("/blog/iranian-american-parents-and-kids/", "بخوان: شکاف نسلی والدین ایرانی و فرزندان آمریکایی")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در نیویورک",
        "۹۸۸ نیویورک فارسی هم جواب می‌دهد",
        None, small=True)
        + cards([
            card("NYC 988، همان NYC Well سابق", [
                f"تماس یا پیامک به {num('988')}، شبانه‌روزی و رایگان. در تماس تلفنی برای بیش از ۲۰۰ زبان مترجم دارد و درباره‌ی وضعیت اقامت سؤال نمی‌کند."],
                icon="i-phone", sources=[(NYC_988, "NYC.gov، خدمات سلامت برای مهاجران")]),
            card("NYC Mental Health Connect", [
                "سامانه‌ای که شهر در مهر ۱۴۰۵ راه انداخت و بیش از ۶۰۰ ارائه‌دهنده‌ی خدمات سلامت روان را دارد. "
                "می‌شود بر اساس زبان، نوع بیمه و نزدیک‌ترین نوبت خالی جست‌وجو کرد."],
                icon="i-search", sources=[(NYC_CONNECT, "NYC Mayor's Office، ۲۰۲۶")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی آمریکا هزینه را نمی‌دهد، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در نیویورک کم‌هزینه‌تر است، و لازم نیست وسط روز از این سر شهر به آن سر بروی."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. NYC 988 با تماس یا پیامک به {num('988')} شبانه‌روز جواب می‌دهد.")
        + reading("برای خواندن", [
            ("/blog/burnout-in-new-york/", "فرسودگی کاری مهاجران در نیویورک: وقتی سرعت شهر از توانت جلو می‌زند"),
            ("/blog/financial-stress-immigrants-usa/", "استرس مالی بعد از مهاجرت به آمریکا: وقتی نگرانی پول خواب و رابطه را می‌گیرد"),
            ("/blog/iranian-american-parents-and-kids/", "شکاف نسلی والدین ایرانی و فرزندان آمریکایی: پلی بین دو دنیا"),
        ])
        + us_others("new-york"))
)

PICK = ["meysam-nikdanesh", "mohammadreza-mohseni", "mohammadhossein-farvardin", "negin-milani", "zahra-rezazadeh", "sareh-askari"]

fa = {
    "path": "cities/new-york/index.html",
    "description": "روانشناس ایرانی در نیویورک، لانگ‌آیلند و نیوجرسی: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و رفت‌وآمد، در هر ساعتی که راحتی. برای فرسودگی، ازدواج و رابطه، و فاصله‌ی نسل‌ها. NYC 988 با مترجم فارسی. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از نیویورک",
    "tagline": "شهر صبر نمی‌کند؛ تو می‌توانی یک ساعت بایستی.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. اگر نمی‌دانی از کجا شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "شش درمانگر، از فرسودگی تا رابطه",
                   "p": "زوج‌درمانگر و روان‌درمانگرهای رابطه برای تصمیم‌های بزرگ زندگی مشترک، روانشناس بالینی برای اضطراب، و روانپزشک برای بی‌خوابی و فرسودگی‌ای که دارو هم می‌خواهد. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از نیویورک",
    "faqs": [
        {"q": "از نیویورک چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد، حتی ساعت ناهار یا بعد از کار. موقع رزرو، وقت جلسه را با ساعت نیویورک هماهنگ می‌کنیم."},
        {"q": "می‌خواهم درباره‌ی جدایی فکر کنم ولی خانواده نباید بداند؛ محرمانه می‌ماند؟",
         "a": "بله. حرف‌های جلسه بین تو و درمانگر می‌ماند، جلسه ضبط نمی‌شود و ما با خانواده‌ات تماس نمی‌گیریم، مگر خطر جدی برای جان کسی در میان باشد."},
        {"q": "من و همسرم با هم زوج‌درمانی می‌خواهیم؛ یکی‌مان فارسی بلد نیست.",
         "a": "اشکالی ندارد. درمانگرهایی داریم که جلسه به انگلیسی هم دارند؛ موقع رزرو بگو تا مناسب‌ترین درمانگر پیشنهاد شود."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که در داروخانه‌ی آمریکا پیچیده شود باید از پزشک دارای مجوز آمریکا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از نیویورک", "h2": "۲۰ دقیقه برای خودت، رایگان",
            "p": "بگو کار است، رابطه است یا خانواده. درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده، در ساعتی که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "City page New York (EN)"
en_sections = (
    section("city", head(
        "New York, Long Island & New Jersey",
        "A Farsi-speaking therapist in New York, without crossing town",
        "From anywhere in the New York area you can book 45-minute online sessions with NikMind, in Farsi or English, with no referral and at a time that suits you. "
        "Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("A city that doesn't slow down", [
                "New York City's rental vacancy rate fell to 1.4% in the 2023 Housing and Vacancy Survey, the lowest since 1968. "
                "Roommates you'd rather not have, long commutes, a second job: burnout here rarely looks like laziness. It looks like someone who never stops. "
                '<a href="/en/blog/burnout-in-new-york/">Read: Immigrant burnout in New York</a>'],
                n=1, lang="en", sources=[(NYC_VAC, "NYC HPD, 2023 HVS")]),
            card("Close families, big decisions", [
                "Pew puts the New York metro's Iranian-American population at about 45,000, second only to Los Angeles. On Long Island, Great Neck's Mashadi and Tehrani Jewish communities "
                "are among the best known anywhere; the Long Island Press notes that matchmaking is still common and divorce \"remains fairly uncommon\". "
                "If you're second generation and weighing a marriage, a breakup or simply a life that doesn't follow the family plan, it helps to talk it through with someone outside the circle."],
                n=2, lang="en", sources=[(PEW, "Pew Research Center, 2026"), (GN_LIP, "Long Island Press, 2025")]),
        ])
        + clock_block("America/New_York", "New York", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in New York",
        "NYC 988 and a new way to find a therapist",
        None)
        + cards([
            card("NYC 988 (formerly NYC Well)", [
                f"Call or text {num('988')}, free and 24/7. Phone interpreters for 200+ languages, and no questions about immigration status."],
                icon="i-phone", lang="en", sources=[(NYC_988, "NYC.gov")]),
            card("NYC Mental Health Connect", [
                "Launched by the city in October 2026, it lists more than 600 providers you can filter by language, insurance and appointment availability."],
                icon="i-search", lang="en", sources=[(NYC_CONNECT, "NYC Mayor's Office, 2026")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. US insurance won't pay, but a session usually costs less "
                "than an uncovered private session in New York, and there's no commute."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. NYC 988 answers calls and texts on {num('988')}, 24/7.")
        + reading("More to read", [
            ("/en/blog/burnout-in-new-york/", "Burnout in New York: When the City Moves Faster Than You Can"),
            ("/en/blog/iranian-american-parents-and-kids/", "Iranian American Parents and Kids: Building a Bridge Between Two Worlds"),
        ], lang="en")
        + us_others("new-york", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/new-york/index.html",
    "description": "Farsi-speaking therapist for Iranians in New York, Long Island and New Jersey: 45-minute online sessions in Farsi or English, no referral, no commute, at a time that suits you. For burnout, relationships and family expectations. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from New York",
    "tagline": "The city won't slow down. You can, for an hour.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. If you're not sure where to start, the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Six therapists, from burnout to relationships",
                   "p": "A couples therapist and relationship psychotherapists for big shared decisions, a clinical psychologist for anxiety and a psychiatrist for sleep problems and burnout that may need medication. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "Common questions from New York",
    "faqs": [
        {"q": "What times can I book from New York?",
         "a": "Whenever suits you, a lunch break or after work included. When you book, we set the session in New York time."},
        {"q": "I'm thinking about a separation and my family mustn't know. Is it confidential?",
         "a": "Yes. What you say stays between you and your therapist, sessions are never recorded and we don't contact your family. The one exception is a serious risk to your life or someone else's."},
        {"q": "My partner isn't Iranian. Can we do couples sessions in English?",
         "a": "Yes. Tell us when you book and we'll suggest a therapist who works with couples in English."},
        {"q": "Can your psychiatrist prescribe medication?",
         "a": "A prescription filled at a US pharmacy has to come from a US-licensed clinician. Our psychiatrist can assess you and write an English report for your own doctor."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it is processed within 72 hours."},
    ],
    "cta": {"eb": "From New York", "h2": "20 minutes for yourself, free",
            "p": "Tell us whether it's work, a relationship or family. We'll suggest a therapist who has worked with the same thing, at a time that suits you."},
}

PAGES = [fa, en]
