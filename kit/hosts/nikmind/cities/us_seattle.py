from us_common import *

S = "صفحه شهر سیاتل"
fa_sections = (
    section("city", head(
        "سیاتل · واشنگتن",
        "روانشناس ایرانی در سیاتل: برای ماه‌های ابری و دوستی‌هایی که دیر گرم می‌شود",
        "اگر در سیاتل، بلویو یا ردموند دنبال روانشناس ایرانی هستی، نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد؛ بدون ارجاع و در هر ساعتی که برایت راحت است. "
        "برای کسی که هفته‌ها فقط انگلیسی کاری حرف زده، همین گفت‌وگوی فارسی گاهی اولین قدم است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "سیاتل به‌طور میانگین ۲۲۶ روز ابری در سال دارد؛ در فهرستی که ردفین از داده‌های اداره‌ی ملی اقیانوسی و جوی آمریکا درآورده، "
            "بعد از انکوریج ابری‌ترین شهر بزرگ آمریکاست. برای کسی که با آفتاب ایران بزرگ شده، پاییز و زمستان اینجا فقط هوای بد نیست؛ روی خواب و حوصله هم می‌نشیند.",
            "اسم دوم سیاتل هم میان تازه‌واردها آشناست: «یخ سیاتل» (Seattle Freeze)؛ اینکه آدم‌ها مؤدب و خوش‌برخوردند ولی دوستی‌ها دیر گرم می‌شود. "
            "در نظرسنجی ۲۰۱۹ شرکت PEMCO، بیشتر ساکنان واشنگتن و اورگن گفتند پیدا کردن دوست تازه اولویتشان نیست. "
            "جمع ایرانی هم اینجا کوچک‌تر از کالیفرنیاست: طبق گزارش دانشگاه چپمن از داده‌های ۲۰۲۴، حدود ۱۵ هزار نفر با تبار ایرانی در کل ایالت واشنگتن زندگی می‌کنند.",
            "این‌ها کنار هم ترکیب سختی می‌سازند. زمستان آدم را به خانه می‌فرستد و شهر کسی را دنبالش نمی‌فرستد. "
            "تنهایی در این حالت کمتر به شکل «تنهام» دیده می‌شود؛ بیشتر به شکل خستگی، بی‌حوصلگی و آخر هفته‌هایی که پشت لپ‌تاپ تمام می‌شود.",
        ])
        + f'    {src([(SEA_CLOUD, "Redfin، از داده‌های NOAA"), (SEA_FREEZE, "Seattle Freeze"), (PEMCO, "PEMCO، ۲۰۱۹"), (CHAPMAN, "Chapman University، ۲۰۲۶")])}\n'
        + clock_block("America/Los_Angeles", "سیاتل"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-winter", head(
        "پاییز و زمستان سیاتل",
        "اگر هر سال از آبان حالت پایین می‌آید",
        None)
        + cards([
            card("الگو را جدی بگیر", [
                "اگر چند سال پشت هم از آبان تا اسفند خواب و انرژی و حوصله‌ات افت می‌کند و بهار برمی‌گردد، این الگو اسم دارد: افسردگی فصلی. "
                "درمان گفت‌وگومحور کمک می‌کند و درباره‌ی راه‌هایی مثل نوردرمانی هم می‌شود با پزشکت حرف زد. "
                '<a href="/blog/seasonal-depression-seattle/">بخوان: افسردگی فصلی در سیاتل</a>'],
                n=1, tone="tone-powder"),
            card("کار، وقتی ارزیابی تمام نمی‌شود", [
                "در شرکت‌های بزرگ فناوری، ارزیابی‌های دوره‌ای و موج‌های تعدیل کار را به امتحانی بی‌پایان تبدیل می‌کند؛ مخصوصاً وقتی اقامتت به همین کار بسته است. "
                '<a href="/blog/tech-layoff-visa-stress/">بخوان: استرس اخراج و ویزای کاری در آمریکا</a>'],
                n=2, tone="tone-sand"),
            card("آدم‌هایت را پیدا کن، آرام", [
                "یخ سیاتل با یک مهمانی آب نمی‌شود. از روان‌درمانگر انتظار نداشته باش برایت دوست پیدا کند، ولی می‌تواند کمکت کند بفهمی چرا بعد از هر تلاش ناامید عقب می‌کشی. "
                '<a href="/blog/loneliness-after-immigration/">بخوان: تنهایی بعد از مهاجرت</a>'],
                n=3, tone="tone-mint"),
        ])
        + inline_cta("زمستان امسال را تنها شروع نکن",
                     "یک جلسه‌ی آنلاین به فارسی، از خانه‌ی خودت، در ساعتی که با کارت جور است.",
                     f"{S} · زمستان", "سلام، از سیاتل پیام می‌دهم و درباره‌ی جلسه سؤال دارم."),
        cls="section bg-fade-down")
    + section("city-help", head(
        "شماره‌های سیاتل",
        "خط بحران شهرستان کینگ، و جلسه‌ی فارسی",
        None)
        + cards([
            card("خط ۲۴ ساعته‌ی Crisis Connections", [
                f"خط بحران شهرستان کینگ شبانه‌روزی است: {num('(866) 427-4747')} یا {num('(206) 461-3222')}. مترجم فوری به بیش از ۱۵۵ زبان دارد و می‌تواند تیم سیار بحران بفرستد."],
                icon="i-phone", sources=[(CRISIS_CONN, "Crisis Connections"), (KC_CRISIS, "King County")]),
            card("خط همدلی واشنگتن", [
                f"اگر در بحران نیستی و فقط می‌خواهی با کسی حرف بزنی که خودش تجربه‌ی مشکل روانی داشته، Washington Warm Line هست: {num('(877) 500-9276')}."],
                icon="i-heart", sources=[(WA_WARM, "UW Bothell، فهرست خط‌ها")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی آمریکا هزینه را نمی‌دهد، "
                "ولی هزینه‌ی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کمتر است. اگر با درمانگرت جور نشدی، عوضش می‌کنیم."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. با {num('988')} زنگ بزن یا پیامک بده و در تماس تلفنی مترجم فارسی بخواه؛ "
                 f"Crisis Connections هم همیشه جواب می‌دهد: {num('(866) 427-4747')}.")
        + f'    {src([(L988, "988 Lifeline، زبان‌ها"), (CRISIS_CONN, "Crisis Connections")])}\n'
        + reading("برای خواندن", [
            ("/blog/seasonal-depression-seattle/", "افسردگی فصلی در سیاتل: وقتی آسمان ماه‌ها خاکستری می‌ماند"),
            ("/blog/loneliness-after-immigration/", "تنهایی بعد از مهاجرت: چرا سراغت می‌آید و چه کمکی می‌کند"),
            ("/blog/regret-immigration-usa/", "پشیمانی از مهاجرت به آمریکا: وقتی رؤیا با واقعیت فرق دارد"),
        ])
        + us_others("seattle"))
)

PICK = ["meysam-nikdanesh", "saeedeh-izadi", "nazanin-mirzakhani", "farimah-farhangi", "ali-nazemzadeh", "zahra-asl-soleimani"]

fa = {
    "path": "cities/seattle/index.html",
    "description": "روانشناس ایرانی در سیاتل و بلویو: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و در هر ساعتی که راحتی. برای افسردگی فصلی، تنهایی و فشار کار. خط بحران محلی. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از سیاتل",
    "tagline": "آسمان سیاتل دست ما نیست؛ حرف‌زدن درباره‌ی اثرش هست.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. اگر نمی‌دانی با کدام درمانگر شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "درمانگرهایی برای خلق پایین، تنهایی و فرسودگی",
                   "p": "روان‌درمانگرهایی که با افسردگی، تنهایی بعد از مهاجرت و فشار کار سروکار دارند، از رویکردهای شناختی تا تحلیلی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 2, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از سیاتل",
    "faqs": [
        {"q": "از سیاتل چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت سیاتل هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "فکر می‌کنم افسردگی فصلی دارم؛ جلسه‌ی آنلاین کمک می‌کند؟",
         "a": "جلسه کمک می‌کند الگو را بشناسی و برای ماه‌های سخت برنامه داشته باشی. اگر علائم شدید است، روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد، چون نسخه در آمریکا را باید پزشک دارای مجوز آمریکا بنویسد."},
        {"q": "بیمه‌ی شرکتم هزینه را می‌دهد؟",
         "a": "بیمه‌های آمریکا معمولاً هزینه‌ی جلسه با نیک‌مایند را نمی‌دهند. اگر بیمه یا کارفرمایت مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "زوج‌درمانی هم دارید؟",
         "a": "بله. جلسه‌ی مشترک آنلاین است؛ می‌توانید کنار هم یا هر کدام از جای خودتان وصل شوید."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از سیاتل", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "در گفت‌وگوی رایگان اول بگو این ماه‌ها چه حالی داری. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "City page Seattle (EN)"
en_sections = (
    section("city", head(
        "Seattle · Washington",
        "A Farsi-speaking therapist for Seattle's long grey season",
        "If you live in Seattle, Bellevue or Redmond and want a therapist who understands where you come from, NikMind offers 45-minute online sessions in Farsi, "
        "with no referral and at a time that suits you. Dr. Meysam Nikdanesh also sees clients in English.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("226 cloudy days", [
                "Redfin's ranking, built on NOAA data, puts Seattle second only to Anchorage among large US cities, with an average of 226 cloudy days a year. "
                "If you grew up with Iran's sun, the stretch from November to March can quietly flatten your sleep and your mood."],
                icon="i-moon", lang="en", sources=[(SEA_CLOUD, "Redfin, from NOAA data")]),
            card("The Seattle Freeze, from the inside", [
                "Newcomers describe people here as friendly but hard to get close to. In PEMCO's 2019 poll, most Washington and Oregon residents said making new friends wasn't a priority. "
                "Chapman University counts about 15,000 people of Iranian ancestry in the whole state, so you may well be the only Iranian on your team."],
                icon="i-users", lang="en", sources=[(SEA_FREEZE, "Seattle Freeze"), (PEMCO, "PEMCO, 2019"), (CHAPMAN, "Chapman University, 2026")]),
        ])
        + clock_block("America/Los_Angeles", "Seattle", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Seattle",
        "King County's crisis line, and a session in Farsi",
        None)
        + cards([
            card("Crisis Connections, 24/7", [
                f"King County's crisis line: {num('(866) 427-4747')} or {num('(206) 461-3222')}. It offers immediate interpretation in more than 155 languages and can send a mobile crisis team."],
                icon="i-phone", lang="en", sources=[(CRISIS_CONN, "Crisis Connections"), (KC_CRISIS, "King County")]),
            card("Washington Warm Line", [
                f"Not in crisis, just need to talk to someone who has lived with mental health struggles themselves? Washington's peer-run Warm Line is on {num('(877) 500-9276')}."],
                icon="i-heart", lang="en", sources=[(WA_WARM, "UW Bothell: crisis lines")]),
            ours_card("Online sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. US insurance won't pay, "
                "but a session usually costs less than an uncovered private session in the US."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-moon", "tone-powder", "Low every winter",
                  "If your energy drops every November and comes back in spring, that pattern has a name. Therapy helps, and it's worth asking your doctor about options like light therapy.",
                  f"{E} · winter", "Individual Therapy",
                  read=("/en/blog/seasonal-depression-seattle/", "Read: Seasonal depression in Seattle"), lang="en"),
            topic("i-briefcase", "tone-sand", "Performance reviews that never end",
                  "Rolling reviews and layoff waves turn a job into an endless exam, especially when your visa depends on it.",
                  f"{E} · work", "Individual Therapy",
                  read=("/en/blog/tech-layoff-visa-stress/", "Read: H1B layoff stress"), lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. Call or text {num('988')}, and ask for a Farsi interpreter on the phone if you'd like one. "
                 f"Crisis Connections is always there on {num('(866) 427-4747')}.")
        + f'    {src([(L988, "988 Lifeline: languages"), (CRISIS_CONN, "Crisis Connections")])}\n'
        + us_others("seattle", "en"))
)

en = {
    "path": "en/cities/seattle/index.html",
    "description": "Farsi-speaking therapist for Iranians in Seattle and Bellevue: 45-minute online sessions, no referral, at a time that suits you. For winter low mood, loneliness and work stress. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Seattle",
    "tagline": "We can't fix Seattle's sky. We can help with what it does to you.",
    "subtitle": "Video sessions of 45 minutes with no referral. If you're not sure where to start, the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Therapists for low mood, loneliness and burnout",
                   "p": "Therapists who work with depression, loneliness after a move and work pressure, from cognitive to psychodynamic approaches. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 2, 4],
    "faq_h2": "Common questions from Seattle",
    "faqs": [
        {"q": "What times can I book from Seattle?",
         "a": "Whenever suits you. When you book, we set the session in Seattle time, so you don't have to work out the time difference."},
        {"q": "I think I have seasonal depression. Can online therapy help?",
         "a": "It can help you recognise the pattern and plan for the hard months. If symptoms are severe, our psychiatrist can assess you and write an English report for your doctor, since prescriptions in the US must come from a US-licensed prescriber."},
        {"q": "Will my work insurance cover it?",
         "a": "US insurance plans usually won't pay for sessions with NikMind. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English. Mention it when you book."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it is processed within 72 hours."},
    ],
    "cta": {"eb": "From Seattle", "h2": "A free 20-minute conversation",
            "p": "Tell us how these months have been. We suggest a therapist who has worked with the same thing, at a time that suits you."},
}

PAGES = [fa, en]
