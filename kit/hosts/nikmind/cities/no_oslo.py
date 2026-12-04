from nord_common import *

S = "صفحه شهر اسلو"
fa_sections = (
    section("city", head(
        "اسلو · نروژ",
        "روانشناس ایرانی در اسلو، برای بچه‌هایی که «باید موفق می‌شدند»",
        "از اسلو، بروم یا آسکر می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع fastlege و بدون صف DPS، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "طبق آمار SSB، آغاز ۲۰۲۶ در اسلو ۵٬۳۰۹ مهاجر ایرانی و ۱٬۶۴۹ نروژی‌زاده با پدر و مادر ایرانی زندگی می‌کردند. "
            "در غرب شهر هم جمع کوچکی هست: ۱٬۱۹۹ مهاجر ایرانی در بروم و ۷۰۱ نفر در آسکر.",
        ])
        + f'    {src([(SSB_IRAN, "SSB، جدول 09817، آغاز ۲۰۲۶"), (SSB_CITIES, "SSB، بروم و آسکر")])}\n'
        + clock_block("Europe/Oslo", "اسلو"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-gen", head(
        "نسل دوم",
        "۶۲٫۷ درصد",
        "این عدد سهم نروژی‌زاده‌های ۲۵ تا ۳۹ ساله با پدر و مادر ایرانی است که تحصیلات دانشگاهی دارند؛ آمار SSB برای سه‌ماهه‌ی آخر ۲۰۲۳. "
        "برای هم‌سن‌هایشان بدون پیشینه‌ی مهاجرت، این عدد ۵۲٫۵ درصد است.")
        + f'    {src([(SSB_EDU, "SSB، جدول ۱، فصل چهارم ۲۰۲۳")])}\n'
        + cards([
            card("موفقیت به‌عنوان بدهی", [
                "پشت این عدد خیلی وقت‌ها جمله‌ای است که کسی بلند نگفته ولی همه شنیده‌اند: «ما همه‌چیز را رها کردیم که تو اینجا کسی بشوی.» "
                "در اتاق درمان، این جمله گاهی شکل پزشکی را می‌گیرد که هیچ‌وقت نمی‌خواست پزشک شود، یا مهندسی که با هر ارتقای شغلی خسته‌تر می‌شود."],
                n=1, tone="tone-coral"),
            card("وقتی راه دیگری می‌خواهی", [
                "تصمیم به تغییر رشته، ترک یک شغل امن یا ازدواج با کسی بیرون از انتظار خانواده، برای فرزند مهاجر فقط یک تصمیم شخصی نیست؛ حس می‌کند دارد قراردادی نانوشته را می‌شکند. "
                "جلسه جایی است که می‌شود این قرارداد را دید، بی‌آن‌که مجبور باشی پدر و مادرت را مقصر کنی."],
                n=2, tone="tone-mint"),
            card("فروتنی نروژی، غرور ایرانی", [
                "در خانه یاد گرفتی موفقیتت را نشان بدهی، و بیرون یاد گرفتی همان را کوچک جلوه بدهی. جابه‌جا شدن مدام بین این دو، آدم را درباره‌ی این‌که واقعاً چقدر ارزش دارد سردرگم می‌کند."],
                n=3, tone="tone-sand"),
        ])
        + inline_cta("اگر این‌ها آشناست", "درمانگری که هر دو فرهنگ را می‌فهمد، کمک می‌کند بفهمی کدام انتظار مال خودت است و کدام را فقط به ارث برده‌ای.",
                     f"{S} · نسل دوم", "سلام، از اسلو پیام می‌دهم و درباره‌ی جلسه سؤال دارم."),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در اسلو",
        "یک در رایگان، بدون ارجاع",
        None)
        + cards([
            card("Rask psykisk helsehjelp", [
                "بسیاری از بخش‌های (bydel) اسلو، از گرورود و استوونر تا اولرن و نوردستراند، برنامه‌ی «کمک سریع روانی» دارند: رایگان، بدون ارجاع پزشک، برای اضطراب، افسردگی خفیف تا متوسط و بی‌خوابی، از ۱۶ سالگی (در بعضی بخش‌ها ۱۸). "
                "خودت در ساعت تلفن تماس می‌گیری. در Gamle Oslo برای زوج‌های بی‌فرزند حتی چند جلسه زوج‌درمانی هم دارند."],
                icon="i-check-circle", sources=[(OSLO_RPH, "شهر اسلو، Gamle Oslo"), (OSLO_HELP, "شهر اسلو، فهرست کمک‌ها")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای نیک‌مایند در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. Helfo هزینه را نمی‌دهد؛ "
                "ولی اگر چیزی که می‌خواهی بگویی به فارسی راحت‌تر گفته می‌شود، یا ماجرا بیشتر از چند جلسه‌ی کوتاه است، این راه کنار بقیه هست."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر جانی {num('113')} را بگیر. legevakt اسلو با {num('116 117')} شبانه‌روزی است و بخش روانپزشکی و «Psykososial akuttjeneste» رایگان و بدون ارجاع دارد. "
                 f"Mental Helse با {num('116 123')} و Kirkens SOS با {num('22 40 00 40')} هم همیشه جواب می‌دهند.")
        + f'    {src([(OSLO_HELP, "شهر اسلو"), (NO_HELP, "helsenorge")])}\n'
        + reading("برای خواندن", [
            ("/blog/family-counseling-iranians-abroad/", "مشاوره خانواده برای ایرانیان خارج از کشور: وقتی نقش‌ها در خانه جابه‌جا می‌شوند"),
            ("/blog/marriage-counseling-iranians-abroad/", "مشاوره ازدواج برای ایرانیان خارج از کشور: زوج‌درمانی آنلاین به فارسی"),
        ])
        + near("oslo", ["no", "se", "dk"], "کشور نروژ و شهرهای نزدیک"))
)

PICK = ["meysam-nikdanesh", "zahra-rezazadeh", "sadaf-mafhoom", "farimah-zare", "saeedeh-izadi"]

fa = {
    "path": "cities/oslo/index.html",
    "description": "روانشناس ایرانی در اسلو: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع fastlege و صف DPS. برای نسل دوم و فشار موفقیت، انتخاب‌های متفاوت از انتظار خانواده و رابطه. legevakt و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از اسلو",
    "tagline": "موفق بودن کافی نیست، اگر خسته‌ای.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند و ارجاع لازم ندارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای فشار، فرسودگی و رابطه با خانواده",
                   "p": "روان‌درمانگر، روانشناس سلامت و روانشناس بالینی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از اسلو",
    "faqs": [
        {"q": "از اسلو چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت اسلو هماهنگ می‌کنیم."},
        {"q": "فارسی‌ام برای حرف زدن از احساسات کافی نیست؛ جلسه به انگلیسی دارید؟",
         "a": "بله. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی دارند. خیلی‌ها هم جلسه را با هر دو زبان پیش می‌برند؛ هر کلمه‌ای که زودتر آمد."},
        {"q": "پدر و مادرم به روان‌درمانی اعتقاد ندارند؛ لازم است بدانند؟",
         "a": "نه. جلسه مال خودت است و محرمانه می‌ماند. اگر روزی خواستی چند جلسه‌ی خانوادگی هم داشته باشید، این امکان هست."},
        {"q": "Rask psykisk helsehjelp را امتحان کرده‌ام؛ فرق شما چیست؟",
         "a": "آن برنامه کوتاه و برای مشکلات خفیف تا متوسط است و جای خودش را دارد. با ما می‌توانی جلسه‌ها را به فارسی و تا هر وقت لازم است ادامه دهی، با درمانگری که پیشینه‌ی خانوادگی‌ات را بی‌توضیح می‌فهمد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از اسلو", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در اسلو چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Oslo (EN)"
en_sections = (
    section("city", head(
        "Oslo · Norway",
        "A therapist in Oslo who gets both your Norwegian and your Iranian side",
        "From Oslo, Bærum or Asker, NikMind offers 45-minute online sessions in English or Farsi with no fastlege referral and no DPS queue, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("62.7% vs 52.5%", [
                "Statistics Norway found that 62.7% of Norwegian-born 25–39-year-olds with Iranian parents had a university or college degree in late 2023, against 52.5% of people their age without an immigrant background.",
                "Behind that number there is often a sentence nobody says out loud but everyone heard growing up: we gave up everything so you could become someone here. "
                "It can push you far. It can also leave you exhausted at 32, unsure which ambitions are yours."],
                n=1, lang="en", sources=[(SSB_EDU, "SSB, Q4 2023")]),
            card("Janteloven at work, pride at home", [
                "Outside, you learned to play your achievements down. At home, you learned to show them. Switching between the two all day can blur how you actually see yourself."],
                n=2, lang="en"),
        ])
        + clock_block("Europe/Oslo", "Oslo", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Oslo",
        "Free, no referral, and us",
        None)
        + cards([
            card("Rask psykisk helsehjelp", [
                "Many Oslo districts, from Grorud and Stovner to Ullern, offer free, short-term help for mild to moderate anxiety, depression and sleep problems, with no GP referral; you call them yourself. Gamle Oslo even offers a few couples sessions for couples without children."],
                icon="i-check-circle", lang="en", sources=[(OSLO_RPH, "Oslo kommune"), (OSLO_HELP, "Oslo kommune")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Helfo won't pay. "
                "What you get is someone who understands the family story without footnotes, for as long as you need."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. If it's life or death, call {num('113')}. Oslo's legevakt ({num('116 117')}) is open 24/7, including psychiatric help and a free crisis service with no referral. "
                 f"Mental Helse ({num('116 123')}) and Kirkens SOS ({num('22 40 00 40')}) answer around the clock.")
        + f'    {src([(OSLO_HELP, "Oslo kommune"), (NO_HELP, "helsenorge")])}\n'
        + reading("More to read", [
            ("/en/blog/family-counseling-iranians-abroad/", "Family Therapy in Farsi: Help for Iranian Families Adjusting to Life Abroad"),
            ("/en/blog/marriage-counseling-iranians-abroad/", "Farsi Speaking Marriage Counselor: Online Couples Therapy for Iranians Abroad"),
        ], lang="en")
        + near("oslo", ["no", "se", "dk"], "Norway and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/oslo/index.html",
    "description": "Therapist for Iranian-Norwegians in Oslo: 45-minute online sessions in English or Farsi, no fastlege referral or DPS queue. For second-generation pressure, burnout and family expectations. legevakt 116 117 and first conversation free.",
    "h1_sub": "Online sessions in Farsi or English, from Oslo",
    "tagline": "Doing well isn't the same as feeling well.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for pressure, burnout and family",
                   "p": "Psychotherapists, a health psychologist and a clinical psychologist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 3, 4],
    "faq_h2": "Common questions from Oslo",
    "faqs": [
        {"q": "What times can I book from Oslo?",
         "a": "Whenever suits you. When you book, we set the session in Oslo time."},
        {"q": "My Farsi isn't good enough to talk about feelings. Can we use English?",
         "a": "Yes. " + EN_THERAPISTS + " Many people mix both languages, whichever word comes first."},
        {"q": "Do my parents need to know?",
         "a": "No. Sessions are yours and confidential. If you ever want a few family sessions too, that's possible."},
        {"q": "I've tried Rask psykisk helsehjelp. How is this different?",
         "a": "That programme is short and aimed at mild to moderate problems, and it's worth using. With us you can keep going as long as you need, with someone who knows the cultural background without you having to explain it."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Tell us and we'll switch you to someone else, free. A refund for a session you weren't happy with goes through within 72 hours."},
    ],
    "cta": {"eb": "From Oslo", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
