from lib import *

ABS = "https://www.abs.gov.au/census/find-census-data/quickstats/2021/4203_1GSYD"
NSW_MHL = "https://www.health.nsw.gov.au/mentalhealth/Pages/Mental-Health-Line.aspx"
LIFELINE_NSW = "https://www.lifeline.org.au/get-help/national-services/nsw-mental-health-line"
MMHC = "https://www.health.gov.au/medicare-mental-health"
BETTER = "https://www.health.gov.au/sites/default/files/2025-10/better-access-fact-sheet-patients_0.pdf"

S = "صفحه شهر سیدنی"
P = lambda t: f'    <p class="reveal" style="margin-top:1.1rem;font-size:.97rem;line-height:2.05;color:var(--muted-foreground)">{t}</p>\n'

fa_sections = (
    section("city", head(
        "سیدنی · نیو ساوت ولز",
        "روانشناس ایرانی در سیدنی: حضوری هم پیدا می‌شود، پس چرا آنلاین؟",
        "در سیدنی روانشناس فارسی‌زبانِ حضوری کم نیست و اگر وقتش را داری، گزینه‌ی خوبی است. جلسه‌ی آنلاین نیک‌مایند برای وقتی است که رفت‌وآمد جا نمی‌شود، "
        "می‌خواهی بین بیش از ۴۰ درمانگر انتخاب کنی، یا ترجیح می‌دهی درمانگرت در شهر خودت نباشد. جلسه ۴۵ دقیقه است و از عصر به وقت سیدنی شروع می‌شود.",
        eyebrow_icon="i-map-pin")
        + P("سیدنی بزرگ‌ترین جمع ایرانی استرالیا را دارد: در سرشماری ۲۰۲۱، <b>۲۶٬۰۴۴ نفر</b> از ساکنان سیدنی بزرگ متولد ایران بوده‌اند، بیش از یک‌سوم همه‌ی متولدان ایران در کل استرالیا. "
            "از هر ده نفرشان حدود هفت نفر شهروند استرالیا شده‌اند. یعنی بیشترشان دیگر تازه‌وارد نیستند؛ مسئله‌ها هم از جنس سال اول نیست.")
        + P("آنچه در سیدنی زیاد به اتاق درمان می‌آید، بیشتر از دلتنگی، فرسودگی است: اجاره‌ای که هر سال بالا می‌رود، رفت‌وآمد یک‌ساعته، کار دوم برای اینکه قسط‌ها برسد، "
            "و رابطه‌ای که دیگر وقتی برای خودش ندارد. جمعِ ایرانیِ بزرگ هم همیشه کمک نیست؛ گاهی فقط جای بیشتری برای مقایسه‌شدن است.")
        + f'    {src([(ABS, "ABS، سرشماری ۲۰۲۱: متولدان ایران در سیدنی بزرگ")])}\n'
        + cards([card("ساعت جلسه در سیدنی با فصل عوض می‌شود", [
            "سیدنی ساعت تابستانی دارد و ایران ندارد. از اوایل آوریل تا اوایل اکتبر سیدنی <b>۶ ساعت و ۳۰ دقیقه</b> از تهران جلوتر است و بقیه‌ی سال <b>۷ ساعت و ۳۰ دقیقه</b>. "
            "ساعت کاری ما، ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران، به وقت سیدنی از ۴ یا ۵ عصر شروع می‌شود. جلسه‌ی ۷ شب، بعد از رسیدن به خانه، معمولاً بهترین وقت است."],
            icon="i-clock", extra=clock("Australia/Sydney", "الان در سیدنی", "الان در تهران"))]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-pressure", head(
        "زندگی در سیدنی",
        "سه فشاری که در سیدنی کمتر درباره‌اش حرف زده می‌شود",
        None, eyebrow_icon="i-briefcase")
        + topics([
            topic("i-badge-dollar", "tone-sand", "خانه‌ای که امن نیست",
                  "قرارداد اجاره‌ای که شاید تمدید نشود، صاحبخانه‌ای که می‌خواهد بفروشد، و هر سال جابه‌جایی. وقتی خانه موقت است، آرام‌گرفتن هم سخت می‌شود و این اضطراب به کار و خواب هم می‌رسد.",
                  f"{S} · اجاره", "درمان فردی", read=("/blog/rental-stress-sydney/", "بخوان: استرس اجاره خانه در سیدنی")),
            topic("i-clock", "tone-powder", "روزی که برای خودت چیزی از آن نمی‌ماند",
                  "یک ساعت رفت، یک ساعت برگشت، شاید شیفت آخر هفته. خستگی کم‌کم شکل بی‌حوصلگی و زودرنجی می‌گیرد و اول از همه نزدیک‌ترین آدم‌ها آن را می‌بینند.",
                  f"{S} · فشار کار", "درمان فردی", read=("/blog/work-life-balance-sydney/", "بخوان: فشار کار و رفت‌وآمد در سیدنی")),
            topic("i-heart-handshake", "tone-coral", "پول و رابطه",
                  "خیلی از دعواهای زوج‌های مهاجر در ظاهر سر خرج است و در اصل سر اینکه چه کسی بیشتر قربانی داده. زوج‌درمانی به فارسی کمک می‌کند این حرف بی‌طعنه زده شود.",
                  f"{S} · زوج و پول", "زوج‌درمانی", read=("/blog/couples-conflict-sydney/", "بخوان: اختلاف زوجین ایرانی در سیدنی")),
        ]))
    + section("city-options", head(
        "گزینه‌ها در سیدنی",
        "اگر بخواهی از خودِ سیدنی شروع کنی",
        None)
        + cards([
            card("خط سلامت روان نیو ساوت ولز", [
                f"شماره‌ی {num('1800 011 511')} شبانه‌روز جواب می‌دهد. یک متخصص سلامت روان وضعیتت را کوتاه ارزیابی می‌کند و تو را به خدمات دولتی مناسب وصل می‌کند. "
                f"خط به انگلیسی است، ولی اگر با مترجم راحت‌تری، اول با TIS به شماره‌ی {num('131 450')} تماس بگیر و بخواه به این خط وصلت کنند."],
                icon="i-phone", sources=[(NSW_MHL, "NSW Health"), (LIFELINE_NSW, "Lifeline: NSW Mental Health Line")]),
            card("مرکزهای رایگان Medicare Mental Health", [
                "در بلک‌تاون و کنتربری (وایلی پارک) مرکزهایی هست که بزرگسالان بدون ارجاع و بدون کارت مدیکر به آن‌ها سر می‌زنند. ساعت هر مرکز فرق دارد؛ پیش از رفتن صفحه‌ی همان مرکز را ببین."],
                icon="i-map-pin", sources=[(MMHC, "وزارت بهداشت استرالیا")]),
            card("روانشناس با برنامه‌ی درمان GP", [
                "اگر مدیکر داری، پزشک عمومی‌ات می‌تواند برنامه‌ی درمان سلامت روان بنویسد تا برای حداکثر ۱۰ جلسه‌ی فردی در سال بخشی از هزینه برگردد. "
                "در سیدنی روانشناس‌هایی هستند که فارسی هم حرف می‌زنند؛ اگر حضوری می‌خواهی، از GP بخواه سراغشان را بگیرد."],
                icon="i-stethoscope", sources=[(BETTER, "Better Access")]),
            card("جلسه‌ی آنلاین با نیک‌مایند", [
                "بدون رفت‌وآمد و بدون ارجاع، با درمانگرانی که پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. مدیکر هزینه را برنمی‌گرداند، ولی جلسه معمولاً از جلسه‌ی خصوصی در سیدنی ارزان‌تر است. "
                "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                icon="i-video", ours=True,
                extra='<div style="margin-top:.9rem">' + booking("رزرو گفت‌وگوی رایگان", f"{S} · گزینه‌ها", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ])
        + crisis("اگر الان در خطری",
                 f"جلسه‌ی آنلاین برای وضعیت اضطراری نیست. در خطر فوری با {num('000')} تماس بگیر. خط سلامت روان نیو ساوت ولز {num('1800 011 511')} و لایف‌لاین {num('13 11 14')} شبانه‌روزی‌اند.")
        + others("استرالیا", [
            ("/cities/melbourne/", "ملبورن"), ("/cities/brisbane/", "بریزبن"), ("/cities/perth/", "پرت استرالیا"),
            ("/cities/adelaide/", "آدلاید"), ("/countries/australia/", "روانشناس ایرانی در استرالیا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

fa = {
    "path": "cities/sydney/index.html",
    "description": "در سیدنی روانشناس فارسی‌زبان حضوری هم هست؛ نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای با بیش از ۴۰ درمانگر ایرانی دارد، از عصر به وقت سیدنی و بدون ارجاع GP.",
    "h1_sub": "جلسه‌ی آنلاین فارسی، بی‌رفت‌وآمد، از عصر به وقت سیدنی",
    "tagline": "شهر بزرگ، روزهای پر، و یک ساعت برای خودت.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع GP لازم ندارد. ساعت را با وقت سیدنی هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "برای فرسودگی، رابطه و اضطراب",
                   "p": "چند درمانگر که با این موضوع‌ها زیاد کار کرده‌اند. همه‌ی درمانگرها را در صفحه‌ی درمانگرها می‌بینی.",
                   "pick": ["meysam-nikdanesh", "mohammadreza-mohseni", "zahra-rezazadeh", "arman-khazaei", "farimah-farhangi", "sareh-askari"]},
    "reviews": [1, 2, 3],
    "faq_h2": "پرسش‌های ایرانی‌های سیدنی",
    "faqs": [
        {"q": "از سیدنی چه ساعتی می‌شود جلسه گرفت؟",
         "a": "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب به وقت تهران است. از آوریل تا اکتبر این یعنی ۴ عصر تا ۵ صبح سیدنی، و در ماه‌های ساعت تابستانی ۵ عصر تا ۶ صبح."},
        {"q": "در سیدنی روانشناس فارسی‌زبان حضوری هست؛ آنلاین چه فرقی دارد؟",
         "a": "اگر وقت رفت‌وآمد داری و درمانگر حضوری مناسبی پیدا کرده‌ای، همان خوب است. جلسه‌ی آنلاین رفت‌وآمد ندارد، انتخاب بین بیش از ۴۰ درمانگر را ممکن می‌کند و درمانگر بیرون از جمع ایرانی شهرت است."},
        {"q": "مدیکر هزینه‌ی جلسه را برمی‌گرداند؟",
         "a": "نه. درمانگرهای نیک‌مایند پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند و مدیکر این جلسه‌ها را پوشش نمی‌دهد. اگر بیمه‌ی خصوصی‌ات نامه یا گواهی جلسه بخواهد، برایت می‌نویسیم."},
        {"q": "زوج‌درمانی برای دعواهای مالی هم هست؟",
         "a": "بله. خیلی از زوج‌ها به خاطر پول و تقسیم کار می‌آیند. جلسه آنلاین و مشترک است و شکل جلسه‌ی اول را درمانگر با شما تعیین می‌کند."},
        {"q": "اگر بعد از جلسه‌ی اول راضی نبودم؟",
         "a": "درمانگر را بدون هزینه عوض می‌کنیم، و اگر بازپرداخت بخواهی ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از سیدنی", "h2": "بیست دقیقه، بی‌هزینه، از خانه",
            "p": "قبل از هر تصمیمی، کوتاه حرف بزنیم. می‌گویی چه چیزی این روزها سنگین است و درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده، در ساعتی که بعد از کارت جا شود."},
}

E = "City page Sydney (EN)"
PE = lambda t: f'    <p class="reveal" style="margin-top:1.1rem;font-size:.97rem;line-height:1.85;color:var(--muted-foreground)">{t}</p>\n'
en_sections = (
    section("city", head(
        "Sydney · New South Wales",
        "Iranian therapist in Sydney: there are local ones, so why online?",
        "Sydney does have Farsi-speaking psychologists you can see in person, and if you have the time, that is a good option. NikMind's online sessions are for when the commute won't fit, "
        "when you want a choice of 40+ therapists, or when you'd rather your therapist wasn't part of your own city's community. Sessions last 45 minutes and start in the late afternoon Sydney time.",
        eyebrow_icon="i-map-pin")
        + PE("Sydney has Australia's largest Iranian community. The 2021 Census counted <b>26,044 people</b> in Greater Sydney born in Iran, more than a third of all Iran-born people in Australia, "
             "and around seven in ten of them are Australian citizens. Most are well past their first year, and so are their problems.")
        + PE("What Sydney brings into the therapy room is more often exhaustion than homesickness: rent that climbs every year, an hour's commute each way, a second job to keep up with repayments, "
             "and a relationship with no time left for itself. A big Iranian network isn't always a comfort either; sometimes it is just more people to be compared with.")
        + f'    {src([(ABS, "ABS 2021 Census: people in Greater Sydney born in Iran")])}\n'
        + cards([card("Session times shift with daylight saving", [
            "Sydney has daylight saving and Iran doesn't. From early April to early October Sydney is <b>6.5 hours ahead</b> of Tehran, and <b>7.5 hours</b> for the rest of the year. "
            "Our hours, 9:30 am to 10:30 pm Tehran, start at 4 or 5 pm in Sydney. A 7 pm session, once you're home, usually works best."],
            icon="i-clock", lang="en", extra=clock("Australia/Sydney", "Now in Sydney", "Now in Tehran", "en"))]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-pressure", head(
        "Life in Sydney", "Three pressures Sydney people rarely talk about", None, eyebrow_icon="i-briefcase")
        + topics([
            topic("i-badge-dollar", "tone-sand", "A home that doesn't feel secure",
                  "A lease that may not be renewed, a landlord who wants to sell, another move every year. When home is temporary it's hard to settle, and the worry follows you into work and sleep.",
                  f"{E} · rent", "Individual Therapy", read=("/en/blog/rental-stress-sydney/", "Read: Rental stress in Sydney"), lang="en"),
            topic("i-clock", "tone-powder", "Days with nothing left for you",
                  "An hour there, an hour back, maybe a weekend shift. Tiredness slowly turns into irritability, and the people closest to you notice it first.",
                  f"{E} · work pressure", "Individual Therapy", read=("/en/blog/work-life-balance-sydney/", "Read: Work, commute and burnout in Sydney"), lang="en"),
            topic("i-heart-handshake", "tone-coral", "Money and the relationship",
                  "Many migrant couples argue about spending on the surface and, underneath, about who has given up more. Couples therapy in Farsi helps say that without the sting.",
                  f"{E} · couples and money", "Couples Therapy", read=("/en/blog/couples-conflict-sydney/", "Read: Iranian couples counselling in Sydney"), lang="en"),
        ]))
    + section("city-options", head("Options in Sydney", "If you'd rather start locally", None)
        + cards([
            card("NSW Mental Health Line", [
                f"{num('1800 011 511')} answers 24/7. A mental health professional does a short assessment and links you to the right NSW Health service. "
                f"The line runs in English; if you'd like an interpreter, call TIS National on {num('131 450')} first and ask to be connected."],
                icon="i-phone", lang="en", sources=[(NSW_MHL, "NSW Health"), (LIFELINE_NSW, "Lifeline: NSW Mental Health Line")]),
            card("Free Medicare Mental Health Centres", [
                "Centres in Blacktown and Canterbury (Wiley Park) see adults without a referral or a Medicare card. Opening hours differ, so check the centre's page before you go."],
                icon="i-map-pin", lang="en", sources=[(MMHC, "Department of Health")]),
            card("A psychologist through your GP", [
                "With Medicare, your GP can write a Mental Health Treatment Plan that gets part of the cost back for up to 10 individual sessions a year. "
                "Some Sydney psychologists also speak Farsi; if you want to be seen in person, ask your GP to look for one."],
                icon="i-stethoscope", lang="en", sources=[(BETTER, "Better Access")]),
            card("Online sessions with NikMind", [
                "No commute and no referral, with therapists licensed by Iran's Psychology and Counselling Organization or Medical Council. Medicare doesn't pay, but a session usually costs less than a private one in Sydney. "
                "The first 20-minute conversation is free."],
                icon="i-video", ours=True, lang="en",
                extra='<div style="margin-top:.9rem">' + booking("Book the free conversation", f"{E} · options", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ])
        + crisis("If you're in danger now",
                 f"Online therapy isn't for emergencies. If you're in immediate danger, call {num('000')}. The NSW Mental Health Line {num('1800 011 511')} and Lifeline {num('13 11 14')} both answer around the clock.")
        + others("Australia", [
            ("/en/cities/melbourne/", "Melbourne"), ("/en/cities/brisbane/", "Brisbane"), ("/en/cities/perth/", "Perth"),
            ("/en/cities/adelaide/", "Adelaide"), ("/en/countries/australia/", "Farsi-speaking therapists in Australia"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/sydney/index.html",
    "description": "Sydney has local Farsi-speaking psychologists; NikMind offers 45-minute online sessions with 40+ Iranian therapists, from late afternoon Sydney time, no GP referral needed.",
    "h1_sub": "Online sessions in Farsi, no commute, from late afternoon Sydney time",
    "tagline": "A big city, full days, and one hour for yourself.",
    "subtitle": "Sessions are by video, last 45 minutes and need no GP referral. We match the time to Sydney, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "For burnout, relationships and anxiety",
                   "p": "A few therapists who work with these issues a lot. The full team is on the therapists page.",
                   "pick": ["meysam-nikdanesh", "mohammadreza-mohseni", "zahra-rezazadeh", "arman-khazaei", "farimah-farhangi", "sareh-askari"]},
    "reviews": [1, 2, 3],
    "faq_h2": "Questions from Iranians in Sydney",
    "faqs": [
        {"q": "What times can I book from Sydney?",
         "a": "We work 9:30 am to 10:30 pm Tehran time. From April to October that is 4 pm to 5 am in Sydney, and during daylight saving 5 pm to 6 am."},
        {"q": "There are Farsi-speaking psychologists in Sydney. Why online?",
         "a": "If you have time to travel and you've found a good local therapist, that works. Online means no commute, a choice of 40+ therapists, and a therapist outside your city's Iranian circle."},
        {"q": "Can I claim sessions on Medicare?",
         "a": "No. Our therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council, and Medicare doesn't cover these sessions. If your private insurer asks for a letter or session certificates, we'll provide them."},
        {"q": "Is couples therapy useful for arguments about money?",
         "a": "Yes. Many couples come because of money and how the load is shared. Sessions are joint and online, and the therapist agrees the format of the first one with you."},
        {"q": "What if I'm not happy after the first session?",
         "a": "We'll change your therapist at no cost, and if you ask for a refund it is processed within 72 hours."},
    ],
    "cta": {"eb": "From Sydney", "h2": "Twenty minutes, free, from home",
            "p": "Before you decide anything, let's talk briefly. Tell us what has been heavy lately, and we'll suggest a therapist who knows that issue, at a time that fits after work."},
}

PAGES = [fa, en]
