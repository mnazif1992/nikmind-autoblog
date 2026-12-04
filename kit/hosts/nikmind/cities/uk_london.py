from eu_common import *

S = "صفحه شهر لندن"
fa_sections = (
    section("city", head(
        "لندن · بریتانیا",
        "روانشناس ایرانی در لندن، از فینچلی تا ویمبلدون",
        "از هر محله‌ی لندن می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بی‌نیاز از ارجاع GP و بدون صف NHS، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "طبق داده‌های سرشماری که شورای بارنت اعلام کرده، حدود <b>۱۲ هزار</b> نفر متولد ایران در این بخش شمال لندن زندگی می‌کنند؛ بزرگ‌ترین جمعیت ایرانی در کل بریتانیا. "
            "در گزارش سرشماری ۲۰۲۱ همین شورا، تعداد ساکنان متولد ایران در بارنت نسبت به ۲۰۱۱ حدود ۵۵ درصد بیشتر شده است.",
            "جامعه‌ای به این تراکم هم پشتوانه است و هم گاهی تنگ. فینچلی جایی است که می‌شود نان سنگک خرید و فارسی شنید، و همان‌جا ممکن است هر خبری زود دهان‌به‌دهان بچرخد. "
            "از نگاه یک درمانگر، خیلی از ایرانی‌های لندن دنبال کسی می‌گردند که بیرون از این حلقه باشد: کسی که فارسی بفهمد ولی خاله‌ی دوست مادرت نباشد.",
        ])
        + f'    {src([(BARNET_IRAN, "شورای بارنت"), (BARNET_CENSUS, "بارنت، گزارش مهاجرت سرشماری ۲۰۲۱")])}\n'
        + cards([
            card("وقتی ترس سیاسی وارد زندگی روزمره می‌شود", [
                "رئیس MI5 در مهر ۱۴۰۴ گفت فقط در یک سال، بیش از ۲۰ توطئه‌ی بالقوه مرگبار با پشتیبانی ایران را در بریتانیا رصد کرده‌اند. "
                "فروردین ۱۴۰۳ هم پوریا زراعتی، مجری ایران‌اینترنشنال، جلوی خانه‌اش در ویمبلدون چاقو خورد.",
                "لازم نیست روزنامه‌نگار یا فعال باشی تا این خبرها رویت اثر بگذارد. در جلسه‌ها زیاد می‌شنویم که کسی پیش از هر پست، دو بار فکر می‌کند؛ "
                "یا در جمع ایرانی‌ها حرفش را نصفه می‌زند، یا شب‌ها با کوچک‌ترین صدایی از خواب می‌پرد. این گوش‌به‌زنگ بودن دائمی خسته‌کننده است و می‌شود رویش کار کرد."],
                icon="i-shield-check", sources=[(MI5_2025, "The National، به نقل از رئیس MI5"), (ZERAATI, "CPJ، فروردین ۱۴۰۳")]),
        ])
        + clock_block("Europe/London", "لندن"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-life", head(
        "زندگی در لندن",
        "سه چیزی که بیشتر از همه از لندن به جلسه می‌آید",
        None)
        + topics([
            topic("i-briefcase", "tone-sand", "حقوقی که به آخر ماه نمی‌رسد",
                  "اجاره، رفت‌وآمد و قبض‌ها؛ و این حس که با دو درآمد هم فقط داری عقب نمی‌افتی. فشار پول کم‌کم به خواب و رابطه هم می‌رسد.",
                  f"{S} · هزینه", "درمان فردی",
                  read=("/blog/cost-of-living-stress-london/", "بخوان: استرس هزینه زندگی در لندن")),
            topic("i-users", "tone-mint", "زوج‌ها و خانواده‌ها",
                  "یکی می‌خواهد بماند، یکی خسته است؛ یا پدر و مادری که برای دیدن نوه آمده‌اند و حالا چند ماه در یک آپارتمان دوخوابه‌اید. زوج‌درمانی به فارسی، با درمانگری که این بافت را می‌شناسد.",
                  f"{S} · زوج", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-iranians-abroad/", "بخوان: مشاوره ازدواج برای ایرانیان خارج")),
            topic("i-heart", "tone-powder", "ویزایی که به یک کارفرما بسته است",
                  "تا وقتی کارت را داری، اقامتت هم هست. همین باعث می‌شود حرف نزنی، ساعت اضافه بمانی و از عوض کردن کار بترسی.",
                  f"{S} · ویزا", "درمان فردی",
                  read=("/blog/skilled-worker-visa-stress-uk/", "بخوان: استرس ویزای کاری بریتانیا")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در لندن",
        "NHS درِ اول را باز می‌کند؛ گاهی درِ دوم دیر",
        None)
        + cards([
            card("NHS Talking Therapies", [
                "در انگلستان می‌توانی بدون GP خودت را برای Talking Therapies معرفی کنی. هدف رسمی این است که ۷۵ درصد مراجعان ظرف شش هفته اولین جلسه را داشته باشند. "
                "ولی طبق داده‌هایی که PoliticsHome بررسی کرده، فاصله‌ی جلسه‌ی اول تا دوم به‌طور متوسط ۵۰ روز بوده است.",
                '<a href="/blog/nhs-therapy-waiting-list/">بخوان: صف انتظار NHS برای روان‌درمانی</a>'],
                icon="i-clock", sources=[(NHS_TT_STD, "NHS England"), (NHS_TT_GAP, "PoliticsHome")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای نیک‌مایند در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. "
                "NHS هزینه‌ی جلسه را نمی‌دهد، ولی یک جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در لندن ارزان‌تر است. خیلی‌ها هم ماه‌های صف NHS را با جلسه‌ی فارسی می‌گذرانند."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('999')} تماس بگیر. در انگلستان {num('111')} را بگیر و گزینه‌ی سلامت روان را انتخاب کن؛ شبانه‌روزی است. "
                 f"Samaritans با {num('116 123')} همیشه جواب می‌دهد و اگر نوشتن راحت‌تر است، کلمه‌ی SHOUT را به {num('85258')} بفرست.")
        + f'    {src([(NHS111, "NHS England، ۱۱۱"), (NHS_LINES, "NHS، خطوط کمک")])}\n'
        + reading("برای خواندن", [
            ("/blog/farsi-therapist-london/", "روانشناس ایرانی در لندن: NHS، بخش خصوصی یا جلسه‌ی آنلاین فارسی؟"),
            ("/blog/news-anxiety-iran-abroad/", "اضطراب اخبار ایران از دور: باخبر بمان، غرق نشو"),
            ("/blog/cost-of-living-stress-london/", "استرس هزینه زندگی در لندن: وقتی حساب‌وکتاب آخر ماه ولت نمی‌کند"),
        ])
        + near("london", ["uk", "nl", "fr"], "شهرهای دیگر بریتانیا و نزدیک‌ها"))
)

PICK = ["meysam-nikdanesh", "sareh-askari", "mohammadreza-mohseni", "negin-milani", "zahra-rezazadeh"]

fa = {
    "path": "cities/london/index.html",
    "description": "روانشناس ایرانی در لندن: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع GP و صف NHS. برای فشار هزینه‌ها، ویزای کاری، رابطه و گوش‌به‌زنگی همیشگی. ۱۱۱ گزینه‌ی سلامت روان و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از لندن",
    "tagline": "کسی که فارسی می‌فهمد، بیرون از حلقه‌ی آشناها.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند. ارجاع لازم نیست، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای اضطراب، رابطه و فشار کار",
                   "p": "از روانپزشک و روانکاو تا زوج‌درمانگر. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 2, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از لندن",
    "faqs": [
        {"q": "از لندن چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت لندن هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "اگر در صف NHS Talking Therapies هستم، می‌توانم هم‌زمان با شما جلسه داشته باشم؟",
         "a": "بله. وقتی نوبت NHS رسید، بهتر است هر دو درمانگر در جریان باشند تا کارها موازی و هم‌جهت پیش برود."},
        {"q": "حرف‌هایم جایی ثبت یا پخش می‌شود؟",
         "a": "نه. جلسه‌ها ضبط نمی‌شوند، روی Google Meet برگزار می‌شوند و یادداشت‌ها فقط در اختیار درمانگر است. اگر بخواهی، پرونده‌ات زودتر از موعد پاک می‌شود."},
        {"q": "درمانگرها پروانه‌ی بریتانیا دارند؟",
         "a": "نه؛ پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. اگر بیمه یا کارفرما مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از لندن", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در لندن چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page London (EN)"
en_sections = (
    section("city", head(
        "London · United Kingdom",
        "A Farsi-speaking therapist in London, for British-Iranians and the people they love",
        "NikMind offers 45-minute online sessions in Farsi or English anywhere in London, with no GP referral and no NHS waiting list, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("Barnet: the UK's largest Iranian community", [
                "Barnet Council says around 12,000 people born in Iran live in the borough, more than anywhere else in the UK, and its Census 2021 briefing shows that number up about 55% since 2011.",
                "If you grew up in that world and now live in Hackney or Croydon, or you married into it, you may know the pull both ways: the warmth, and the feeling that everyone will hear about everything."],
                n=1, lang="en", sources=[(BARNET_IRAN, "Barnet Council"), (BARNET_CENSUS, "Barnet Census 2021 migration briefing")]),
            card("Living with a low hum of threat", [
                "In October 2025 the head of MI5 said the service had tracked more than 20 potentially lethal Iran-backed plots in a single year. In March 2024 the Iran International presenter Pouria Zeraati was stabbed outside his home in Wimbledon.",
                "You don't have to be a journalist to feel it. Some people stop posting, or talk less freely around other Iranians. Therapy is a place where that constant alertness can be named and eased."],
                n=2, lang="en", sources=[(MI5_2025, "The National, citing MI5"), (ZERAATI, "CPJ, April 2024")]),
        ])
        + clock_block("Europe/London", "London", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in London",
        "Self-referral to the NHS, and something for the gap",
        None)
        + topics([
            topic("i-users", "tone-mint", "Mixed couples and second generation",
                  "One of you grew up in Ealing, the other in Shiraz, and \"family visit\" means something different to each of you. Sessions in English or Farsi, whichever works for you both.",
                  f"{E} · couples", "Couples Therapy",
                  read=("/en/blog/marriage-counseling-iranians-abroad/", "Read: Online Couples Therapy for Iranians Abroad"), lang="en"),
            topic("i-briefcase", "tone-sand", "Money and work",
                  "Rent, travel and bills that eat two salaries, or a Skilled Worker visa that makes leaving a bad job feel impossible.",
                  f"{E} · work", "Individual Therapy",
                  read=("/en/blog/cost-of-living-stress-london/", "Read: Cost of Living Stress London"), lang="en"),
        ])
        + cards([
            card("NHS Talking Therapies", [
                "You can refer yourself without seeing a GP. The national standard is for 75% of people to start within six weeks, but PoliticsHome found an average of 50 days between the first and second treatment appointment."],
                icon="i-clock", lang="en", sources=[(NHS_TT_STD, "NHS England"), (NHS_TT_GAP, "PoliticsHome")]),
            ours_card("Sessions with NikMind", [
                "Our therapists are based in Tehran, licensed by Iran's Psychology and Counselling Organization or Medical Council. The NHS won't cover them, "
                "but a session generally costs less than an uninsured private session in London."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('999')}. In England, call {num('111')} and choose the mental health option, 24/7. "
                 f"Samaritans answer on {num('116 123')}, and you can text SHOUT to {num('85258')}.")
        + f'    {src([(NHS111, "NHS England: 111"), (NHS_LINES, "NHS: helplines")])}\n'
        + reading("More to read", [
            ("/en/blog/farsi-therapist-london/", "Farsi Speaking Therapist London: NHS, Private Care or Online?"),
            ("/en/blog/nhs-therapy-waiting-list/", "NHS Therapy Waiting List: What to Do While You Wait for Your Turn"),
        ], lang="en")
        + near("london", ["uk", "nl", "fr"], "More in the UK and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/london/index.html",
    "description": "Farsi-speaking therapist in London: 45-minute online sessions in Farsi or English, no GP referral or NHS wait. For money and work pressure, couples and second generation, and living on alert. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from London",
    "tagline": "Someone who gets the Farsi, outside your circle.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for anxiety, relationships and work",
                   "p": "From a psychiatrist and psychoanalyst to a couples therapist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 2, 4],
    "faq_h2": "Common questions from London",
    "faqs": [
        {"q": "What times can I book from London?",
         "a": "Whenever suits you. When you book, we set the session in London time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can I see you while I'm on an NHS waiting list?",
         "a": "Yes. Once NHS treatment starts, it helps if both therapists know about each other."},
        {"q": "Is anything recorded?",
         "a": "No. Sessions run on Google Meet and aren't recorded, and notes stay with your therapist. You can ask for your file to be deleted early."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it's processed within 72 hours."},
    ],
    "cta": {"eb": "From London", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in London. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
