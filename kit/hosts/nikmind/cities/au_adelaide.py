from lib import *

ABS = "https://www.abs.gov.au/census/find-census-data/quickstats/2021/4203_4GADE"
REGIONAL = "https://immi.homeaffairs.gov.au/what-we-do/regional-migration"
FLINDERS = "https://news.flinders.edu.au/blog/2022/07/06/unrecognised-qualifications-thwart-australias-skilled-migrants/"
SAHIST = "https://sahistoryhub.history.sa.gov.au/subject/iranians-in-south-australia/"
SAH = "https://www.sahealth.sa.gov.au/wps/wcm/connect/public+content/sa+health+internet/services/mental+health+and+drug+and+alcohol+services/mental+health+services/find+mental+health+help+now"

S = "صفحه شهر آدلاید"
P = lambda t: f'    <p class="reveal" style="margin-top:1.1rem;font-size:.97rem;line-height:2.05;color:var(--muted-foreground)">{t}</p>\n'

fa_sections = (
    section("city", head(
        "آدلاید · استرالیای جنوبی",
        "روانشناس ایرانی در آدلاید",
        "اگر جلسه را به فارسی می‌خواهی، نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای دارد که بسته به فصل از ساعت ۳:۳۰ یا ۴:۳۰ عصرِ آدلاید شروع می‌شود و ارجاع یا مدیکر نمی‌خواهد. "
        "برای کمک فوری و حضوری، آدلاید مرکزی دارد که شبانه‌روز باز است؛ پایین‌تر آمده.",
        eyebrow_icon="i-map-pin")
        + P("در سرشماری ۲۰۲۱، <b>۵٬۱۴۴ نفر</b> در آدلاید بزرگ متولد ایران بوده‌اند. جامعه‌ی کوچکی است ولی تازه نیست: انجمن ایرانیان استرالیای جنوبی از ۱۹۸۷ کار می‌کند "
            "و همان سال کلاس زبان فارسی برای بچه‌ها را راه انداخت. با این حال برای خیلی از تازه‌واردها، آدلاید اول به‌خاطر ویزا انتخاب شده، نه به‌خاطر خودِ شهر.")
        + f'    {src([(ABS, "ABS، سرشماری ۲۰۲۱"), (SAHIST, "SA History Hub: ایرانیان استرالیای جنوبی")])}\n'
        + cards([
            card("سه سال ماندن، چون ویزا می‌گوید", [
                "آدلاید برای مهاجرت «منطقه‌ای» حساب می‌شود. کسی که با ویزای ۴۹۱ یا ۴۹۴ آمده، باید دست‌کم سه سال در منطقه‌ی تعیین‌شده زندگی و کار کند تا بتواند اقامت دائم بگیرد. "
                "پیشنهاد کار بهتری در سیدنی یا ملبورن هم این قاعده را عوض نمی‌کند.",
                "از نگاه درمانگر، ماندنِ اجباری حال دیگری دارد با ماندنِ انتخابی. بعضی‌ها شهر را دوست دارند ولی از اینکه «نمی‌توانند بروند» خسته‌اند؛ این دوگانگی اگر حرفش زده نشود، به دلخوری از خود شهر می‌رسد."],
                n=1, sources=[(REGIONAL, "وزارت امور داخله‌ی استرالیا، مهاجرت منطقه‌ای")]),
            card("کاری پایین‌تر از تخصص", [
                "پژوهش دانشگاه فلیندرز بر پایه‌ی داده‌های دولت نشان داد <b>۳۲٪</b> مهاجرانی که با حمایت ایالت استرالیای جنوبی آمده بودند، کاری پایین‌تر از سطح مهارتشان داشتند؛ "
                "این رقم برای کسانی که کارفرما حمایتشان کرده بود ۱۳٪ بود.",
                "مهندسی که انبار می‌چیند یا پزشکی که هنوز امتحان می‌دهد، فقط درآمد از دست نداده؛ تصویرش از خودش هم ترک خورده. این ترک را می‌شود ترمیم کرد، ولی معمولاً تنهایی نه."],
                n=2, sources=[(FLINDERS, "دانشگاه فلیندرز، ۲۰۲۲")]),
            card("ساعت آدلاید و تهران", [
                "آدلاید از آوریل تا اکتبر <b>۶ ساعت</b> و بقیه‌ی سال <b>۷ ساعت</b> از تهران جلوتر است. یعنی ساعت کاری ما به وقت آدلاید از ۳:۳۰ یا ۴:۳۰ عصر شروع می‌شود."],
                n=3, extra=clock("Australia/Adelaide", "الان در آدلاید", "الان در تهران")),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-options", head("در آدلاید", "کمک فوری، کمک محلی، کمک به فارسی", None)
        + cards([
            card("مرکز فوری سلامت روان، شبانه‌روزی", [
                "Urgent Mental Health Care Centre در <b>۲۱۵ خیابان گرنفل</b>، مرکز شهر آدلاید، شبانه‌روز باز است و برای ۱۶ سال به بالا رایگان است. "
                f"خط تریاژ سلامت روان استرالیای جنوبی هم {num('13 14 65')} است و همیشه جواب می‌دهد."],
                icon="i-alert", sources=[(SAH, "SA Health")]),
            card("بی‌نوبت و بی‌ارجاع", [
                "مرکز Medicare Mental Health شمال آدلاید در الیزابت بدون نوبت، ارجاع یا کارت مدیکر پذیرش می‌کند. اگر مدیکر داری، پزشک عمومی هم می‌تواند برایت برنامه‌ی درمان سلامت روان بنویسد."],
                icon="i-map-pin", sources=[(SAH, "SA Health")]),
            card("جلسه‌ی فارسی با نیک‌مایند", [
                "آنلاین، با درمانگرانی که پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. ویزا و مدیکر شرط نیست و هزینه معمولاً از جلسه‌ی خصوصی در استرالیا کمتر است. "
                "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                icon="i-video", ours=True,
                extra='<div style="margin-top:.9rem">' + booking("رزرو گفت‌وگوی رایگان", f"{S} · گزینه‌ها", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ])
        + crisis("اگر در خطر فوری هستی",
                 f"با {num('000')} تماس بگیر یا به مرکز ۲۱۵ گرنفل برو. لایف‌لاین هم شبانه‌روز با {num('13 11 14')} جواب می‌دهد. جلسه‌ی آنلاین برای وضعیت اضطراری نیست.")
        + reading("از همین شهر", [("/blog/homesick-in-adelaide/", "دلتنگی ایران در آدلاید: وقتی آرامش شهر هم خوب است، هم سنگین"),
                                  ("/blog/parents-visiting-from-iran-australia/", "آمدن پدر و مادر از ایران به استرالیا")])
        + others("شهرهای دیگر استرالیا", [
            ("/cities/sydney/", "سیدنی"), ("/cities/melbourne/", "ملبورن"), ("/cities/brisbane/", "بریزبن"),
            ("/cities/perth/", "پرت استرالیا"), ("/countries/australia/", "روانشناس ایرانی در استرالیا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

fa = {
    "path": "cities/adelaide/index.html",
    "description": "روانشناس ایرانی برای ساکنان آدلاید: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بسته به فصل از ۳:۳۰ یا ۴:۳۰ عصر آدلاید، بدون ارجاع و مدیکر. گفت‌وگوی اول رایگان است.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از عصرِ آدلاید",
    "tagline": "شهر آرام است؛ ذهن همیشه نه.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ویزا، مدیکر یا ارجاع نمی‌خواهد. اگر نمی‌دانی از کدام درمانگر شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای شروع",
                   "p": "برای افت انگیزه، فشار کار، دلتنگی و بچه‌هایی که بین دو زبان بزرگ می‌شوند.",
                   "pick": ["meysam-nikdanesh", "arman-khazaei", "zahra-asl-soleimani", "ali-nazemzadeh", "fariba-kamali"]},
    "reviews": [0, 2, 4],
    "faq_h2": "پرسش‌هایی درباره‌ی جلسه از آدلاید",
    "faqs": [
        {"q": "از آدلاید چه ساعتی می‌شود جلسه گرفت؟",
         "a": "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران است؛ از آوریل تا اکتبر می‌شود ۳:۳۰ عصر تا ۴:۳۰ صبح آدلاید و در ماه‌های ساعت تابستانی ۴:۳۰ عصر تا ۵:۳۰ صبح."},
        {"q": "با ویزای ۴۹۱ می‌توانم جلسه‌ی آنلاین بگیرم؟",
         "a": "بله. جلسه‌ی آنلاین به نوع ویزا یا مدیکر بستگی ندارد."},
        {"q": "مدیکر یا بیمه هزینه را می‌دهد؟",
         "a": "مدیکر نه، چون درمانگرهای ما پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. اگر بیمه‌ی خصوصی‌ات نامه یا گواهی جلسه بخواهد، برایت می‌نویسیم؛ تصمیمش با بیمه است."},
        {"q": "اگر درمانگرم مناسبم نبود؟",
         "a": "بدون هزینه عوضش می‌کنیم. بازپرداخت هم، اگر بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از آدلاید", "h2": "بیست دقیقه برای اینکه بدانی از کجا شروع کنی",
            "p": "گفت‌وگوی اول رایگان است. می‌گویی چه چیزی سنگین است و درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که با عصرهای آدلاید جور است."},
}

E = "City page Adelaide (EN)"
PE = lambda t: f'    <p class="reveal" style="margin-top:1.1rem;font-size:.97rem;line-height:1.85;color:var(--muted-foreground)">{t}</p>\n'
en_sections = (
    section("city", head(
        "Adelaide · South Australia",
        "Iranian therapist in Adelaide",
        "If you want therapy in Farsi, NikMind runs 45-minute online sessions starting at 3:30 or 4:30 pm Adelaide time depending on the season, with no referral or Medicare needed. "
        "For urgent, in-person help, Adelaide has a centre that is open around the clock; it's listed below.",
        eyebrow_icon="i-map-pin")
        + PE("The 2021 Census counted <b>5,144 people</b> in Greater Adelaide born in Iran. It's a small community but not a new one: the Iranian Association of South Australia has been running since 1987 "
             "and started Persian classes for children that same year. Even so, many newer arrivals chose Adelaide for the visa rather than the city itself.")
        + f'    {src([(ABS, "ABS 2021 Census"), (SAHIST, "SA History Hub: Iranians in South Australia")])}\n'
        + cards([
            card("Three years of staying because the visa says so", [
                "Adelaide counts as 'regional' for migration. If you came on a 491 or 494 visa, you have to live and work in a designated regional area for at least three years before you can apply for permanent residency, "
                "even if a better job comes up in Sydney or Melbourne.",
                "From a therapist's point of view, staying because you have to feels different from staying because you chose to. Some people like the city but are tired of not being able to leave, "
                "and if that tension isn't talked about, it turns into resentment of the place itself."],
                n=1, lang="en", sources=[(REGIONAL, "Department of Home Affairs: regional migration")]),
            card("Working below your skills", [
                "A Flinders University study of government data found that <b>32%</b> of migrants sponsored by South Australia were working in jobs below their skill level, compared with 13% of employer-sponsored migrants.",
                "An engineer stacking shelves or a doctor still sitting exams hasn't only lost income; their picture of themselves has cracked too. That can be repaired, but rarely alone."],
                n=2, lang="en", sources=[(FLINDERS, "Flinders University, 2022")]),
            card("Adelaide and Tehran time", [
                "Adelaide is <b>6 hours ahead</b> of Tehran from April to October and <b>7 hours</b> for the rest of the year, so our hours start at 3:30 or 4:30 pm Adelaide time."],
                n=3, lang="en", extra=clock("Australia/Adelaide", "Now in Adelaide", "Now in Tehran", "en")),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-options", head("In Adelaide", "Urgent help, local help, help in Farsi", None)
        + cards([
            card("Urgent Mental Health Care Centre, 24/7", [
                "The centre at <b>215 Grenfell Street</b> in the city is open around the clock and free for anyone 16 and over. "
                f"South Australia's Mental Health Triage line, {num('13 14 65')}, also answers at any hour."],
                icon="i-alert", lang="en", sources=[(SAH, "SA Health")]),
            card("No appointment, no referral", [
                "The Northern Adelaide Medicare Mental Health Centre in Elizabeth sees people without an appointment, referral or Medicare card. With Medicare, your GP can also write a Mental Health Treatment Plan."],
                icon="i-map-pin", lang="en", sources=[(SAH, "SA Health")]),
            card("Therapy in Farsi with NikMind", [
                "Online, with therapists licensed by Iran's Psychology and Counselling Organization or Medical Council. Your visa and Medicare don't matter, and a session usually costs less than a private one in Australia. "
                "The first 20-minute conversation is free."],
                icon="i-video", ours=True, lang="en",
                extra='<div style="margin-top:.9rem">' + booking("Book the free conversation", f"{E} · options", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ])
        + crisis("If you're in immediate danger",
                 f"Call {num('000')} or go to the centre at 215 Grenfell Street. Lifeline answers 24/7 on {num('13 11 14')}. Online therapy is not for emergencies.")
        + reading("From Adelaide", [("/en/blog/homesick-in-adelaide/", "Homesick in Adelaide: When a Quiet City Makes You Miss Home More"),
                                    ("/en/blog/parents-visiting-from-iran-australia/", "Parents Visiting From Iran: Joy, Friction and the Empty House After")], lang="en")
        + others("More in Australia", [
            ("/en/cities/sydney/", "Sydney"), ("/en/cities/melbourne/", "Melbourne"), ("/en/cities/brisbane/", "Brisbane"),
            ("/en/cities/perth/", "Perth"), ("/en/countries/australia/", "Farsi-speaking therapists in Australia"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/adelaide/index.html",
    "description": "Farsi-speaking therapist for Iranians in Adelaide: 45-minute online sessions from 3:30 or 4:30 pm Adelaide time, no referral or Medicare needed. The first conversation is free.",
    "h1_sub": "Online sessions in Farsi, from late afternoon Adelaide time",
    "tagline": "A quiet city doesn't always mean a quiet mind.",
    "subtitle": "Sessions are by video, last 45 minutes and need no visa check, Medicare or referral. If you're not sure where to start, the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists to start with",
                   "p": "For low motivation, work pressure, homesickness and children growing up between two languages.",
                   "pick": ["meysam-nikdanesh", "arman-khazaei", "zahra-asl-soleimani", "ali-nazemzadeh", "fariba-kamali"]},
    "reviews": [0, 2, 4],
    "faq_h2": "Questions about therapy from Adelaide",
    "faqs": [
        {"q": "What times can I book from Adelaide?",
         "a": "We work 9:30 am to 10:30 pm Tehran time: 3:30 pm to 4:30 am in Adelaide from April to October, and 4:30 pm to 5:30 am during daylight saving."},
        {"q": "Can I book online sessions on a 491 visa?",
         "a": "Yes. Online sessions don't depend on your visa or Medicare."},
        {"q": "Will Medicare or my insurer pay?",
         "a": "Not Medicare, because our therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council. If your private insurer wants a letter or session certificates, we'll write them; the decision is theirs."},
        {"q": "What if my therapist isn't right for me?",
         "a": "We'll change them at no cost. A refund, if you ask for one, is processed within 72 hours."},
    ],
    "cta": {"eb": "From Adelaide", "h2": "Twenty minutes to work out where to start",
            "p": "The first conversation is free. Tell us what's been heavy and we'll suggest a therapist who works with that, at a time that suits an Adelaide evening."},
}

PAGES = [fa, en]
