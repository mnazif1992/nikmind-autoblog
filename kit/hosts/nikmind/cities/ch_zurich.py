from de_common import *

S = "صفحه شهر زوریخ"
fa_sections = (
    section("city", head(
        "زوریخ · سوئیس",
        "روانشناس ایرانی در زوریخ: وقتی پاسپورتت زودتر از خودت قضاوت می‌شود",
        "از زوریخ می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون دستور پزشک و در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("بررسی امنیتی در ETH", [
                "از پاییز ۱۴۰۳، ETH زوریخ درخواست‌های ارشد و دکترای متقاضیان کشورهای تحت تحریم، از جمله ایران، را از نظر امنیتی جداگانه بررسی می‌کند، به‌خصوص در رشته‌هایی مثل هوش مصنوعی، نانو و ارتباطات. "
                "طبق گزارش swissinfo در دی ۱۴۰۴، در این روند حدود ۱٬۲۵۰ درخواست بررسی و بیش از ۸۰ مورد رد شده و دانشگاه‌های سوئیس می‌خواهند معیارهایشان را یکی کنند.",
                "برای دانشجو یا پژوهشگر ایرانی، این یعنی حس اینکه قبل از هر کاری، پاسپورتت قضاوت می‌شود. بعضی‌ها بیشتر کار می‌کنند تا «ثابت کنند»؛ "
                "بعضی‌ها کم‌کم کنار می‌کشند. هیچ‌کدام برای درازمدت سالم نیست."],
                n=1, sources=[(ZH_ETH, "swissinfo، دی ۱۴۰۴")]),
            card("گران‌ترین شهر دنیا، کنار سنگاپور", [
                "در گزارش هزینه‌ی زندگی EIU در ۲۰۲۳، زوریخ همراه سنگاپور گران‌ترین شهر دنیا بود. حقوق‌ها هم بالاست، "
                "ولی برای دانشجوی دکترا یا همسری که هنوز کار پیدا نکرده، این شهر می‌تواند هر روز یادآوری کند که «هنوز کافی نیستی»."],
                n=2, sources=[(ZH_COST, "Statista، بر پایه‌ی EIU ۲۰۲۳")]),
        ])
        + clock_block("Europe/Zurich", "زوریخ"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "کمک در زوریخ",
        "روان‌درمانی با بیمه، ولی با دستور پزشک",
        None)
        + cards([
            card("بیمه‌ی پایه و Anordnungsmodell", [
                "از ۱۰ تیر ۱۴۰۱ (اول ژوئیه‌ی ۲۰۲۲) بیمه‌ی پایه‌ی سوئیس هزینه‌ی روان‌درمانی روانشناس‌ها را می‌پردازد، به شرط دستور پزشک. "
                "هر دستور برای حداکثر ۱۵ جلسه است و بعد از آن، با هماهنگی پزشک، تا ۱۵ جلسه‌ی دیگر. فرانشیز و سهم خودت هم حساب می‌شود."],
                icon="i-stethoscope", sources=[(CH_KVG, "BAG، اداره‌ی فدرال سلامت"), (CH_KVG15, "comparis")]),
            card("کمک فوری در زوریخ", [
                f"Die Dargebotene Hand با {num('143')} شبانه‌روز جواب می‌دهد. روانپزشک کشیک از طریق Aerztefon: {num('0800 33 66 55')}، شبانه‌روزی. "
                "مرکز مداخله در بحران بیمارستان روان‌پزشکی دانشگاه زوریخ (KIZ) هم شبانه‌روز برای مشاوره‌ی کوتاه و پذیرش در دسترس است."],
                icon="i-phone", sources=[(ZH_HELP, "دانشگاه زوریخ، نشانی‌های اضطراری")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند، برای همین بیمه‌ی سوئیس هزینه را نمی‌دهد. "
                "ولی دستور پزشک لازم نیست و جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در سوئیس کم‌هزینه‌تر است."],
                f"{S} · راه‌ها"),
        ])
        + topics([
            topic("i-graduation", "tone-powder", "دکترا و پست‌داک",
                  "قرارداد دوساله، استادی که تمدیدش دست اوست، و خانواده‌ای که سال‌هاست ندیده‌ای. فشاری که از بیرون فقط «سرش شلوغ است» دیده می‌شود.",
                  f"{S} · دکترا", "درمان فردی"),
            topic("i-heart-handshake", "tone-coral", "همسری که در زوریخ دنبال جای خودش است",
                  "یکی در دانشگاه یا شرکت جایش را پیدا کرده، دیگری با زبان، مدرک و شهری گران دست‌وپنجه نرم می‌کند.",
                  f"{S} · زوج", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-iranians-abroad/", "بخوان: مشاوره ازدواج برای ایرانیان خارج از کشور")),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر جانی با {num('144')} تماس بگیر. Die Dargebotene Hand ({num('143')}) و Aerztefon ({num('0800 33 66 55')}) شبانه‌روز جواب می‌دهند.")
        + f'    {src([(ZH_144, "Kanton Zürich، اورژانس"), (ZH_143, "Kanton Zürich، شماره‌های ضروری")])}\n'
        + reading("برای خواندن", [
            ("/blog/marriage-counseling-iranians-abroad/", "مشاوره ازدواج برای ایرانیان خارج از کشور: زوج‌درمانی آنلاین به فارسی"),
            ("/blog/stress-learning-german/", "فشار یادگیری زبان آلمانی: وقتی در زبان تازه حس می‌کنی دوباره بچه شده‌ای"),
            ("/blog/online-therapy-session-how-it-works/", "مشاوره آنلاین برای ایرانیان خارج از کشور: جلسه دقیقاً چطور برگزار می‌شود؟"),
        ])
        + others("شهرها و کشورهای نزدیک", [("/countries/switzerland/", "روانشناس ایرانی در سوئیس"), ("/cities/munich/", "مونیخ"), ("/cities/stuttgart/", "اشتوتگارت"),
                                          ("/cities/vienna/", "وین"), ("/countries/germany/", "آلمان"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "mohammad-ghazanfari", "farimah-zare", "hadis-negahdari", "ali-nazemzadeh"]

fa = {
    "path": "cities/zurich/index.html",
    "description": "روانشناس ایرانی در زوریخ: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون دستور پزشک. برای دانشجو و پژوهشگر زیر فشار ETH و تحریم، هزینه‌ی زندگی و رابطه. خط ۱۴۳ و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از زوریخ",
    "tagline": "اینجا کسی پاسپورتت را بررسی نمی‌کند.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و دستور پزشک نمی‌خواهد. دانشجوها تخفیف دارند و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای فشار درس و کار",
                   "p": "روانشناس‌های بالینی، روانشناس سلامت و درمانگر فردی. دکتر غضنفری جلسه‌ی انگلیسی هم دارد.",
                   "pick": PICK},
    "reviews": [0, 2, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از زوریخ",
    "faqs": [
        {"q": "از زوریخ چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد، حتی بعد از آزمایشگاه. موقع رزرو، وقت جلسه را با ساعت زوریخ هماهنگ می‌کنیم."},
        {"q": "برای جلسه با شما دستور پزشک لازم است؟",
         "a": "نه. دستور پزشک فقط برای این است که بیمه‌ی پایه‌ی سوئیس هزینه‌ی روانشناس محلی را بدهد. برای جلسه با ما لازم نیست."},
        {"q": "بیمه‌ی سوئیس هزینه را برمی‌گرداند؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه یا دانشگاه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "جلسه محرمانه است؟ دانشگاه یا کارفرما خبردار می‌شود؟",
         "a": "نه. جلسه‌ها ضبط نمی‌شوند و پرونده فقط در اختیار درمانگر است. با هیچ دانشگاه یا اداره‌ای تماس نمی‌گیریم، مگر اینکه خودت گواهی بخواهی."},
        {"q": "تخفیف دانشجویی دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
    ],
    "cta": {"eb": "از زوریخ", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو درس است، کار است یا رابطه؛ درمانگری پیشنهاد می‌شود که با همین فشار آشناست."},
}

# ---------------------------------------------------------------- English
E = "City page Zurich (EN)"
en_sections = (
    section("city", head(
        "Zurich · Switzerland",
        "A Farsi-speaking therapist in Zurich, no doctor's order needed",
        "Online sessions of 45 minutes in Farsi or English, at a time that suits you. Students get a discount and the first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("Screened by passport", [
                "Since autumn 2024, ETH Zurich has run extra security checks on master's and PhD applicants from sanctioned countries, Iran included, especially in fields like AI, nanotechnology and communications. "
                "By January 2026 it had reviewed about 1,250 applications and rejected more than 80, and Swiss universities were working on shared criteria.",
                "If you're an Iranian or Iranian-heritage researcher, that background suspicion can wear on you long after you're admitted."],
                n=1, lang="en", sources=[(ZH_ETH, "swissinfo, Jan 2026")]),
            card("Therapy on insurance needs a doctor's order", [
                "Since July 2022, Swiss basic insurance pays for psychological psychotherapy when a doctor orders it: up to 15 sessions per order, then up to 15 more after the doctor and therapist confer. "
                "Your deductible and co-pay still apply."],
                n=2, lang="en", sources=[(CH_KVG, "Federal Office of Public Health"), (CH_KVG15, "comparis")]),
        ])
        + clock_block("Europe/Zurich", "Zurich", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Zurich",
        "Lines that answer 24/7",
        None)
        + cards([
            card("Die Dargebotene Hand and Aerztefon", [
                f"{num('143')} answers around the clock. The on-call psychiatrist is reached through Aerztefon on {num('0800 33 66 55')}, 24/7, and the crisis unit of Zurich's university psychiatric hospital (KIZ) is open day and night."],
                icon="i-phone", lang="en", sources=[(ZH_HELP, "University of Zurich: emergency contacts")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Swiss insurance won't pay. "
                "But you don't need a doctor's order, and a session usually costs less than an uncovered private session in Switzerland."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-graduation", "tone-powder", "PhD and postdoc on short contracts",
                  "A two-year contract, a professor who decides on the extension, and family you haven't seen in years. From outside it just looks like being busy.",
                  f"{E} · PhD", "Individual Therapy", lang="en"),
            topic("i-heart-handshake", "tone-coral", "The trailing partner in the world's priciest city",
                  "One of you has a lab or an office; the other is juggling German, recognition of a degree and Zurich prices.",
                  f"{E} · couples", "Couples Therapy", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In a medical emergency, call {num('144')}. Die Dargebotene Hand ({num('143')}) and Aerztefon ({num('0800 33 66 55')}) answer 24/7.")
        + f'    {src([(ZH_144, "Canton of Zurich: emergencies")])}\n'
        + reading("More to read", [
            ("/en/blog/online-therapy-session-how-it-works/", "Therapy in Farsi Online: How a Session Actually Works"),
            ("/en/blog/marriage-counseling-iranians-abroad/", "Farsi Speaking Marriage Counselor: Online Couples Therapy for Iranians Abroad"),
        ], lang="en")
        + others("Nearby", [("/en/countries/switzerland/", "Farsi-speaking therapists in Switzerland"), ("/en/cities/munich/", "Munich"), ("/en/cities/stuttgart/", "Stuttgart"),
                            ("/en/cities/vienna/", "Vienna"), ("/en/countries/germany/", "Germany"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/zurich/index.html",
    "description": "Farsi-speaking therapist for Iranians in Zurich: 45-minute online sessions in Farsi or English, no doctor's order needed. For students and researchers under scrutiny, the cost of living and relationships. Line 143 and a free first conversation.",
    "h1_sub": "Online sessions in Farsi, from Zurich",
    "tagline": "Nobody here checks your passport.",
    "subtitle": "Video sessions of 45 minutes, no doctor's order needed. Students get a discount and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for study and work pressure",
                   "p": "Clinical psychologists, a health psychologist and an individual therapist. Dr. Ghazanfari also holds sessions in English.",
                   "pick": PICK},
    "reviews": [0, 2, 3],
    "faq_h2": "Common questions from Zurich",
    "faqs": [
        {"q": "What times can I book from Zurich?",
         "a": "Whenever suits you, including after the lab. When you book, we set the session in Zurich time."},
        {"q": "Do I need a doctor's order to see you?",
         "a": "No. A doctor's order is only needed for Swiss basic insurance to pay a local therapist."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Is it confidential? Will my university or employer know?",
         "a": "No. Sessions are never recorded and your file stays with your therapist. We don't contact universities or employers unless you ask for a certificate."},
    ],
    "cta": {"eb": "From Zurich", "h2": "A free 20-minute conversation",
            "p": "Tell us whether it's study, work or a relationship. We'll suggest a therapist who knows that pressure."},
}

PAGES = [fa, en]
