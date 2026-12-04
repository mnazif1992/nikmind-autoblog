from us_common import *

S = "صفحه شهر آتلانتا"
fa_sections = (
    section("city", head(
        "آتلانتا · جورجیا",
        "روانشناس ایرانی در آتلانتا: وقتی خبرِ ایران به کلاس بچه‌ات هم می‌رسد",
        "از آتلانتا می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی، برای خودت یا برای بچه‌ات، بدون ارجاع و در هر ساعتی که برایت راحت است. "
        "درمانگرهای کودک و نوجوان ما جدا با بچه و جدا با پدر و مادر کار می‌کنند.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("جامعه‌ای کوچک در شهری بزرگ", [
                "به نوشته‌ی روزنامه‌ی آتلانتا جورنال‌کانستیتوشن، بر پایه‌ی آمار سرشماری، حدود ۸٬۳۰۰ نفر با تبار ایرانی در شهرستان‌های اصلی منطقه‌ی آتلانتا زندگی می‌کنند و حدود ۱۱ هزار نفر در کل جورجیا. "
                "یعنی بچه‌ی ایرانی در آتلانتا خیلی وقت‌ها تنها ایرانیِ کلاسش است."],
                n=1, sources=[(ATL_AJC, "Atlanta Journal-Constitution، ژوئن ۲۰۲۵")]),
            card("وقتی ایران تیتر خبرهاست", [
                "در همان گزارش، مدیر شاخه‌ی جورجیای شورای روابط آمریکایی-اسلامی (CAIR) گفته بود که حمله‌ها و درگیری‌ها احساسات ضدمسلمان را بالا می‌برد، "
                "از جمله آزار و قلدری در مدرسه و تبعیض در فرودگاه و محل کار.",
                "بچه‌ها معمولاً این را به پدر و مادر نمی‌گویند. نمی‌خواهند نگرانی خانه را بیشتر کنند، یا خجالت می‌کشند. "
                "نشانه‌هایش را باید جای دیگری دید: دل‌درد صبح‌های مدرسه، کم‌حرفی، یا اصرار ناگهانی به اینکه «به کسی نگو ما ایرانی هستیم»."],
                n=2, sources=[(ATL_AJC, "Atlanta Journal-Constitution")]),
        ])
        + clock_block("America/New_York", "آتلانتا"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-family", head(
        "برای خانواده‌ها",
        "بچه‌ای که خبر را از بقیه زودتر می‌گیرد",
        "خبرهای ایران اول به پدر و مادر می‌رسد، ولی بچه‌ها از چهره‌ی آن‌ها زودتر از هر تیتری می‌فهمند. این‌ها موقعیت‌هایی است که درمانگر کودک و نوجوان در آن کمک می‌کند.")
        + topics([
            topic("i-baby", "tone-peach", "کودکی که از صدای اخبار می‌ترسد",
                  "سؤال‌های تکراری درباره‌ی پدربزرگ و مادربزرگ، کابوس، یا چسبیدن به مادر. چند جلسه برای بچه و جلسه‌ای جدا برای پدر و مادر، که بدانند چه بگویند و چه نگویند.",
                  f"{S} · کودک", "کودک و نوجوان"),
            topic("i-users", "tone-mint", "نوجوانی که در مدرسه اذیت می‌شود",
                  "اگر نوجوانت ناگهان نمی‌خواهد مدرسه برود یا هویتش را پنهان می‌کند، با او درباره‌ی آن حرف بزن، و اگر حرف نمی‌زند، بگذار با کسی بیرون از خانه حرف بزند.",
                  f"{S} · نوجوان", "کودک و نوجوان",
                  read=("/blog/iranian-american-parents-and-kids/", "بخوان: شکاف نسلی والدین ایرانی و فرزندان آمریکایی")),
        ]),
        cls="section bg-fade-down")
    + section("city-cdc", head(
        "آتلانتا و CDC",
        "شهری که کارش سلامت مردم بود",
        None, small=True)
        + cards([
            card("سال سختِ مرکز کنترل بیماری‌ها", [
                "مرکز کنترل و پیشگیری بیماری‌های آمریکا (CDC) در آتلانتاست. در بازسازی وزارت بهداشت در فروردین ۱۴۰۴، این مرکز ۲٬۴۰۰ موقعیت شغلی از دست داد "
                "و به گزارش KFF Health News، تا پایان ۲۰۲۵ حدود یک‌چهارم نیروهایش را از دست داده بود.",
                "برای پژوهشگر یا کارمند مهاجری که کارش با اقامتش گره خورده، از دست دادن شغل فقط بحران مالی نیست؛ "
                "حس بی‌ارزش شدن کاری است که سال‌ها به آن افتخار می‌کرد. اگر خودت یا همسرت در این موج بوده‌اید، این خشم و سوگ را جدی بگیر. "
                '<a href="/blog/tech-layoff-visa-stress/">بخوان: هفته‌های اول بعد از اخراج</a>'],
                icon="i-briefcase", sources=[(ATL_CDC, "FOX 5 Atlanta"), (CDC_KFF, "KFF Health News")]),
        ]))
    + section("city-help", head(
        "کمک در جورجیا",
        "یک شماره برای همه‌ی ایالت",
        None, small=True)
        + cards([
            card("خط بحران و دسترسی جورجیا (GCAL)", [
                f"شبانه‌روزی است: {num('1-800-715-4225')}. در جورجیا تماس‌های {num('988')} را هم همین مرکز جواب می‌دهد و برای بیش از ۲۵۰ زبان مترجم تلفنی دارد. "
                "اگر لازم باشد، تیم سیار بحران را به خانه می‌فرستد."],
                icon="i-phone", sources=[(GCAL, "Georgia DBHDD"), (GA_988, "Georgia DBHDD، ۹۸۸")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی آمریکا هزینه را نمی‌دهد، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کم‌هزینه‌تر است. برای بچه‌ها، درمانگر کودک و نوجوان داریم."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر کسی همین حالا در خطر است",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. {num('988')} یا خط GCAL ({num('1-800-715-4225')}) شبانه‌روز جواب می‌دهند، "
                 "حتی اگر نگران نوجوانت باشی؛ در تماس تلفنی می‌شود مترجم فارسی خواست.")
        + reading("برای خواندن", [
            ("/blog/iranian-american-parents-and-kids/", "شکاف نسلی والدین ایرانی و فرزندان آمریکایی: پلی بین دو دنیا"),
            ("/blog/bilingual-children/", "کودک دوزبانه در خانواده‌ی ایرانی مهاجر: زبان، هویت و نگرانی‌های پدر و مادر"),
            ("/blog/tech-layoff-visa-stress/", "استرس اخراج و ویزای کاری در آمریکا: هفته‌های اول را چطور بگذرانی"),
        ])
        + us_others("atlanta"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "mohammadreza-daroonparvar", "fariba-kamali", "zahra-rezazadeh", "hani-rahimi"]

fa = {
    "path": "cities/atlanta/index.html",
    "description": "روانشناس ایرانی در آتلانتا: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی برای بزرگسال، کودک و نوجوان، بدون ارجاع و در هر ساعتی که راحتی. وقتی خبرهای ایران به مدرسه‌ی بچه‌ها می‌رسد، یا کار از دست رفته. خط GCAL جورجیا. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از آتلانتا",
    "tagline": "بچه‌ها خبر را از چهره‌ی ما می‌خوانند.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. برای بچه‌ها درمانگر کودک و نوجوان داریم. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "از درمانگر کودک تا روان‌درمانگر بزرگسال",
                   "p": "دو درمانگر کودک و نوجوان برای بچه‌هایی که می‌ترسند یا اذیت می‌شوند، و روان‌درمانگرهایی برای پدر و مادرها. دکتر نیک‌دانش و دکتر رضازاده جلسه به انگلیسی هم دارند. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 2, 4],
    "faq_h2": "پرسش‌های خانواده‌های آتلانتا",
    "faqs": [
        {"q": "از آتلانتا چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد، مثلاً بعد از مدرسه‌ی بچه‌ها. موقع رزرو، وقت جلسه را با ساعت آتلانتا هماهنگ می‌کنیم."},
        {"q": "بچه‌ام فارسی را خوب حرف نمی‌زند؛ جلسه به انگلیسی ممکن است؟",
         "a": "بله. دکتر میثم نیک‌دانش، دکتر زهرا رضازاده و دکتر محمد غضنفری جلسه به انگلیسی هم دارند. موقع رزرو بگو تا مناسب‌ترین درمانگر پیشنهاد شود."},
        {"q": "از چه سنی بچه می‌تواند خودش جلسه داشته باشد؟",
         "a": "سن ثابتی نداریم. درمانگر کودک اول با شما حرف می‌زند و بعد تصمیم می‌گیرد که جلسه با خود بچه باشد، با شما، یا هر دو."},
        {"q": "بیمه ندارم؛ می‌توانم با شما جلسه بگیرم؟",
         "a": "بله. برای جلسه با نیک‌مایند نه بیمه لازم است نه ارجاع پزشک. اگر بعداً بیمه‌ای مدرک خواست، نامه و گواهی جلسه می‌نویسیم."},
        {"q": "اگر با درمانگر جور نشدیم چه؟",
         "a": "درمانگر را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از آتلانتا", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو نگرانی‌ات درباره‌ی خودت است یا بچه‌ات. درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده، در ساعتی که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "City page Atlanta (EN)"
en_sections = (
    section("city", head(
        "Atlanta · Georgia",
        "A Farsi-speaking therapist in Atlanta, for you or your kids",
        "From Atlanta you can book 45-minute online sessions with NikMind, in Farsi or in English, with no referral and at a time that suits you. "
        "Our child and teen therapists work with kids and parents separately.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("When Iran is in the headlines", [
                "About 8,300 people of Iranian descent live in metro Atlanta's core counties, the Atlanta Journal-Constitution reported from Census figures, so an Iranian-American kid is often the only one in class. "
                "In the same report, CAIR Georgia's director warned that conflict involving Iran fuels bullying in schools and discrimination at airports and workplaces. "
                "Kids rarely tell their parents. Watch for stomach aches on school mornings, going quiet, or asking you not to tell anyone the family is Iranian."],
                n=1, lang="en", sources=[(ATL_AJC, "Atlanta Journal-Constitution, June 2025")]),
            card("After the CDC cuts", [
                "The Atlanta-based CDC lost 2,400 positions in the 2025 HHS restructuring and, by the end of that year, roughly a quarter of its workforce. "
                "If you or your partner lost a job you were proud of, the anger and grief are real, and so is the strain on a family."],
                n=2, lang="en", sources=[(ATL_CDC, "FOX 5 Atlanta"), (CDC_KFF, "KFF Health News")]),
        ])
        + clock_block("America/New_York", "Atlanta", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Georgia",
        "One state line, and therapists for kids",
        None)
        + cards([
            card("Georgia Crisis & Access Line (GCAL)", [
                f"24/7 on {num('1-800-715-4225')}. GCAL also answers {num('988')} calls in Georgia, with phone interpreters for 250+ languages, and can send a mobile crisis team."],
                icon="i-phone", lang="en", sources=[(GCAL, "Georgia DBHDD"), (GA_988, "Georgia DBHDD: 988")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. You don't need insurance to book, "
                "and Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-users", "tone-mint", "A teen who's being picked on",
                  "If your teenager suddenly doesn't want to go to school or hides where the family is from, it's worth a conversation, and if they won't talk to you, someone outside the family can help.",
                  f"{E} · teens", "Child & Adolescent", lang="en"),
        ])
        + crisis("If someone is in danger right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. {num('988')} and GCAL ({num('1-800-715-4225')}) answer 24/7, including if you're worried about your teen.")
        + reading("More to read", [
            ("/en/blog/iranian-american-parents-and-kids/", "Iranian American Parents and Kids: Building a Bridge Between Two Worlds"),
            ("/en/blog/bilingual-children/", "Raising Bilingual Children in an Iranian Family Abroad: Language, Identity and Common Worries"),
        ], lang="en")
        + us_others("atlanta", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/atlanta/index.html",
    "description": "Farsi-speaking therapist for Iranians in Atlanta: 45-minute online sessions for adults, kids and teens, in Farsi or English, no referral, at a time that suits you. For kids facing bullying when Iran is in the news, and families after job loss. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Atlanta",
    "tagline": "Kids read the news on their parents' faces.",
    "subtitle": "Video sessions of 45 minutes, no referral needed, with child and teen therapists. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "From child therapists to adult psychotherapy",
                   "p": "Two child and teen therapists for kids who are scared or picked on, and psychotherapists for parents. Dr. Nikdanesh and Dr. Rezazadeh also see clients in English. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 2, 4],
    "faq_h2": "Questions from families in Atlanta",
    "faqs": [
        {"q": "What times can I book from Atlanta?",
         "a": "Whenever suits you, after school for example. When you book, we set the session in Atlanta time."},
        {"q": "My child mostly speaks English. Is that a problem?",
         "a": "No. Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English. Tell us when you book and we'll suggest the best fit."},
        {"q": "At what age can my child have sessions?",
         "a": "There's no fixed age. The child therapist talks with you first and then decides whether sessions are with your child, with you, or both."},
        {"q": "Will my insurance cover it?",
         "a": "US plans usually won't pay for sessions with NikMind. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "We'll change the therapist at no cost. If you're unhappy with a session and ask for a refund, it is processed within 72 hours."},
    ],
    "cta": {"eb": "From Atlanta", "h2": "A free 20-minute conversation",
            "p": "Tell us whether you're worried about yourself or your child. We suggest a therapist who has worked with the same thing, at a time that suits you."},
}

PAGES = [fa, en]
