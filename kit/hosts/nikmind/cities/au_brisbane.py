from lib import *

ABS = "https://www.abs.gov.au/census/find-census-data/quickstats/2021/4203_3GBRI"
MHCALL = "https://www.qld.gov.au/health/contacts/advice/1300-mh-call-mental-health-access-line"
MMHC_N = "https://www.health.gov.au/ministers/the-hon-emma-mcbride-mp/media/three-medicare-mental-health-centres-now-open-on-brisbanes-northside"
MMHC_Q = "https://www.health.gov.au/ministers/the-hon-emma-mcbride-mp/media/australian-government-delivers-more-than-130000-free-mental-health-appointments-to-queenslanders"
REDLANDS = "https://bsphn.org.au/news/new-redlands-medicare-mental-health-centre-is-now-open"
LOGAN = "https://bsphn.org.au/news/new-medicare-mental-health-centre-opens-in-logan"
CENTRES = "https://www.medicarementalhealth.gov.au/centres"

S = "صفحه شهر بریزبن"
fa_sections = (
    section("city", head(
        "بریزبن · کوئینزلند",
        "روانشناس ایرانی در بریزبن",
        "دو راه داری: مرکزهای رایگان Medicare Mental Health و خط ۱۳۰۰ MH CALL برای شروع محلی و انگلیسی، یا جلسه‌ی آنلاین فارسی با نیک‌مایند که مدیکر و ارجاع نمی‌خواهد. "
        "کوئینزلند ساعت تابستانی ندارد، پس ساعت جلسه‌ات تمام سال ثابت می‌ماند: از ۴ عصر به وقت بریزبن.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("جامعه‌ای تازه‌تر و پرمدرک", [
                "در سرشماری ۲۰۲۱، <b>۶٬۲۸۰ نفر</b> در بریزبن بزرگ متولد ایران بوده‌اند. <b>۵۶٫۵٪</b>شان لیسانس یا بالاتر دارند و فقط حدود <b>۶۰٪</b> شهروند شده‌اند؛ "
                "یعنی حدود ۴۰٪ هنوز با ویزای موقت یا اقامت دائم زندگی می‌کنند.",
                "مدرک بالا کنار وضعیتی که هنوز قطعی نشده، سال‌های اول را اغلب به یک سؤال گره می‌زند: «اگر نشد چه؟» "
                "این سؤال وقتی بی‌جواب بماند، کم‌کم خودش را در بی‌خوابی، زودرنجی و دعوای خانگی نشان می‌دهد."],
                n=1, sources=[(ABS, "ABS، سرشماری ۲۰۲۱: متولدان ایران در بریزبن بزرگ")]),
            card("ساعتی که هیچ‌وقت جابه‌جا نمی‌شود", [
                "بریزبن تمام سال <b>۶ ساعت و ۳۰ دقیقه</b> از تهران جلوتر است. ساعت کاری ما، ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران، می‌شود ۴ عصر تا ۵ صبح بریزبن. "
                "جلسه‌ی ۶ یا ۷ عصر برای بیشتر آدم‌ها بعد از کار جا می‌شود."],
                n=2, extra=clock("Australia/Brisbane", "الان در بریزبن", "الان در تهران")),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-options", head(
        "در بریزبن", "اول از کجا شروع کنی؟",
        "اگر نمی‌دانی کدام راه مناسب توست، از بالای این فهرست شروع کن.")
        + cards([
            card("۱۳۰۰ MH CALL", [
                f"خط {num('1300 642 255')} اولین درِ خدمات دولتی سلامت روان کوئینزلند است و شبانه‌روز جواب می‌دهد. "
                "ارزیابی کوتاه، راهنمایی و ارجاع می‌دهد و در وضعیت بحرانی هم راهنمایی‌ات می‌کند."],
                icon="i-phone", sources=[(MHCALL, "دولت کوئینزلند")]),
            card("مرکزهای رایگان، بی‌نوبت", [
                "مرکز Inner North در لوتویچ از اوت ۲۰۲۵ باز شده و تا حالا بیش از ۱۰ هزار نوبت رایگان داده است. مرکزهای دیگر در استراتپاین، ردکلیف، لوگان و کلیولند (ردلندز) هست. "
                "بدون ارجاع و بدون کارت مدیکر می‌شود رفت و اگر انگلیسی برایت سخت است، مرکز می‌تواند مترجم تلفنی بگیرد."],
                icon="i-map-pin", sources=[(MMHC_Q, "وزارت بهداشت استرالیا"), (MMHC_N, "مرکزهای شمال بریزبن"), (LOGAN, "لوگان"), (REDLANDS, "ردلندز"), (CENTRES, "Medicare Mental Health")]),
            card("دانشگاه و پزشک عمومی", [
                "دانشجوها اول سراغ خدمات مشاوره‌ی دانشگاهشان بروند که معمولاً رایگان است. اگر مدیکر داری، پزشک عمومی‌ات با برنامه‌ی درمان سلامت روان کمک می‌کند بخشی از هزینه‌ی روانشناس برگردد."],
                icon="i-graduation"),
            card("نیک‌مایند، به فارسی و آنلاین", [
                "درمانگرهای ما پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. جلسه به ویزا و مدیکر بستگی ندارد و هزینه‌اش معمولاً از جلسه‌ی خصوصی در استرالیا کمتر است. "
                "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند."],
                icon="i-video", ours=True,
                extra='<div style="margin-top:.9rem">' + booking("رزرو گفت‌وگوی رایگان", f"{S} · گزینه‌ها", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ]))
    + section("city-wait", head(
        "سال‌های اول", "وقتی همه‌چیز منتظرِ یک جواب است", None, eyebrow_icon="i-clock")
        + topics([
            topic("i-heart-handshake", "tone-coral", "انتظار ویزای همسر",
                  "یکی اینجاست و یکی آنجا، یا هر دو اینجا با ویزایی که هنوز قطعی نیست. ماه‌ها بی‌خبری رابطه را فرسوده می‌کند، حتی وقتی هر دو همدیگر را می‌خواهید.",
                  f"{S} · ویزای همسر", "زوج‌درمانی", read=("/blog/partner-visa-waiting-australia/", "بخوان: انتظار ویزای همسر استرالیا")),
            topic("i-calendar-check", "tone-powder", "زندگی روی ویزای بریجینگ",
                  "نمی‌دانی کی جواب می‌آید، پس خرید خانه و بچه و تغییر شغل را عقب می‌اندازی. انتظار طولانی شبیه افسردگی خفیف می‌شود و آدم فکر می‌کند «طبیعی است».",
                  f"{S} · انتظار اقامت", "درمان فردی", read=("/blog/waiting-for-pr-australia-anxiety/", "بخوان: استرس انتظار اقامت دائم")),
            topic("i-sun", "tone-sand", "سال اول در شهری گرم و پهن",
                  "بریزبن شهر گسترده‌ای است و بی‌ماشین، دوستی‌ها دیر شکل می‌گیرد. سال اول معمولاً تنهاتر از چیزی است که فکر می‌کردی و این ربطی به ضعف تو ندارد.",
                  f"{S} · سال اول", "روان‌شناسی مهاجرت", read=("/blog/adjusting-to-life-in-brisbane/", "بخوان: سازگاری با زندگی در بریزبن")),
        ])
        + crisis("در وضعیت اضطراری",
                 f"نیک‌مایند خدمات اورژانسی نمی‌دهد. در خطر فوری {num('000')}. خط {num('1300 642 255')} کوئینزلند و لایف‌لاین {num('13 11 14')} شبانه‌روز جواب می‌دهند.")
        + others("شهرهای دیگر استرالیا", [
            ("/cities/sydney/", "سیدنی"), ("/cities/melbourne/", "ملبورن"), ("/cities/perth/", "پرت استرالیا"),
            ("/cities/adelaide/", "آدلاید"), ("/countries/australia/", "روانشناس ایرانی در استرالیا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

fa = {
    "path": "cities/brisbane/index.html",
    "description": "روانشناس ایرانی برای ساکنان بریزبن: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، از ۴ عصر به وقت بریزبن و تمام سال ثابت. بدون ارجاع و مدیکر؛ گفت‌وگوی اول رایگان است.",
    "h1_sub": "جلسه‌ی آنلاین فارسی، از ۴ عصر به وقت بریزبن",
    "tagline": "ویزا منتظرت گذاشته؛ حالت را منتظر نگذار.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و به ویزا، مدیکر یا ارجاع بستگی ندارد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای رابطه، انتظار و تنهایی",
                   "p": "از زوج‌درمانی تا درمانگر کودک، برای خانواده‌هایی که تازه جا افتاده‌اند.",
                   "pick": ["meysam-nikdanesh", "mina-ansari", "mohammadhossein-farvardin", "yousef-asmari", "azin-fathi"]},
    "reviews": [2, 3, 4],
    "faq_h2": "پرسش‌های ایرانی‌های بریزبن",
    "faqs": [
        {"q": "از بریزبن چه ساعتی جلسه بگیرم؟",
         "a": "کوئینزلند ساعت تابستانی ندارد، پس ساعت کاری ما تمام سال به وقت بریزبن ۴ عصر تا ۵ صبح است. ساعت جلسه را موقع رزرو با تو هماهنگ می‌کنیم."},
        {"q": "ویزای بریجینگ دارم و مدیکر ندارم؛ مشکلی هست؟",
         "a": "نه. جلسه‌ی آنلاین نیک‌مایند به ویزا یا مدیکر ربطی ندارد. مرکزهای Medicare Mental Health هم کارت مدیکر نمی‌خواهند."},
        {"q": "همسرم هنوز در ایران است؛ می‌توانیم با هم جلسه داشته باشیم؟",
         "a": "بله. هر کدام از جای خودش به جلسه‌ی آنلاین وصل می‌شود. شکل جلسه‌ی اول را درمانگر با شما تعیین می‌کند."},
        {"q": "مدیکر هزینه‌ی جلسه را برمی‌گرداند؟",
         "a": "نه. درمانگرهای ما پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. اگر بیمه‌ات نامه یا گواهی جلسه بخواهد، برایت می‌نویسیم."},
        {"q": "اگر راضی نبودم؟",
         "a": "درمانگر را بدون هزینه عوض می‌کنیم و بازپرداخت، اگر بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از بریزبن", "h2": "اولین گفت‌وگو رایگان است",
            "p": "بیست دقیقه وقت بگذار و بگو چه چیزی منتظرت گذاشته. درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده، در ساعتی که با بریزبن جور است."},
}

E = "City page Brisbane (EN)"
en_sections = (
    section("city", head(
        "Brisbane · Queensland",
        "Iranian therapist in Brisbane",
        "You have two routes: free Medicare Mental Health Centres and 1300 MH CALL to start locally in English, or online sessions in Farsi with NikMind, which need no Medicare or referral. "
        "Queensland has no daylight saving, so your session time stays the same all year: from 4 pm Brisbane time.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("A newer, highly educated community", [
                "The 2021 Census counted <b>6,280 people</b> in Greater Brisbane born in Iran. <b>56.5%</b> hold a bachelor's degree or higher, and only about <b>60%</b> are citizens, "
                "so around 40% are still on a temporary visa or permanent residency.",
                "That mix, high qualifications and an unfinished status, often means the first years run on one question: what if it doesn't work out? "
                "Left unanswered, it tends to show up as poor sleep, irritability and arguments at home."],
                n=1, lang="en", sources=[(ABS, "ABS 2021 Census: people in Greater Brisbane born in Iran")]),
            card("A time difference that never moves", [
                "Brisbane is <b>6.5 hours ahead</b> of Tehran all year. Our hours, 9:30 am to 10:30 pm Tehran, become 4 pm to 5 am in Brisbane, "
                "so a 6 or 7 pm session fits after work for most people."],
                n=2, lang="en", extra=clock("Australia/Brisbane", "Now in Brisbane", "Now in Tehran", "en")),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-options", head("In Brisbane", "Where to start", "If you're not sure which route suits you, start at the top of this list.")
        + cards([
            card("1300 MH CALL", [
                f"{num('1300 642 255')} is the front door to Queensland's public mental health services and answers 24/7. "
                "It offers a short assessment, advice and referral, and guidance in a crisis."],
                icon="i-phone", lang="en", sources=[(MHCALL, "Queensland Government")]),
            card("Free walk-in centres", [
                "The Inner North centre in Lutwyche opened in August 2025 and has already provided more than 10,000 free appointments. There are also centres in Strathpine, Redcliffe, Logan and Cleveland (Redlands). "
                "You don't need a referral or a Medicare card, and if English is hard, the centre can bring in a phone interpreter."],
                icon="i-map-pin", lang="en", sources=[(MMHC_Q, "Department of Health"), (MMHC_N, "Northside centres"), (LOGAN, "Logan"), (REDLANDS, "Redlands"), (CENTRES, "Medicare Mental Health")]),
            card("Your university or GP", [
                "Students should try their university counselling service first; it's usually free. With Medicare, your GP can write a Mental Health Treatment Plan so part of a psychologist's fee comes back."],
                icon="i-graduation", lang="en"),
            card("NikMind, online and in Farsi", [
                "Our therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council. Sessions don't depend on your visa or Medicare, and usually cost less than a private session in Australia. "
                "The first 20-minute conversation is free, and students get a discount."],
                icon="i-video", ours=True, lang="en",
                extra='<div style="margin-top:.9rem">' + booking("Book the free conversation", f"{E} · options", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ]))
    + section("city-wait", head("The first years", "When everything is waiting on one answer", None, eyebrow_icon="i-clock")
        + topics([
            topic("i-heart-handshake", "tone-coral", "Waiting for a partner visa",
                  "One of you here and one there, or both here on a visa that isn't settled. Months without news wear a relationship down, even when you both want it.",
                  f"{E} · partner visa", "Couples Therapy", read=("/en/blog/partner-visa-waiting-australia/", "Read: Partner visa waiting in Australia"), lang="en"),
            topic("i-calendar-check", "tone-powder", "Living on a bridging visa",
                  "You don't know when the answer will come, so the house, the baby and the career move all wait. A long wait can look a lot like mild depression, and people tell themselves it's normal.",
                  f"{E} · PR wait", "Individual Therapy", read=("/en/blog/waiting-for-pr-australia-anxiety/", "Read: Waiting for PR in Australia"), lang="en"),
            topic("i-sun", "tone-sand", "A first year in a warm, spread-out city",
                  "Brisbane is spread out, and without a car friendships form slowly. The first year is usually lonelier than you expected, and that says nothing about your strength.",
                  f"{E} · first year", "Migration Psychology", read=("/en/blog/adjusting-to-life-in-brisbane/", "Read: Adjusting to life in Brisbane"), lang="en"),
        ])
        + crisis("In an emergency",
                 f"NikMind is not an emergency service. If you're in immediate danger, call {num('000')}. Queensland's {num('1300 642 255')} and Lifeline {num('13 11 14')} answer around the clock.")
        + others("More in Australia", [
            ("/en/cities/sydney/", "Sydney"), ("/en/cities/melbourne/", "Melbourne"), ("/en/cities/perth/", "Perth"),
            ("/en/cities/adelaide/", "Adelaide"), ("/en/countries/australia/", "Farsi-speaking therapists in Australia"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/brisbane/index.html",
    "description": "Farsi-speaking therapist for Iranians in Brisbane: 45-minute online sessions from 4 pm Brisbane time, the same all year. No referral or Medicare needed; the first conversation is free.",
    "h1_sub": "Online sessions in Farsi, from 4 pm Brisbane time",
    "tagline": "Your visa may be on hold. You don't have to be.",
    "subtitle": "Sessions are by video, last 45 minutes and don't depend on your visa, Medicare or a referral. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for relationships, waiting and loneliness",
                   "p": "From couples work to a child therapist, for families who are still settling in.",
                   "pick": ["meysam-nikdanesh", "mina-ansari", "mohammadhossein-farvardin", "yousef-asmari", "azin-fathi"]},
    "reviews": [2, 3, 4],
    "faq_h2": "Questions from Iranians in Brisbane",
    "faqs": [
        {"q": "What times can I book from Brisbane?",
         "a": "Queensland has no daylight saving, so our hours are 4 pm to 5 am Brisbane time all year. We agree the session time with you when you book."},
        {"q": "I'm on a bridging visa without Medicare. Is that a problem?",
         "a": "No. NikMind's online sessions don't depend on your visa or Medicare. Medicare Mental Health Centres don't need a Medicare card either."},
        {"q": "My partner is still in Iran. Can we have sessions together?",
         "a": "Yes. Each of you joins the online session from where you are. The therapist agrees the format of the first session with you."},
        {"q": "Can I claim sessions on Medicare?",
         "a": "No. Our therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council. If your insurer wants a letter or session certificates, we'll write them."},
        {"q": "What if I'm not satisfied?",
         "a": "We'll change your therapist at no cost, and a refund, if you ask for one, is processed within 72 hours."},
    ],
    "cta": {"eb": "From Brisbane", "h2": "The first conversation is free",
            "p": "Give it twenty minutes and tell us what's been on hold. We'll suggest a therapist who works with that, at a time that suits Brisbane."},
}

PAGES = [fa, en]
