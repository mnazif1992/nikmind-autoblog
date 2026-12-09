from nord_common import *

S = "صفحه شهر استکهلم"
fa_sections = (
    section("city", head(
        "استکهلم · سوئد",
        "روانشناس ایرانی در استکهلم، از سولنا تا یارفالا",
        "از هر جای استکهلم و حومه‌اش می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع vårdcentral و بدون صف، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "طبق آمار SCB، آخر ۲۰۲۵ در خود شهر استکهلم <b>۱۲٬۴۱۹</b> نفر متولد ایران زندگی می‌کردند و در کل استان استکهلم <b>۳۲٬۸۵۲</b> نفر. "
            "سال ۲۰۰۰ عدد استان ۱۷٬۴۲۱ بود؛ یعنی در ۲۵ سال تقریباً دو برابر شده، و بیشترِ این رشد بیرون از شهر اتفاق افتاده است.",
            "سولنا ۲٬۷۱۵ نفر، یارفالا ۲٬۶۵۰ و سولنتونا ۲٬۱۹۷. اگر در یکی از این‌ها خانه داری و هر روز با pendeltåg به شهر می‌آیی، استثنا نیستی؛ تصویر معمول ایرانیِ استکهلم همین است.",
        ])
        + f'    {src([(SCB_2025, "SCB، جدول TAB6646، پایان ۲۰۲۵"), (SCB_2025_SUB, "SCB، کمون‌های حومه"), (SCB_2000, "SCB، جدول TAB6030، سال ۲۰۰۰")])}\n'
        + clock_block("Europe/Stockholm", "استکهلم"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-generations", head(
        "دو نسل در یک شهر",
        "یکی نگران پدر و مادرش است، یکی نگران تمدید اقامتش",
        "استکهلم هم خانه‌ی کسانی است که دهه‌ی شصت خورشیدی آمدند، هم مقصد مهندس‌هایی که چند سال پیش با قرارداد کار رسیدند. "
        "این دو گروه کمتر همدیگر را می‌بینند، ولی هر دو این روزها با یک چیز درگیرند: آینده‌ای که دست خودشان نیست.")
        + cards([
            card("وقتی مادر سوئدی را فراموش می‌کند", [
                "پاییز ۲۰۱۰ شرکت Kavat Vård در تنستا خانه‌ی سالمندان «Persikan» را برای فارسی‌زبان‌ها باز کرد. گزارش بازرسی شهر در ۲۰۲۳ می‌گوید بیشتر کارکنانش فارسی حرف می‌زنند و عیدها و جشن‌های ایرانی آنجا برگزار می‌شود.",
                "پژوهشی که سال ۲۰۲۳ در یک خانه‌ی سالمندان فرهنگی برای ایرانی‌های مبتلا به دمانس در سوئد انجام شد، نشان می‌دهد زبان دوم با بیماری کم‌رنگ می‌شود و خاطره‌های دور از امروز پررنگ‌تر. "
                "خیلی از این پدر و مادرها دیر و برای کنار بچه‌ها بودن آمده بودند.",
                "از نگاه یک درمانگر، سخت‌ترین بخش این ماجرا اغلب مال بچه‌هاست: حس گناه وقتی پدر یا مادر را به خانه‌ی سالمندان می‌سپاری، و سوگ برای کسی که هنوز زنده است ولی دیگر تو را مثل قبل نمی‌شناسد."],
                icon="i-heart", sources=[(STH_PERSIKAN, "Sveriges Radio، ۲۰۱۱"), (STH_PERSIKAN_2023, "شهر استکهلم، گزارش ۲۰۲۳"), (SE_DEMENTIA, "Journal of Cross-Cultural Gerontology، ۲۰۲۳")]),
            card("تمدید اجازه‌ی کار، با قاعده‌ی تازه", [
                "از ۱۱ خرداد ۱۴۰۵ حقوقِ متقاضی اجازه‌ی کار در سوئد باید دست‌کم ۹۰ درصد میانه‌ی حقوق کشور باشد. برای تمدیدها یک دوره‌ی گذار گذاشتند که ۱۰ آذر تمام شد؛ "
                "به گفته‌ی Migrationsverket از ۱۱ آذر ۱۴۰۵ همین سقف تازه برای تمدید هم حساب می‌شود.",
                "کسی که اقامتش به یک قرارداد و یک عدد بسته است، معمولاً سر کار کمتر «نه» می‌گوید، دیرتر شغل عوض می‌کند و شب‌های پیش از جواب پرونده بد می‌خوابد. "
                "اگر تو هم در این وضعیتی، جلسه جای خوبی است برای جدا کردن ترسِ واقعی از ترسی که فقط در سرت بزرگ شده."],
                icon="i-briefcase", sources=[(SE_WORK_2026, "Migrationsverket، قواعد ۱ ژوئن ۲۰۲۶"), (SE_WORK_RENEW, "Migrationsverket، دوره‌ی گذار تمدید")]),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در استکهلم",
        "پیش از صف، یک راه آنلاین هم داری",
        None)
        + cards([
            card("Internetpsykiatri در هودینگه", [
                "Region Stockholm یک واحد درمان اینترنتی دارد که از هر جای سوئد می‌شود به آن درخواست داد: KBT برای افسردگی، اضطراب اجتماعی، پانیک، OCD، بی‌خوابی و اضطراب سلامتی، با تمرین‌های هفتگی و تماس آنلاین با روانشناس. "
                "هزینه‌اش همان هزینه‌ی معمول ویزیت است. اگر خواندن متن سوئدی برایت راحت است، این گزینه را جدی بگیر."],
                icon="i-net", sources=[(STH_INTERNETPSYK, "1177، کارت Internetpsykiatri"), (STH_KBT, "1177 Stockholm، KBT via nätet")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای نیک‌مایند در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. Region Stockholm هزینه‌ی جلسه را نمی‌دهد؛ "
                "با این حال یک جلسه معمولاً از جلسه‌ی خصوصی بی‌پوشش در استکهلم ارزان‌تر است، صف ندارد و حرف‌هایت را به زبان خودت می‌زنی."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('112')} را بگیر. اورژانس روانپزشکی بیمارستان S:t Göran شبانه‌روز باز است (برای ۱۸ سال به بالا). "
                 f"Mind Självmordslinjen با {num('90101')} و چت mind.se شبانه‌روزی جواب می‌دهد و برای راهنمایی درباره‌ی این‌که کجا بروی، {num('1177')} همیشه هست.")
        + f'    {src([(STH_AKUT, "1177، اورژانس روانپزشکی S:t Göran"), (SE_MIND, "Mind")])}\n'
        + reading("برای خواندن", [
            ("/blog/family-counseling-iranians-abroad/", "مشاوره خانواده برای ایرانیان خارج از کشور: وقتی نقش‌ها در خانه جابه‌جا می‌شوند"),
            ("/blog/mental-health-after-immigration/", "سلامت روان بعد از مهاجرت: راهنمای ایرانیان خارج از کشور"),
            ("/blog/dark-winter-sweden/", "زمستان تاریک سوئد و حال روحی: وقتی ساعت سه بعدازظهر شب می‌شود"),
        ])
        + near("stockholm", ["se", "no"], "شهرهای دیگر سوئد و نزدیک‌ها"))
)

PICK = ["meysam-nikdanesh", "mina-ansari", "fatemeh-abazari", "yousef-asmari", "hani-rahimi"]

fa = {
    "path": "cities/stockholm/index.html",
    "description": "روانشناس ایرانی در استکهلم: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع vårdcentral. برای مراقبت از پدر و مادر سالمند، تمدید اجازه‌ی کار و فشار زندگی در حومه. خط 90101 و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از استکهلم",
    "tagline": "بین نگرانی برای پدر و مادر و نگرانی برای اقامت، جایی برای خودت.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند و ارجاع لازم ندارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای خانواده، سوگ و فشار کار",
                   "p": "روانشناس بالینی، مشاور خانواده و روان‌درمانگر. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از استکهلم",
    "faqs": [
        {"q": "از استکهلم چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت استکهلم هماهنگ می‌کنیم."},
        {"q": "مادرم در خانه‌ی سالمندان است و دیگر سوئدی حرف نمی‌زند؛ جلسه برای خود من است یا برای او؟",
         "a": "اغلب برای خودِ تو. حس گناه، خستگیِ رفت‌وآمد و سوگ برای کسی که هنوز هست، موضوع‌های رایج جلسه‌اند. اگر بخواهی، چند جلسه را هم با خواهر و برادرهایت برای تقسیم مسئولیت‌ها می‌گذاریم."},
        {"q": "پرونده‌ی تمدید اجازه‌ی کارم در جریان است و خواب ندارم؛ کمکی از جلسه برمی‌آید؟",
         "a": "درباره‌ی خود پرونده نظر حقوقی نمی‌دهیم. ولی می‌شود روی بی‌خوابی، نگرانی‌ای که مدام در ذهنت تکرار می‌شود و تصمیم‌های کاری‌ای که از ترس گرفته می‌شوند کار کرد."},
        {"q": "همسرم سوئدی است و فارسی نمی‌داند؛ جلسه‌ی مشترک ممکن است؟",
         "a": "بله. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی دارند. موقع رزرو بگو تا هماهنگ شود."},
        {"q": "در صف vårdcentral یا psykiatrin هستم؛ می‌توانم هم‌زمان با شما جلسه داشته باشم؟",
         "a": "بله. وقتی درمان در سوئد شروع شد، بهتر است هر دو درمانگر در جریان باشند. اگر از جلسه ناراضی بودی، درمانگرت بدون هزینه عوض می‌شود و بازپرداخت ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از استکهلم", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در استکهلم چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Stockholm (EN)"
en_sections = (
    section("city", head(
        "Stockholm · Sweden",
        "A Farsi-speaking therapist in Stockholm, for the children of the eighties generation",
        "Wherever you are in greater Stockholm, NikMind offers 45-minute online sessions in Farsi or English with no vårdcentral referral and no queue, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("33,000 people, mostly outside the city", [
                "SCB counted 32,852 people born in Iran in Stockholm County at the end of 2025, almost twice the 17,421 of 2000. Only 12,419 of them live in Stockholm municipality itself; "
                "Solna, Järfälla and Sollentuna each have more than 2,000."],
                n=1, lang="en", sources=[(SCB_2025, "SCB, table TAB6646"), (SCB_2025_SUB, "SCB, suburbs"), (SCB_2000, "SCB, 2000")]),
            card("Parents who are getting old here", [
                "If your parents came in the 1980s, they may now be in their seventies or eighties. A Persian-language care home, Persikan, opened in Tensta in 2010; "
                "a 2023 study in a Swedish care home for Iranians with dementia found that Swedish, learned late in life, often fades as the illness progresses.",
                "Children caught between Swedish ideas of independence and Iranian ideas of duty often carry a quiet guilt about care homes. That guilt is worth talking about before it turns into exhaustion."],
                n=2, lang="en", sources=[(STH_PERSIKAN, "Sveriges Radio, 2011"), (SE_DEMENTIA, "Journal of Cross-Cultural Gerontology, 2023")]),
        ])
        + clock_block("Europe/Stockholm", "Stockholm", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Stockholm",
        "An online option before the queue",
        None)
        + topics([
            topic("i-briefcase", "tone-sand", "Work permit renewals",
                  "Since 2 December 2026, renewals must meet the new salary floor of 90% of Sweden's median wage, the same as new applications since June. When your stay depends on one contract, it's hard to switch off.",
                  f"{E} · work", "Individual Therapy", lang="en"),
            topic("i-users", "tone-mint", "Swedish-Iranian couples",
                  "One of you grew up with lagom, the other with tarof. Sessions in English or Farsi, whichever works for you both.",
                  f"{E} · couples", "Couples Therapy",
                  read=("/en/blog/marriage-counseling-iranians-abroad/", "Read: Online Couples Therapy for Iranians Abroad"), lang="en"),
        ])
        + f'    {src([(SE_WORK_RENEW, "Migrationsverket")])}\n'
        + cards([
            card("Internetpsykiatri", [
                "Region Stockholm runs an internet CBT service anyone in Sweden can apply to, for depression, social anxiety, panic, OCD, insomnia and health anxiety, with online contact with a psychologist. "
                "It costs the same as an ordinary visit, and works best if you're comfortable reading Swedish."],
                icon="i-net", lang="en", sources=[(STH_INTERNETPSYK, "1177"), (STH_KBT, "1177 Stockholm")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and hold licences from Iran's Psychology and Counselling Organization or Medical Council, so the region won't cover the fee. "
                "A session usually still costs less than an uncovered private one in Stockholm, and there's no queue."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. The psychiatric emergency unit at S:t Göran's Hospital is open 24/7 for adults. "
                 f"Mind's suicide line answers on {num('90101')} and by chat at mind.se, day and night, in Swedish or English.")
        + f'    {src([(STH_AKUT, "1177"), (SE_LINES_EN, "UNHCR Sweden")])}\n'
        + reading("More to read", [
            ("/en/blog/family-counseling-iranians-abroad/", "Family Therapy in Farsi: Help for Iranian Families Adjusting to Life Abroad"),
            ("/en/blog/dark-winter-sweden/", "The Dark Winter Sweden Mood Slump: When Night Falls at 3 PM"),
        ], lang="en")
        + near("stockholm", ["se", "no"], "More in Sweden and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/stockholm/index.html",
    "description": "Farsi-speaking therapist in Stockholm: 45-minute online sessions in Farsi or English, no vårdcentral referral. For caring for ageing parents, work permit renewals and Swedish-Iranian couples. Mind 90101 and first conversation free.",
    "h1_sub": "Online sessions in Farsi, from Stockholm",
    "tagline": "Between your parents' needs and your own, room for you.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for family, grief and work pressure",
                   "p": "Clinical psychologists, a family counsellor and psychotherapists. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 3, 4],
    "faq_h2": "Common questions from Stockholm",
    "faqs": [
        {"q": "What times can I book from Stockholm?",
         "a": "Whenever suits you. When you book, we set the session in Stockholm time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "My father has dementia and has stopped speaking Swedish. Is therapy for him or for me?",
         "a": "Usually for you: the guilt, the tiredness and the grief for someone who is still here. If it helps, we can also hold a few sessions with your siblings to share the load."},
        {"q": "I'm already in a Swedish queue. Can I see you in the meantime?",
         "a": "Yes. Once Swedish care starts, it helps if both therapists know about each other."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Tell us and we'll switch you to someone else, free. A refund for a session you weren't happy with goes through within 72 hours."},
    ],
    "cta": {"eb": "From Stockholm", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Stockholm. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
