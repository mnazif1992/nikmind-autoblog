from lib import *

ABS = "https://www.abs.gov.au/census/find-census-data/quickstats/2021/4203_5GPER"
FIFO_MHC = "https://www.mhc.wa.gov.au/media/2548/impact-of-fifo-work-arrangement-on-the-mental-health-and-wellbeing-of-fifo-workers-summary-report.pdf"
FIFO_CURTIN = "https://research.curtin.edu.au/businesslaw/wp-content/uploads/sites/5/2019/06/Case-Study-FOW-FIFO-Work-.pdf"
BETTER = "https://www.health.gov.au/sites/default/files/2025-10/better-access-fact-sheet-patients_0.pdf"
REDESIGN = "https://www.health.gov.au/sites/default/files/2025-10/better-access-redesign-from-1-november-2025_0.pdf"
MHC_GP = "https://www.mhc.wa.gov.au/getting-help/gps-psychologists-and-psychiatrists/"
MHERL = "https://www.mhc.wa.gov.au/getting-help/helplines/mental-health-emergency-response-line"
OSHC = "https://www.studyaustralia.gov.au/en/tools-and-resources/tips-and-advice-for-students/oshc-what-international-students-need-to-know"

S = "صفحه شهر پرت استرالیا"
fa_sections = (
    section("city", head(
        "پرت استرالیا · استرالیای غربی",
        "روانشناس ایرانی در پرت استرالیا: دو راهی که پیش رو داری",
        "یا از پزشک عمومی‌ات برنامه‌ی درمان سلامت روان می‌گیری و با بازپرداخت مدیکر پیش روانشناس محلی می‌روی، که جلسه‌اش معمولاً انگلیسی است. "
        "یا جلسه‌ی آنلاین فارسی می‌گیری با درمانگری که پروانه‌ی نظام روانشناسی ایران را دارد. جلسه‌های نیک‌مایند ۴۵ دقیقه است و به وقت پرت استرالیا از ۲ بعدازظهر شروع می‌شود.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("ساعت پرت استرالیا با تهران جور است", [
                "استرالیای غربی ساعت تابستانی ندارد و ایران هم دیگر ساعت را جابه‌جا نمی‌کند. پس پرت استرالیا تمام سال <b>۴ ساعت و ۳۰ دقیقه</b> از تهران جلوتر است. "
                "ساعت کاری ما، ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران، به وقت پرت استرالیا می‌شود ۲ بعدازظهر تا ۳ بامداد؛ جلسه‌ی ۶ عصر، بعد از کار، راحت جا می‌شود.",
                "تماس با خانواده هم همین‌طور است. عصرِ تو بعدازظهرِ آن‌هاست، نه نیمه‌شب."],
                n=1, extra=clock("Australia/Perth", "الان در پرت استرالیا", "الان در تهران")),
            card("جامعه‌ای کوچک که همه هم را می‌شناسند", [
                "در سرشماری ۲۰۲۱، <b>۶٬۲۲۴ نفر</b> از ساکنان پرت بزرگ متولد ایران بوده‌اند و <b>۵۴٫۵٪</b>شان لیسانس یا مدرک بالاتر دارند؛ این رقم در کل جمعیت پرت ۲۶٫۵٪ است.",
                "در جمعی به این کوچکی خبرها زود می‌چرخد. کسی که در ایران مهندس یا مدیر بوده و اینجا هنوز کار هم‌سطح خودش را پیدا نکرده، یا زوجی که رابطه‌شان لنگ می‌زند، "
                "معمولاً همه‌چیز را پشت لبخندِ مهمانی نوروز پنهان می‌کند. حرف‌زدن با درمانگری که بیرون از این حلقه است، این پنهان‌کاری را لازم نمی‌کند."],
                n=2, sources=[(ABS, "ABS، سرشماری ۲۰۲۱: متولدان ایران در پرت بزرگ")]),
            card("وقتی خبر بد از ایران می‌رسد", [
                "از پرت استرالیا به تهران پرواز مستقیم نیست. وقتی پدر یا مادری در ایران بیمار می‌شود، فاصله فقط ساعت پرواز نیست؛ مرخصی، هزینه و گاهی ویزا هم هست. "
                "خیلی‌ها مراسم عزیزشان را از پشت گوشی می‌بینند و فردا صبح سر کار می‌روند، انگار اتفاقی نیفتاده.",
                "این سوگی است که دوروبری‌هایت نمی‌بینند و برای همین بیشتر می‌ماند. حرف‌زدن درباره‌اش کمک می‌کند، حتی اگر ماه‌ها گذشته باشد. "
                '<a href="/blog/living-far-from-family-perth/">بخوان: دوری از خانواده در پرت استرالیا</a>'],
                n=3),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-fifo", head(
        "کار فایفو",
        "وقتی یکی از شما چند هفته در سایت است",
        "در استرالیای غربی حدود ۶۰ هزار نفر فایفو کار می‌کنند. پژوهشی که کمیسیون سلامت روان این ایالت سفارش داد نشان داد هم کارگرهای فایفو و هم همسرانشان سلامت روانِ بدتری از گروه‌های مقایسه دارند. "
        "برای خانواده‌ی ایرانی یک لایه‌ی دیگر هم هست: کسی که در خانه می‌ماند، مادر و خواهر و فامیلی ندارد که در نبودِ همسرش کمکش کنند.",
        eyebrow_icon="i-briefcase")
        + f'    {src([(FIFO_MHC, "کمیسیون سلامت روان استرالیای غربی، گزارش FIFO"), (FIFO_CURTIN, "دانشگاه کرتین")])}\n'
        + topics([
            topic("i-heart", "tone-powder", "کسی که در خانه می‌ماند",
                  "دو هفته همه‌چیز با توست: بچه، مریضی، خرید، تصمیم‌های کوچک و بزرگ. همسرت که برمی‌گردد باید دوباره برایش جا باز کنی و دو هفته بعد دوباره تنها می‌شوی. "
                  "اگر این رفت‌وبرگشت حرفش زده نشود، به دلخوری‌ای می‌رسد که هیچ‌کدام دلیلش را نمی‌دانید.",
                  f"{S} · فایفو: همسر در خانه", "درمان فردی"),
            topic("i-briefcase", "tone-sand", "کسی که به سایت می‌رود",
                  "شیفت‌های طولانی، اتاقی کوچک در کمپ و اینترنتی که همیشه خوب نیست. پژوهش‌ها نشان داده کارگرهای فایفو کمتر از بقیه سراغ کمک می‌روند. "
                  "جلسه را می‌شود در هفته‌های استراحت گذاشت تا لازم نباشد از کمپ حرف بزنی.",
                  f"{S} · فایفو: کارگر سایت", "درمان فردی",
                  read=("/blog/fifo-work-mental-health-perth/", "بخوان: کار فایفو و سلامت روان")),
            topic("i-heart-handshake", "tone-coral", "رابطه‌ای که هر بار از نو تنظیم می‌شود",
                  "زوج‌درمانی آنلاین را می‌شود با برنامه‌ی رفت‌وآمد هماهنگ کرد؛ جلسه‌ی مشترک وقتی هر دو در خانه‌اید، و اگر لازم شد جلسه‌ی جدا برای هر کدام. "
                  "شکل جلسه‌ی اول را درمانگر با شما تعیین می‌کند.",
                  f"{S} · فایفو: زوج‌درمانی", "زوج‌درمانی"),
        ]))
    + section("city-options", head(
        "گزینه‌ها در پرت استرالیا",
        "در پرت استرالیا از کجا می‌شود کمک گرفت؟",
        "این‌ها راه‌هایی است که در پرت استرالیا داری. ما یکی از آن‌ها هستیم و جای بقیه را نمی‌گیریم.")
        + cards([
            card("پزشک عمومی و برنامه‌ی درمان", [
                "پزشک عمومی (GP) برایت Mental Health Treatment Plan می‌نویسد و با آن برای حداکثر <b>۱۰ جلسه‌ی فردی در سال میلادی</b> بخشی از هزینه‌ی روانشناس را مدیکر برمی‌گرداند. "
                "از ۱ نوامبر ۲۰۲۵ این برنامه را فقط پزشکی می‌نویسد که در MyMedicare ثبتت کرده یا پزشک همیشگی‌ات است. اگر تازه آمده‌ای، اول یک GP ثابت پیدا کن."],
                icon="i-stethoscope", sources=[(BETTER, "وزارت بهداشت استرالیا، Better Access"), (REDESIGN, "تغییرات نوامبر ۲۰۲۵")]),
            card("مرکزهای رایگان، بدون نوبت", [
                "در <b>آرمادیل، میدلند، گاسنلز و میرابوکا</b> مرکز Medicare Mental Health هست که بزرگسالان بدون نوبت و ارجاع به آن سر می‌زنند؛ هر روز از ۱۰ صبح تا ۸ شب. "
                f"اگر نمی‌دانی کدام راه به کارت می‌آید، خط {num('1800 595 212')} راهنمایی‌ات می‌کند."],
                icon="i-map-pin", sources=[(MHC_GP, "کمیسیون سلامت روان استرالیای غربی")]),
            card("دانشجوها", [
                "دانشگاه‌های پرت استرالیا مرکز مشاوره‌ی دانشجویی دارند که معمولاً رایگان است، ولی به انگلیسی. بیمه‌ی OSHC بسته به سطحش ممکن است هزینه‌ی روانشناس خصوصی را بدهد یا ندهد. "
                "برای دانشجوها در نیک‌مایند تخفیف هم هست؛ جزئیاتش را در واتس‌اپ بپرس."],
                icon="i-graduation", sources=[(OSHC, "Study Australia، بیمه‌ی OSHC")]),
            card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. ارجاع GP لازم نیست و مدیکر هزینه را برنمی‌گرداند، "
                "ولی هزینه‌ی جلسه معمولاً از جلسه‌ی خصوصی در استرالیا کمتر است. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و اگر با درمانگرت جور نشدی، عوضش می‌کنیم."],
                icon="i-video", ours=True,
                extra='<div style="margin-top:.9rem">' + booking("رزرو گفت‌وگوی رایگان ۲۰ دقیقه‌ای", f"{S} · گزینه‌ها", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. اگر خودت یا کسی در خطر فوری است با {num('000')} تماس بگیر. "
                 f"خط اورژانس سلامت روان پرت (MHERL) شبانه‌روزی جواب می‌دهد: {num('1300 555 788')}. لایف‌لاین هم همیشه هست: {num('13 11 14')}.")
        + f'    {src([(MHERL, "کمیسیون سلامت روان استرالیای غربی، MHERL")])}\n'
        + reading("برای خواندن، از همین شهر", [
            ("/blog/starting-over-at-40-perth/", "شروع دوباره در چهل سالگی در پرت استرالیا"),
            ("/blog/job-search-stress-perth/", "استرس کاریابی در پرت استرالیا: وقتی تخصصت دیده نمی‌شود"),
            ("/blog/new-mum-no-family-support-perth/", "مادر شدن در پرت استرالیا بدون خانواده"),
        ])
        + others("شهرهای دیگر استرالیا", [
            ("/cities/sydney/", "سیدنی"), ("/cities/melbourne/", "ملبورن"), ("/cities/brisbane/", "بریزبن"),
            ("/cities/adelaide/", "آدلاید"), ("/countries/australia/", "روانشناس ایرانی در استرالیا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

fa = {
    "path": "cities/perth/index.html",
    "description": "روانشناس ایرانی برای ساکنان پرت استرالیا: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع GP، از ۲ بعدازظهر به وقت پرت. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از ۲ بعدازظهر به وقت پرت",
    "tagline": "تا تهران پرواز مستقیم نیست؛ تا جلسه، یک لینک.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع GP لازم ندارد. اگر نمی‌دانی با کدام درمانگر شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "شش درمانگر برای موضوع‌های این صفحه",
                   "p": "زوج‌درمانی برای خانواده‌های فایفو، سوگ و دلتنگی، فشار کار و فرزند. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": ["meysam-nikdanesh", "aliakbar-askari", "negin-milani", "sadaf-mafhoom", "fatemeh-abazari", "mahsa-naseri"]},
    "reviews": [0, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از پرت استرالیا",
    "faqs": [
        {"q": "از پرت استرالیا چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب به وقت تهران است که در پرت استرالیا می‌شود ۲ بعدازظهر تا ۳ بامداد. چون استرالیای غربی ساعت تابستانی ندارد، این فاصله تمام سال ثابت است."},
        {"q": "مدیکر یا بیمه هزینه‌ی جلسه‌ی نیک‌مایند را برمی‌گرداند؟",
         "a": "نه. درمانگرهای نیک‌مایند پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند و مدیکر فقط جلسه با روانشناس ثبت‌شده در استرالیا را پوشش می‌دهد. اگر بیمه‌ات بخواهد، برایت نامه و گواهی جلسه می‌نویسیم؛ قبول یا رد آن با بیمه است."},
        {"q": "با ویزای دانشجویی یا ۴۹۱ هم می‌توانم جلسه بگیرم؟",
         "a": "بله. برای جلسه‌ی آنلاین مدیکر یا ویزای خاصی لازم نیست. برای دانشجوها تخفیف داریم؛ جزئیاتش را در واتس‌اپ بپرس."},
        {"q": "همسرم فایفو کار می‌کند؛ زوج‌درمانی را چطور برگزار می‌کنید؟",
         "a": "جلسه‌ی مشترک آنلاین است و می‌شود آن را در هفته‌هایی گذاشت که هر دو در خانه‌اید. شکل جلسه‌ی اول، مشترک یا جدا، را درمانگر با شما تعیین می‌کند."},
        {"q": "اگر با درمانگرم راحت نبودم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از پرت استرالیا", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو این روزها چه چیزی سنگین است. در همین گفت‌وگو درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که با وقت پرت استرالیا جور است."},
}

# ---------------------------------------------------------------- English
E = "City page Perth (EN)"
en_sections = (
    section("city", head(
        "Perth · Western Australia",
        "Seeing a Farsi-speaking therapist from Perth: your two routes",
        "You can ask your GP for a Mental Health Treatment Plan and see a local psychologist with a Medicare rebate, usually in English. "
        "Or you can have online sessions in Farsi with a therapist licensed in Iran. NikMind sessions run for 45 minutes and start from 2 pm Perth time.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("Perth and Tehran keep the same gap all year", [
                "Western Australia has no daylight saving and Iran stopped changing its clocks, so Perth is always <b>4.5 hours ahead</b> of Tehran. "
                "Our hours, 9:30 am to 10:30 pm in Tehran, become 2 pm to 3 am in Perth. A 6 pm session after work fits easily.",
                "It also makes calls home easier than on the east coast: your evening is their afternoon, not their midnight."],
                n=1, lang="en", extra=clock("Australia/Perth", "Now in Perth", "Now in Tehran", "en")),
            card("A small community where people know each other", [
                "The 2021 Census counted <b>6,224 people</b> in Greater Perth who were born in Iran, and <b>54.5%</b> of them hold a bachelor's degree or higher, against 26.5% of Perth overall.",
                "In a community this size news travels fast. An engineer still waiting for a job at their level, or a couple quietly struggling, tends to keep it behind a smile at the Nowruz party. "
                "Talking to someone outside that circle means you don't have to."],
                n=2, lang="en", sources=[(ABS, "ABS 2021 Census: people in Greater Perth born in Iran")]),
            card("When the bad news comes from Iran", [
                "There are no direct flights from Perth to Tehran. When a parent falls ill, the distance is leave, cost and sometimes a visa, not just hours in the air. "
                "Plenty of people watch a funeral on a phone screen and go to work the next morning as if nothing happened.",
                "Grief that nobody around you sees tends to stay longer. It helps to talk about it, even months later. "
                '<a href="/en/blog/living-far-from-family-perth/">Read: Living in Perth far from family</a>'],
                n=3, lang="en"),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-fifo", head(
        "FIFO life",
        "When one of you is away on site for weeks",
        "Around 60,000 people in Western Australia work fly-in fly-out. Research commissioned by the state's Mental Health Commission found that FIFO workers and their partners both had poorer mental health than comparison groups. "
        "For Iranian families there is another layer: the partner at home usually has no parents or siblings nearby to lean on while the other is away.",
        eyebrow_icon="i-briefcase")
        + f'    {src([(FIFO_MHC, "WA Mental Health Commission FIFO report"), (FIFO_CURTIN, "Curtin University")])}\n'
        + topics([
            topic("i-heart", "tone-powder", "The partner at home",
                  "For two weeks everything is yours: the kids, the sick days, the shopping, every decision. Then your partner comes back, you make room, and two weeks later you're on your own again. "
                  "Left unspoken, that rhythm turns into resentment neither of you can explain.",
                  f"{E} · FIFO partner", "Individual Therapy", lang="en"),
            topic("i-briefcase", "tone-sand", "The one who flies out",
                  "Long shifts, a small room in camp and patchy internet. Research shows FIFO workers are less likely than others to ask for help. "
                  "Sessions can be booked for your weeks off, so you don't have to talk from camp.",
                  f"{E} · FIFO worker", "Individual Therapy",
                  read=("/en/blog/fifo-work-mental-health-perth/", "Read: FIFO work and mental health"), lang="en"),
            topic("i-heart-handshake", "tone-coral", "A relationship that resets every swing",
                  "Online couples therapy can follow your roster: joint sessions when you're both home, and separate ones if needed. "
                  "Your therapist will agree the format of the first session with you.",
                  f"{E} · FIFO couples", "Couples Therapy", lang="en"),
        ]))
    + section("city-options", head(
        "Options in Perth",
        "Where to get help in Perth",
        "These are the routes open to you in Perth. We are one of them, not a replacement for the others.")
        + cards([
            card("Your GP and a treatment plan", [
                "A GP can write you a Mental Health Treatment Plan, which gets part of the cost back from Medicare for up to <b>10 individual sessions per calendar year</b>. "
                "Since 1 November 2025 the plan must come from the practice you are registered with in MyMedicare or your usual doctor, so if you're new, find a regular GP first."],
                icon="i-stethoscope", lang="en", sources=[(BETTER, "Department of Health, Better Access"), (REDESIGN, "November 2025 changes")]),
            card("Free walk-in centres", [
                "Medicare Mental Health Centres in <b>Armadale, Midland, Gosnells and Mirrabooka</b> see adults without an appointment or referral, every day from 10 am to 8 pm. "
                f"If you're not sure which route suits you, {num('1800 595 212')} can point you in the right direction."],
                icon="i-map-pin", lang="en", sources=[(MHC_GP, "WA Mental Health Commission")]),
            card("Students", [
                "Perth's universities run student counselling services, usually free and in English. Depending on your level of cover, OSHC may or may not pay for a private psychologist. "
                "NikMind offers a student discount; ask us on WhatsApp for details."],
                icon="i-graduation", lang="en", sources=[(OSHC, "Study Australia: OSHC")]),
            card("Online sessions in Farsi with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. You don't need a GP referral and Medicare won't pay, "
                "but a session usually costs less than an uncovered private session in Australia. The first 20-minute conversation is free, and if a therapist isn't the right fit, we'll change them."],
                icon="i-video", ours=True, lang="en",
                extra='<div style="margin-top:.9rem">' + booking("Book the free 20-minute conversation", f"{E} · options", kind="precounsel", cls="btn btn-primary", icon="i-compass") + '</div>'),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. If you or someone else is in immediate danger, call {num('000')}. "
                 f"Perth's Mental Health Emergency Response Line (MHERL) answers 24/7 on {num('1300 555 788')}, and Lifeline is always there on {num('13 11 14')}.")
        + f'    {src([(MHERL, "WA Mental Health Commission: MHERL")])}\n'
        + reading("More from Perth", [
            ("/en/blog/starting-over-at-40-perth/", "Starting Over at 40 in Perth"),
            ("/en/blog/job-search-stress-perth/", "Job Hunting Stress in Perth: When Your Experience Isn't Seen"),
            ("/en/blog/new-mum-no-family-support-perth/", "New Mum With No Family Support in Perth"),
        ], lang="en")
        + others("More in Australia", [
            ("/en/cities/sydney/", "Sydney"), ("/en/cities/melbourne/", "Melbourne"), ("/en/cities/brisbane/", "Brisbane"),
            ("/en/cities/adelaide/", "Adelaide"), ("/en/countries/australia/", "Farsi-speaking therapists in Australia"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/perth/index.html",
    "description": "Farsi-speaking therapist for Iranians in Perth: 45-minute online sessions, no GP referral, from 2 pm Perth time. The first 20-minute conversation is free.",
    "h1_sub": "Online sessions in Farsi, from 2 pm Perth time",
    "tagline": "No direct flight to Tehran. One link to your session.",
    "subtitle": "Sessions are by video, last 45 minutes and need no GP referral. If you're not sure which therapist to start with, the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Six therapists for what this page covers",
                   "p": "Couples work for FIFO families, grief at a distance, work pressure and parenting. The full list of 40+ therapists is on the therapists page.",
                   "pick": ["meysam-nikdanesh", "aliakbar-askari", "negin-milani", "sadaf-mafhoom", "fatemeh-abazari", "mahsa-naseri"]},
    "reviews": [0, 3, 4],
    "faq_h2": "Common questions about therapy from Perth",
    "faqs": [
        {"q": "What times can I book from Perth?",
         "a": "Our hours are 9:30 am to 10:30 pm Tehran time, which is 2 pm to 3 am in Perth. Western Australia has no daylight saving, so the gap stays the same all year."},
        {"q": "Will Medicare or my insurer cover NikMind sessions?",
         "a": "No. Our therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council, and Medicare only covers psychologists registered in Australia. If your insurer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "Can I book on a student or 491 visa?",
         "a": "Yes. Online sessions don't need Medicare or any particular visa. We offer a student discount; ask on WhatsApp for details."},
        {"q": "My partner works FIFO. How does couples therapy work?",
         "a": "Joint sessions are online and can be booked for the weeks you are both home. Your therapist will agree with you whether the first session is joint or separate."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it is processed within 72 hours."},
    ],
    "cta": {"eb": "From Perth", "h2": "A free 20-minute conversation",
            "p": "Tell us what has been weighing on you. In that conversation we suggest a therapist who has worked with the same issue, at a time that suits Perth."},
}

PAGES = [fa, en]
