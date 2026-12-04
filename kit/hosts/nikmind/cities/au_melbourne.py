from lib import *

ABS = "https://www.abs.gov.au/census/find-census-data/quickstats/2021/4203_2GMEL"
VIC = "https://www.multicultural.vic.gov.au/iranian-community-profile"
LOCALS = "https://www.betterhealth.vic.gov.au/mhwlocal"
LOCALS_FS = "https://betterhealth.vic.gov.au/sites/default/files/2024-07/mental-health-and-wellbeing-local-fact-sheet-english-july-2024.pdf"
BETTER = "https://www.health.gov.au/sites/default/files/2025-10/better-access-fact-sheet-patients_0.pdf"

S = "صفحه شهر ملبورن"
fa_sections = (
    section("city", head(
        "ملبورن · ویکتوریا",
        "روانشناس ایرانی در ملبورن: رایگان، محلی، یا آنلاین به فارسی",
        "ویکتوریا چند خدمت رایگان و بی‌ارجاع دارد که بعضی‌شان حتی کارت مدیکر نمی‌خواهند. اگر جلسه را به فارسی می‌خواهی، "
        "نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای دارد که از عصر به وقت ملبورن شروع می‌شود. پایین‌تر هر دو راه را کنار هم گذاشته‌ایم.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("بیشترِ ایرانی‌های ملبورن هنوز در راه‌اند", [
                "در سرشماری ۲۰۲۱، <b>۲۰٬۹۳۰ نفر</b> در ملبورن بزرگ متولد ایران بوده‌اند و فقط <b>۵۳٫۱٪</b>شان شهروند استرالیا؛ کمتر از سیدنی، بریزبن، پرت استرالیا و آدلاید. "
                "در ویکتوریا <b>۴۲٪</b> متولدان ایران بین ۲۰۱۱ و ۲۰۱۵ آمده‌اند و خیلی‌ها اول برای درس یا کار آمده بودند و بعد ماندند.",
                "از نگاه درمانگر، این یعنی زندگی‌هایی که سال‌ها «موقت» مانده‌اند: ویزای موقت، کاری که به ویزا بسته است، تصمیم‌هایی مثل بچه‌دار شدن یا خرید خانه که عقب افتاده. "
                "اضطرابِ انتظار معمولاً بلند نیست؛ آرام و طولانی است و برای همین دیر جدی گرفته می‌شود."],
                n=1, sources=[(ABS, "ABS، سرشماری ۲۰۲۱"), (VIC, "پروفایل جامعه‌ی ایرانی ویکتوریا")]),
            card("بیشترشان در شمال‌شرق شهر", [
                "طبق پروفایل دولت ویکتوریا، بیشترِ جامعه‌ی ایرانی در حومه‌های شمال‌شرقی ملبورن زندگی می‌کنند؛ مانینگهام و ویتلسی بیشترین جمعیت با تبار ایرانی را دارند. "
                "اگر آنجا زندگی می‌کنی، احتمال اینکه درمانگر فارسی‌زبانِ محلی‌ات را در مهمانی ببینی کم نیست.",
                "ملبورن از آوریل تا اکتبر <b>۶ ساعت و ۳۰ دقیقه</b> و بقیه‌ی سال <b>۷ ساعت و ۳۰ دقیقه</b> از تهران جلوتر است؛ ساعت کاری ما به وقت ملبورن از ۴ یا ۵ عصر شروع می‌شود."],
                n=2, sources=[(VIC, "پروفایل جامعه‌ی ایرانی ویکتوریا")], extra=clock("Australia/Melbourne", "الان در ملبورن", "الان در تهران")),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-free", head(
        "کمک رایگان در ویکتوریا",
        "راه‌هایی که در ملبورن داری",
        "دو مورد اول برنامه‌ی دولت ویکتوریاست، رایگان است و ارجاع نمی‌خواهد. جلسه‌ها معمولاً انگلیسی است.")
        + cards([
            card("Mental Health and Wellbeing Locals", [
                "مرکزهای محلیِ رایگان برای بزرگسالان <b>۲۶ سال به بالا</b>. ارجاع پزشک، کارت مدیکر و برنامه‌ی درمان لازم نیست. خدمات اورژانسی نیستند."],
                icon="i-map-pin", sources=[(LOCALS, "Better Health Channel"), (LOCALS_FS, "برگه‌ی معرفی، دولت ویکتوریا")]),
            card("Partners in Wellbeing", [
                "پشتیبانی تلفنی و آنلاینِ رایگان برای ساکنان ویکتوریا از <b>۱۶ سال</b> به بالا، از جمله کسانی که مدیکر یا اقامت دائم ندارند. "
                "برای دانشجوها و کسانی که ویزای موقت دارند، معمولاً اولین در است."],
                icon="i-phone", sources=[(LOCALS, "Better Health Channel")]),
            card("روانشناس با برنامه‌ی درمان GP", [
                "اگر مدیکر داری، پزشک عمومی‌ات با نوشتن Mental Health Treatment Plan کمک می‌کند برای حداکثر ۱۰ جلسه‌ی فردی در سال بخشی از هزینه برگردد."],
                icon="i-stethoscope", sources=[(BETTER, "Better Access")]),
            card("و اگر جلسه را به فارسی می‌خواهی", [
                "نیک‌مایند بیش از ۴۰ درمانگر دارد که پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران دارند. جلسه آنلاین است و ویزا، مدیکر یا ارجاع نمی‌خواهد. "
                "دانشجوها تخفیف دارند و گفت‌وگوی ۲۰ دقیقه‌ای اول برای همه رایگان است."],
                icon="i-video", ours=True,
                extra='<div style="margin-top:.9rem">' + booking("رزرو گفت‌وگوی رایگان", f"{S} · گزینه‌ها", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ]))
    + section("city-topics", head(
        "زندگی در ملبورن", "آنچه ملبورن برای ایرانی‌ها سخت‌تر می‌کند", None, eyebrow_icon="i-sun")
        + topics([
            topic("i-graduation", "tone-mint", "دانشجویی که هم درس می‌خواند هم کار می‌کند",
                  "درس به زبان دوم، شهریه‌ای که خانواده از ایران با سختی می‌فرستد، شیفت شب و خوابِ کم. عذاب وجدانِ پولی که خرج شده، گاهی از خودِ درس سنگین‌تر است.",
                  f"{S} · دانشجو", "درمان فردی", read=("/blog/international-student-stress-melbourne/", "بخوان: استرس دانشجویان ایرانی در ملبورن")),
            topic("i-moon", "tone-powder", "زمستانِ خاکستری",
                  "در زمستانِ ملبورن، یعنی ژوئن تا اوت، روزها کوتاه است و آسمان اغلب ابری. برای کسی که از آفتاب تهران یا شیراز آمده، این ماه‌ها می‌تواند خلق را پایین بیاورد. "
                  "اگر هر سال در همین فصل بی‌حوصله‌تری، ارزش حرف‌زدن دارد.",
                  f"{S} · زمستان", "درمان فردی", read=("/blog/winter-blues-melbourne/", "بخوان: دلگرفتگی زمستان در ملبورن")),
            topic("i-users", "tone-sand", "دورکاری و شهری که نمی‌شناسی",
                  "اگر از روز اول از خانه کار کرده‌ای، ممکن است بعد از یک سال هنوز همکاری را از نزدیک ندیده باشی. تنهایی دورکاری بی‌صداست و عادت می‌شود.",
                  f"{S} · دورکاری", "روان‌شناسی مهاجرت", read=("/blog/remote-work-isolation-melbourne/", "بخوان: تنهایی دورکاری در ملبورن")),
        ])
        + crisis("اگر حالت همین حالا خوب نیست",
                 f"نیک‌مایند و مرکزهای Wellbeing Local خدمات اورژانسی نیستند. در خطر فوری با {num('000')} تماس بگیر یا به اورژانس بیمارستان برو. لایف‌لاین شبانه‌روز با {num('13 11 14')} جواب می‌دهد.")
        + others("شهرهای دیگر استرالیا", [
            ("/cities/sydney/", "سیدنی"), ("/cities/brisbane/", "بریزبن"), ("/cities/perth/", "پرت استرالیا"),
            ("/cities/adelaide/", "آدلاید"), ("/countries/australia/", "روانشناس ایرانی در استرالیا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

fa = {
    "path": "cities/melbourne/index.html",
    "description": "در ملبورن خدمات رایگان بی‌ارجاع هست و نیک‌مایند هم جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد، بدون نیاز به مدیکر یا ویزای خاص. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "h1_sub": "جلسه‌ی آنلاین فارسی، حتی بی‌مدیکر و با ویزای موقت",
    "tagline": "وقتی زندگی هنوز «موقت» است، حالت لازم نیست منتظر بماند.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است، ارجاع و کارت مدیکر نمی‌خواهد و دانشجوها تخفیف دارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "برای انتظار، اضطراب و خستگی",
                   "p": "از روانشناس بالینی تا روانپزشک، برای وقتی که اضطراب یا افت خلق به خواب و کار رسیده است.",
                   "pick": ["meysam-nikdanesh", "saeedeh-izadi", "mohammad-ghazanfari", "hadis-negahdari", "nima-khazri", "farnaz-sharifi"]},
    "reviews": [0, 1, 2],
    "faq_h2": "پرسش‌هایی که از ملبورن می‌رسد",
    "faqs": [
        {"q": "مدیکر ندارم و ویزایم موقت است؛ می‌توانم جلسه بگیرم؟",
         "a": "بله. جلسه‌ی آنلاین نیک‌مایند به مدیکر، ارجاع یا نوع ویزا بستگی ندارد. در ویکتوریا Partners in Wellbeing هم برای کسانی که مدیکر یا اقامت دائم ندارند رایگان است."},
        {"q": "از ملبورن چه ساعتی می‌شود جلسه داشت؟",
         "a": "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران است؛ یعنی از آوریل تا اکتبر ۴ عصر تا ۵ صبح ملبورن، و در ماه‌های ساعت تابستانی ۵ عصر تا ۶ صبح."},
        {"q": "برای دانشجوها تخفیف دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "مرکزهای Wellbeing Local فارسی حرف می‌زنند؟",
         "a": "معمولاً جلسه‌ها انگلیسی است. اگر می‌خواهی کامل به فارسی حرف بزنی، جلسه‌ی آنلاین با درمانگر ایرانی راه ساده‌تری است."},
        {"q": "اگر درمانگرم مناسب نبود؟",
         "a": "بدون هزینه عوضش می‌کنیم. اگر بازپرداخت بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از ملبورن", "h2": "قبل از انتخاب، بیست دقیقه حرف بزنیم",
            "p": "گفت‌وگوی اول رایگان است. می‌گویی چه چیزی این روزها سخت است و درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که با عصرهای ملبورن جور باشد."},
}

E = "City page Melbourne (EN)"
en_sections = (
    section("city", head(
        "Melbourne · Victoria",
        "Iranian therapist in Melbourne: free and local, or online in Farsi",
        "Victoria has several free, no-referral services, and some don't even need a Medicare card. If you'd rather have therapy in Farsi, "
        "NikMind runs 45-minute online sessions starting in the late afternoon Melbourne time. Both routes are set out below.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("Many Iranians in Melbourne are still in transition", [
                "The 2021 Census counted <b>20,930 people</b> in Greater Melbourne born in Iran, and only <b>53.1%</b> of them are Australian citizens, lower than in Sydney, Brisbane, Perth or Adelaide. "
                "In Victoria, <b>42%</b> of Iran-born residents arrived between 2011 and 2015, many of them for study or work, and then stayed.",
                "From a therapist's chair, that means lives kept 'temporary' for years: a temporary visa, a job tied to it, decisions like children or a home on hold. "
                "Waiting anxiety is rarely loud. It is quiet and long, which is why it gets taken seriously late."],
                n=1, lang="en", sources=[(ABS, "ABS 2021 Census"), (VIC, "Victorian Government: Iranian community profile")]),
            card("Mostly in the north-east", [
                "According to the Victorian Government profile, most of the Iranian community lives in Melbourne's north-eastern suburbs, with Manningham and Whittlesea having the largest numbers of people of Iranian ancestry. "
                "If that's your area, there's a fair chance you'd run into a local Farsi-speaking therapist socially.",
                "Melbourne is <b>6.5 hours ahead</b> of Tehran from April to October and <b>7.5 hours</b> for the rest of the year, so our hours start at 4 or 5 pm Melbourne time."],
                n=2, lang="en", sources=[(VIC, "Victorian Government: Iranian community profile")], extra=clock("Australia/Melbourne", "Now in Melbourne", "Now in Tehran", "en")),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-free", head(
        "Free help in Victoria", "The routes open to you in Melbourne",
        "The first two are Victorian Government programs: free, with no referral needed. Sessions are usually in English.")
        + cards([
            card("Mental Health and Wellbeing Locals", [
                "Free local centres for adults aged <b>26 and over</b>. No GP referral, Medicare card or treatment plan needed. They are not crisis services."],
                icon="i-map-pin", lang="en", sources=[(LOCALS, "Better Health Channel"), (LOCALS_FS, "Victorian Government fact sheet")]),
            card("Partners in Wellbeing", [
                "Free phone and online support for Victorians aged <b>16 and over</b>, including people without Medicare or permanent residency. "
                "For students and temporary visa holders it is often the first door to knock on."],
                icon="i-phone", lang="en", sources=[(LOCALS, "Better Health Channel")]),
            card("A psychologist through your GP", [
                "If you have Medicare, your GP can write a Mental Health Treatment Plan that gets part of the cost back for up to 10 individual sessions a year."],
                icon="i-stethoscope", lang="en", sources=[(BETTER, "Better Access")]),
            card("And if you want therapy in Farsi", [
                "NikMind has 40+ therapists licensed by Iran's Psychology and Counselling Organization or Medical Council. Sessions are online and don't depend on your visa, Medicare or a referral. "
                "Students get a discount, and the first 20-minute conversation is free for everyone."],
                icon="i-video", ours=True, lang="en",
                extra='<div style="margin-top:.9rem">' + booking("Book the free conversation", f"{E} · options", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ]))
    + section("city-topics", head("Life in Melbourne", "What makes Melbourne harder for Iranians", None, eyebrow_icon="i-sun")
        + topics([
            topic("i-graduation", "tone-mint", "Studying and working at the same time",
                  "Classes in a second language, fees your family sends from Iran with difficulty, night shifts and too little sleep. The guilt about the money can weigh more than the study itself.",
                  f"{E} · students", "Individual Therapy", read=("/en/blog/international-student-stress-melbourne/", "Read: International student stress in Melbourne"), lang="en"),
            topic("i-moon", "tone-powder", "The grey winter",
                  "From June to August the days are short and the sky is often overcast. For someone used to Tehran or Shiraz sunshine, these months can pull your mood down. "
                  "If you notice the same slump every year, it's worth talking about.",
                  f"{E} · winter", "Individual Therapy", read=("/en/blog/winter-blues-melbourne/", "Read: Winter blues in Melbourne"), lang="en"),
            topic("i-users", "tone-sand", "Remote work in a city you don't know",
                  "If you've worked from home since day one, you may not have met a colleague in person a year later. Remote-work loneliness is quiet, and it becomes normal.",
                  f"{E} · remote work", "Migration Psychology", read=("/en/blog/remote-work-isolation-melbourne/", "Read: Remote work isolation in Melbourne"), lang="en"),
        ])
        + crisis("If you're not okay right now",
                 f"NikMind and the Wellbeing Locals are not emergency services. If you're in immediate danger, call {num('000')} or go to a hospital emergency department. Lifeline answers 24/7 on {num('13 11 14')}.")
        + others("More in Australia", [
            ("/en/cities/sydney/", "Sydney"), ("/en/cities/brisbane/", "Brisbane"), ("/en/cities/perth/", "Perth"),
            ("/en/cities/adelaide/", "Adelaide"), ("/en/countries/australia/", "Farsi-speaking therapists in Australia"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/melbourne/index.html",
    "description": "Melbourne has free no-referral services, and NikMind offers 45-minute online therapy in Farsi with no Medicare or particular visa needed. The first 20-minute conversation is free.",
    "h1_sub": "Online sessions in Farsi, even without Medicare or on a temporary visa",
    "tagline": "Life may still feel temporary. Your wellbeing doesn't have to wait.",
    "subtitle": "Sessions are by video and last 45 minutes, with no referral or Medicare card needed and a student discount. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "For waiting, anxiety and exhaustion",
                   "p": "From clinical psychologists to a psychiatrist, for when anxiety or low mood has reached your sleep and work.",
                   "pick": ["meysam-nikdanesh", "saeedeh-izadi", "mohammad-ghazanfari", "hadis-negahdari", "nima-khazri", "farnaz-sharifi"]},
    "reviews": [0, 1, 2],
    "faq_h2": "Questions we get from Melbourne",
    "faqs": [
        {"q": "I don't have Medicare and I'm on a temporary visa. Can I book?",
         "a": "Yes. NikMind's online sessions don't depend on Medicare, a referral or your visa. In Victoria, Partners in Wellbeing is also free for people without Medicare or permanent residency."},
        {"q": "What times work from Melbourne?",
         "a": "Our hours are 9:30 am to 10:30 pm Tehran time: 4 pm to 5 am in Melbourne from April to October, and 5 pm to 6 am during daylight saving."},
        {"q": "Do you have a student discount?",
         "a": "Yes. Ask our reception team on WhatsApp for the details."},
        {"q": "Do Wellbeing Locals offer sessions in Farsi?",
         "a": "Sessions there are usually in English. If you want to talk entirely in Farsi, online sessions with an Iranian therapist are the simpler route."},
        {"q": "What if my therapist isn't right for me?",
         "a": "We'll change them at no cost. If you ask for a refund, it is processed within 72 hours."},
    ],
    "cta": {"eb": "From Melbourne", "h2": "Before you choose, let's talk for twenty minutes",
            "p": "The first conversation is free. Tell us what's been hard and we'll suggest a therapist who knows that issue, at a time that suits a Melbourne evening."},
}

PAGES = [fa, en]
