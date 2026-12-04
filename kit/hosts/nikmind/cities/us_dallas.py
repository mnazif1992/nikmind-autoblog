from us_common import *

S = "صفحه شهر دالاس"
fa_sections = (
    section("city", head(
        "دالاس، فورت‌ورث و پلانو · تگزاس",
        "روانشناس ایرانی در دالاس: برای مهاجرتِ دوم، این بار از کالیفرنیا",
        "اگر در دالاس، پلانو، فریسکو یا هر جای شمال تگزاس زندگی می‌کنی و می‌خواهی با روانشناس به فارسی حرف بزنی، نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای دارد. "
        "ارجاع پزشک لازم نیست و وقت جلسه را هر ساعتی که برایت راحت باشد می‌گذاریم.",
        eyebrow_icon="i-map-pin")
        + prose([
            "در سرشماری ۲۰۰۰ حدود ۶ هزار نفر با تبار ایرانی در منطقه‌ی دالاس و فورت‌ورث زندگی می‌کردند؛ حالا این عدد را حدود ۳۰ هزار نفر برآورد می‌کنند. "
            "بیشترشان در حومه‌های شمالی‌اند: پلانو، فریسکو، الن و مک‌کینی. جامعه‌ای که در بیست سال پنج برابر شده، یعنی خیلی‌ها تازه رسیده‌اند؛ "
            "و خیلی از این تازه‌رسیده‌ها از ایران نیامده‌اند، از ایالت دیگری آمده‌اند.",
        ])
        + f'    {src([(DFW_DEMO, "Wikipedia، جمعیت دالاس و فورت‌ورث")])}\n'
        + cards([
            card("مهاجرتی که حق نداری از آن گله کنی", [
                "طبق گزارش انجمن مشاوران املاک تگزاس از داده‌های سرشماری آمریکا، در ۲۰۲۴ حدود ۷۷ هزار نفر از کالیفرنیا به تگزاس آمدند؛ کالیفرنیا بزرگ‌ترین مبدأ تازه‌واردهای تگزاس بود.",
                "دلیلش معمولاً روشن است: خانه‌ی ارزان‌تر، کار بهتر، مالیات کمتر. ولی جابه‌جایی دوم چیزی را می‌برد که در حساب‌وکتاب نمی‌آید: "
                "خاله‌ای که یکشنبه‌ها سر می‌زد، دوستی که بچه‌ها با هم بزرگ شدند، مغازه‌ای که نان سنگک داشت. "
                "چون این بار خودت انتخاب کرده‌ای، غمش را جدی نمی‌گیری. به خودت می‌گویی ناشکری است. همین نادیده‌گرفتن، دلتنگی را به بی‌حوصلگی و دعوای خانگی تبدیل می‌کند."],
                n=1, sources=[(TX_RELOC, "Texas REALTORS، از داده‌های Census")]),
            card("خانه‌ی بزرگ، خیابانی که کسی در آن راه نمی‌رود", [
                "در حومه‌های شمال دالاس، زندگی با ماشین می‌گذرد. برای کسی که هر روز سر کار می‌رود این مسئله‌ای نیست؛ "
                "برای همسری که هنوز گواهی‌نامه‌ی تگزاس نگرفته، یا مادری که برای نگه‌داشتن نوه آمده، خانه می‌تواند جزیره شود. "
                "تنهایی‌ای که بیرون دیده نمی‌شود، چون همه‌چیز در ظاهر مرتب است: حیاط، مدرسه‌ی خوب، دو ماشین در پارکینگ. "
                '<a href="/blog/loneliness-after-immigration/">بخوان: تنهایی بعد از مهاجرت</a>'],
                n=2),
        ])
        + clock_block("America/Chicago", "دالاس"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "شهرستانت را بشناس",
        "دالاس یک شماره دارد، پلانو و فریسکو یک شماره‌ی دیگر",
        "در تگزاس هر شهرستان مرجع سلامت روان خودش را دارد و پلانو و فریسکو بیشترشان در شهرستان کالین‌اند، نه دالاس. هر دو خط شبانه‌روزی‌اند.")
        + cards([
            card("شهرستان دالاس", [
                f"خط بحران North Texas Behavioral Health Authority برای شهرستان دالاس و چند شهرستان اطراف: {num('866-260-8000')}. "
                "تیم سیار بحران هم از همین شماره فرستاده می‌شود."],
                icon="i-phone", sources=[(TX_CRISIS, "Texas HHS، خط‌های بحران")]),
            card("شهرستان کالین: پلانو، فریسکو، الن، مک‌کینی", [
                f"خط بحران LifePath Systems، مرجع سلامت روان شهرستان کالین: {num('877-422-5939')}."],
                icon="i-phone", sources=[(TX_CRISIS, "Texas HHS، خط‌های بحران")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند، از هر جای شمال تگزاس", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی آمریکا هزینه را نمی‌دهد، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کم‌هزینه‌تر است. اگر زوج‌درمانی می‌خواهی، هر دو نفر می‌توانید از یک صفحه یا دو جای مختلف وصل شوید."],
                f"{S} · راه‌ها"),
        ])
        + topics([
            topic("i-heart-handshake", "tone-coral", "وقتی کارِ یکی شما را به تگزاس آورد",
                  "یکی شغل تازه و همکار تازه دارد، دیگری از صفر شروع کرده. اگر حرفش زده نشود، «تو ما را آوردی اینجا» جمله‌ی ثابت هر دعوا می‌شود.",
                  f"{S} · زوج", "زوج‌درمانی"),
            topic("i-user", "tone-mint", "تنهایی پشت در خانه",
                  "برای پدر و مادری که به خاطر نوه‌ها آمده‌اند، یا همسری که هنوز رانندگی نمی‌کند. جلسه از همان خانه، به فارسی.",
                  f"{S} · تنهایی", "درمان فردی",
                  read=("/blog/homesickness-family-after-immigration/", "بخوان: دلتنگی خانواده بعد از مهاجرت")),
        ])
        + crisis("اگر همین حالا در خطری",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. با {num('988')} زنگ بزن یا پیامک بده؛ در تماس تلفنی می‌شود مترجم فارسی خواست. "
                 f"خط بحران شهرستان دالاس {num('866-260-8000')} و شهرستان کالین {num('877-422-5939')} است.")
        + f'    {src([(L988, "988 Lifeline، زبان‌ها"), (TX_CRISIS, "Texas HHS")])}\n'
        + reading("برای خواندن", [
            ("/blog/loneliness-after-immigration/", "تنهایی بعد از مهاجرت: چرا سراغت می‌آید و چه کمکی می‌کند"),
            ("/blog/raising-iranian-kids-in-texas/", "تربیت فرزند ایرانی در تگزاس: مدرسه، زبان فارسی و دوست‌های تازه"),
            ("/blog/regret-immigration-usa/", "پشیمانی از مهاجرت به آمریکا: وقتی رؤیا با واقعیت فرق دارد"),
        ])
        + us_others("dallas"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "aliakbar-askari", "zahra-asl-soleimani", "nazanin-mirzakhani", "fatemeh-abazari"]

fa = {
    "path": "cities/dallas/index.html",
    "description": "روانشناس ایرانی در دالاس، پلانو و فریسکو: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع، در هر ساعتی که راحتی. برای دلتنگی بعد از جابه‌جایی، تنهایی در حومه و رابطه. خط‌های بحران دالاس و کالین. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از دالاس و پلانو",
    "tagline": "جابه‌جایی دوم هم جابه‌جایی است.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع پزشک لازم ندارد. اگر نمی‌دانی از کجا شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر، برای فرد و زوج و خانواده",
                   "p": "زوج‌درمانگر برای رابطه‌ای که با جابه‌جایی به هم ریخته، روان‌درمانگر برای دلتنگی و تنهایی، و مشاور خانواده برای بچه‌ها و پدربزرگ و مادربزرگ‌ها. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 1, 4],
    "faq_h2": "پرسش‌های رایج از دالاس و حومه",
    "faqs": [
        {"q": "از دالاس چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت دالاس هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "مادرم انگلیسی بلد نیست و تازه آمده؛ می‌توانم برای او وقت بگیرم؟",
         "a": "بله. خودت رزرو کن و در جلسه‌ی اول، اگر لازم بود، کمک کن تماس تصویری وصل شود. بعد از آن جلسه فقط بین او و درمانگر است."},
        {"q": "من و همسرم در دو شیفت مختلف کار می‌کنیم؛ زوج‌درمانی جور می‌شود؟",
         "a": "بله. وقتی را پیدا می‌کنیم که هر دو بتوانید، حتی اگر هر کدام از جای جداگانه وصل شوید."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که در داروخانه‌ی آمریکا پیچیده شود باید از پزشک دارای مجوز آمریکا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از دالاس", "h2": "از یک گفت‌وگوی ۲۰ دقیقه‌ای و رایگان شروع کن",
            "p": "بگو چه چیزی بعد از آمدن به تگزاس سنگین شده: خودت، رابطه، یا کسی که با تو آمده. درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده."},
}

# ---------------------------------------------------------------- English
E = "City page Dallas (EN)"
en_sections = (
    section("city", head(
        "Dallas–Fort Worth · Texas",
        "A Farsi-speaking therapist in Dallas, Plano and Frisco",
        "From anywhere in North Texas you can see a Farsi-speaking therapist online: 45-minute sessions, no referral, at whatever time suits you. "
        "Three of our therapists, Dr. Meysam Nikdanesh among them, also see clients in English, which helps when one partner doesn't speak Farsi.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("The second move", [
                "Texas gained about 77,000 people from California in 2024, more than from any other state, according to Texas REALTORS' reading of Census data. "
                "Plenty of Iranian families made that move for a cheaper house or a better job. What doesn't show up in the spreadsheet is the network left behind: the aunt who dropped by, "
                "the friends your kids grew up with. Because you chose this move, it can feel wrong to grieve it. That grief usually turns up anyway, as irritability or fights at home."],
                n=1, lang="en", sources=[(TX_RELOC, "Texas REALTORS, from Census data")]),
            card("A growing, suburban community", [
                "Around 6,000 people of Iranian descent lived in Dallas–Fort Worth in 2000; the estimate now is about 30,000, mostly in the northern suburbs of Plano, Frisco, Allen and McKinney. "
                "Life there runs on cars, which is fine for whoever commutes and hard on a parent or spouse who doesn't drive yet."],
                n=2, lang="en", sources=[(DFW_DEMO, "Wikipedia: Demographics of DFW")]),
        ])
        + clock_block("America/Chicago", "Dallas", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Know your county",
        "Dallas County and Collin County have different crisis lines",
        "Most of Plano and Frisco is in Collin County, not Dallas County. Both lines answer 24/7.")
        + cards([
            card("Dallas County", [
                f"North Texas Behavioral Health Authority crisis line: {num('866-260-8000')}, also covering several neighbouring counties."],
                icon="i-phone", lang="en", sources=[(TX_CRISIS, "Texas HHS")]),
            card("Collin County (Plano, Frisco, Allen, McKinney)", [
                f"LifePath Systems crisis line: {num('877-422-5939')}."],
                icon="i-phone", lang="en", sources=[(TX_CRISIS, "Texas HHS")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. US insurance won't pay, but a session usually costs less "
                "than an uncovered private session in the US. Couples can join from the same screen or from two different places."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-heart-handshake", "tone-coral", "When one job brought you both here",
                  "One of you has a new role and new colleagues, the other started from zero. Left unspoken, \"you brought us here\" ends up in every argument.",
                  f"{E} · couples", "Couples Therapy", lang="en"),
            topic("i-heart", "tone-mint", "Booking for a parent",
                  "If your mother or father moved to be near the grandkids and is lonely, you can book for them and help with the first video call. After that, the session is theirs.",
                  f"{E} · parents", "Individual Therapy", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. Call or text {num('988')} any time; phone callers can ask for a Farsi interpreter. "
                 f"Dallas County: {num('866-260-8000')}. Collin County: {num('877-422-5939')}.")
        + f'    {src([(L988, "988 Lifeline: languages"), (TX_CRISIS, "Texas HHS")])}\n'
        + reading("More to read", [
            ("/en/blog/loneliness-after-immigration/", "Loneliness After Moving Abroad: Why It Happens and What Helps"),
            ("/en/blog/raising-iranian-kids-in-texas/", "Raising Iranian Kids in Texas: School, Farsi at Home and New Friends"),
        ], lang="en")
        + us_others("dallas", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/dallas/index.html",
    "description": "Farsi-speaking therapist for Iranians in Dallas, Plano and Frisco: 45-minute online sessions, no referral, at a time that suits you. Support after a move from California, loneliness in the suburbs and relationships. Dallas and Collin County crisis lines. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Dallas and Plano",
    "tagline": "A move within America is still a move.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. If you're not sure where to start, the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for individuals, couples and families",
                   "p": "A couples therapist for relationships shaken by a move, psychotherapists for loneliness and homesickness, and a family counsellor for kids and grandparents. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 1, 4],
    "faq_h2": "Common questions from Dallas–Fort Worth",
    "faqs": [
        {"q": "What times can I book from Dallas?",
         "a": "Whenever suits you. When you book, we set the session in Dallas time, so you don't have to work out the time difference."},
        {"q": "My partner isn't Iranian. Can we do couples sessions in English?",
         "a": "Yes. Tell us when you book and we'll suggest a therapist who works with couples in English."},
        {"q": "Can I book for my mother, who doesn't speak English?",
         "a": "Yes. Book for her and help connect the first video call if needed. After that, the sessions are between her and her therapist."},
        {"q": "Will my insurance cover it?",
         "a": "US plans usually won't pay for sessions with NikMind. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it is processed within 72 hours."},
    ],
    "cta": {"eb": "From Dallas", "h2": "Start with a free 20-minute conversation",
            "p": "Tell us what has got heavier since the move: you, your relationship, or someone who came with you. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
