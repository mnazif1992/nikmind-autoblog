from us_common import *

S = "صفحه شهر اورنج کانتی"
fa_sections = (
    section("city", head(
        "اورنج کانتی و ارواین · کالیفرنیا",
        "روانشناس ایرانی در اورنج کانتی: برای خودت، برای نوجوانت، برای دوتایی‌تان",
        "اگر در ارواین، لاگونا نیگل یا جای دیگری از اورنج کانتی دنبال روانشناس ایرانی هستی، نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد؛ "
        "بدون ارجاع، در هر ساعتی که برایت راحت است، و برای بزرگسال، نوجوان یا زوج.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("ارواین در عدد", [
                "طبق برآورد پنج‌ساله‌ی سرشماری آمریکا (۲۰۱۹ تا ۲۰۲۳)، حدود ۳۷ هزار نفر با تبار ایرانی در اورنج کانتی زندگی می‌کنند. "
                "بیشترشان در ارواین‌اند: ۱۱٬۲۳۰ نفر، نزدیک ۳٫۶ درصد جمعیت شهر. در لاگونا نیگل این سهم به حدود ۵ درصد می‌رسد.",
                "اورنج کانتی با لس‌آنجلس فرق دارد. خانه‌ها بزرگ‌تر و فاصله‌ها بیشتر است و زندگی خیلی از خانواده‌ها دور مدرسه و کلاس و برنامه‌ی بچه‌ها می‌چرخد. "
                "همین شکل زندگی، فشارهای خودش را دارد؛ فشارهایی که معمولاً پشت ظاهر مرتب خانه پنهان می‌ماند."],
                icon="i-users", sources=[(OC_POP, "Neilsberg، از ACS ۲۰۱۹–۲۰۲۳")]),
        ])
        + clock_block("America/Los_Angeles", "ارواین"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-family", head(
        "در خانه‌های اورنج کانتی",
        "چهار موقعیت آشنا در خانواده‌های ایرانی اینجا",
        "این‌ها را یک روان‌درمانگر در خانواده‌هایی می‌بیند که زندگی‌شان دور بچه‌ها و آینده‌ی آن‌ها ساخته شده. برای هر کدام درمانگری داریم که با همان موضوع کار کرده.")
        + topics([
            topic("i-graduation", "tone-mint", "نوجوانی که باید «بهترین» باشد",
                  "وقتی نمره، کلاس اضافه و پذیرش دانشگاه موضوع اصلی خانه می‌شود، بعضی نوجوان‌ها بی‌صدا فرسوده می‌شوند: بی‌خوابی، کناره‌گیری، یا عصبانیتی که دلیلش معلوم نیست. "
                  "درمانگرهای نوجوان ما با خود نوجوان کار می‌کنند و جداگانه با پدر و مادر.",
                  f"{S} · نوجوان", "کودک و نوجوان",
                  read=("/blog/iranian-american-parents-and-kids/", "بخوان: شکاف نسلی والدین ایرانی و فرزندان آمریکایی")),
            topic("i-user", "tone-peach", "پدر یا مادری که کارش را کنار گذاشت",
                  "در خیلی از خانواده‌های مهاجر، یکی حرفه‌اش را نگه داشته و دیگری خانه و بچه‌ها را. سال‌ها بعد، وقتی بچه‌ها بزرگ‌تر می‌شوند، سؤال «من کی هستم؟» برمی‌گردد؛ گاهی با دلخوری از همسر.",
                  f"{S} · هویت", "درمان فردی"),
            topic("i-users", "tone-sand", "سه نسل، چند خیابان فاصله",
                  "وقتی پدربزرگ و مادربزرگ نزدیک‌اند، کمک زیاد است و دخالت هم. مشاوره‌ی خانواده کمک می‌کند مرزها بدون قهر و دلخوری کشیده شود.",
                  f"{S} · سه نسل", "درمان فردی",
                  read=("/blog/persian-family-counseling-irvine/", "بخوان: مشاوره خانواده ایرانی در اورنج کانتی")),
            topic("i-heart-handshake", "tone-coral", "ازدواج با کسی که فارسی بلد نیست",
                  "عشق دو فرهنگی قشنگ است، تا وقتی پای تعطیلات، تربیت بچه و توقع خانواده‌ها وسط می‌آید. زوج‌درمانی جایی است که هر دو نفر حرفشان شنیده شود، به هر زبانی.",
                  f"{S} · زوج دو فرهنگی", "زوج‌درمانی",
                  read=("/blog/marrying-a-non-iranian/", "بخوان: ازدواج با غیرایرانی در آمریکا")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "اگر نمی‌دانی از کجا شروع کنی",
        "یک شماره‌ی محلی، و یک جلسه‌ی فارسی",
        None)
        + cards([
            card("OC Links: خط راهنمای سلامت روان شهرستان", [
                f"خط OC Links شبانه‌روزی است و به خدمات سلامت روان شهرستان اورنج وصلت می‌کند: {num('(855) 625-4657')}. هر کسی می‌تواند زنگ بزند. "
                "طبق بروشور خود OC Links، راهنماهایش به فارسی هم حرف می‌زنند؛ فهرست خدمات شهرستان هم نسخه‌ی فارسی دارد."],
                icon="i-phone", sources=[(OC_LINKS, "OC Health Care Agency"), (OC_LINKS_LANG, "بروشور OC Links"), (OC_FARSI, "فهرست فارسی خدمات")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی آمریکا هزینه را نمی‌دهد، "
                "ولی هزینه‌ی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کمتر است. برای نوجوان، زوج و خانواده هم جلسه داریم و اگر با درمانگرت جور نشدی، عوضش می‌کنیم."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر کسی همین حالا در خطر است",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. "
                 f"خط ملی بحران و خودکشی آمریکا ({num('988')}) شبانه‌روز با تماس یا پیامک جواب می‌دهد و در تماس تلفنی مترجم فارسی دارد. اگر نگران نوجوانت هستی هم می‌توانی به همین شماره زنگ بزنی.")
        + f'    {src([(L988, "988 Lifeline، زبان‌ها")])}\n'
        + reading("برای خواندن", [
            ("/blog/persian-family-counseling-irvine/", "مشاوره خانواده ایرانی در اورنج کانتی: وقتی سه نسل کنار هم زندگی می‌کنند"),
            ("/blog/iranian-american-parents-and-kids/", "شکاف نسلی والدین ایرانی و فرزندان آمریکایی: پلی بین دو دنیا"),
            ("/blog/marrying-a-non-iranian/", "ازدواج با غیرایرانی در آمریکا: عشق میان دو فرهنگ و حرف‌هایی که باید زده شود"),
        ])
        + us_others("orange-county"))
)

PICK = ["meysam-nikdanesh", "zahra-rezazadeh", "fatemeh-abazari", "mohammadreza-daroonparvar", "mohammadhossein-farvardin", "atefeh-mohammadi"]

fa = {
    "path": "cities/orange-county/index.html",
    "description": "روانشناس ایرانی در اورنج کانتی و ارواین: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی برای بزرگسال، نوجوان و زوج، بدون ارجاع و در هر ساعتی که راحتی. مشاوره‌ی خانواده و زوج دو فرهنگی. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از اورنج کانتی",
    "tagline": "خانه‌ای که از بیرون مرتب است هم گاهی جای حرف‌زدن لازم دارد.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است، برای خودت، نوجوانت یا دوتایی‌تان. اگر نمی‌دانی از کجا شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "از درمانگر نوجوان تا زوج‌درمانگر",
                   "p": "درمانگرهای کودک و نوجوان، مشاور خانواده، و درمانگری که با زوج‌ها کار می‌کند. دکتر میثم نیک‌دانش و دکتر زهرا رضازاده جلسه‌ی انگلیسی هم دارند. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 2, 3],
    "faq_h2": "پرسش‌های رایج خانواده‌های اورنج کانتی",
    "faqs": [
        {"q": "از اورنج کانتی چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت اورنج کانتی هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "برای نوجوانم وقت می‌خواهم؛ خودش هم باید راضی باشد؟",
         "a": "بهتر است راضی باشد، ولی لازم نیست از روز اول. معمولاً درمانگر اول با پدر و مادر حرف می‌زند و بعد با خود نوجوان. اگر نوجوانت انگلیسی را راحت‌تر حرف می‌زند، موقع رزرو بگو."},
        {"q": "جلسه‌ی خانوادگی با پدربزرگ و مادربزرگ هم ممکن است؟",
         "a": "بله. جلسه‌ی مشترک آنلاین است؛ می‌توانید کنار هم جلوی یک صفحه بنشینید یا هر کدام از خانه‌ی خودتان وصل شوید."},
        {"q": "بیمه هزینه‌ی جلسه را می‌دهد؟",
         "a": "بیمه‌های آمریکا معمولاً هزینه‌ی جلسه با نیک‌مایند را نمی‌دهند. اگر بیمه یا کارفرما مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "دانشجو هستم؛ تخفیف دارید؟",
         "a": "بله، برای دانشجوها تخفیف داریم. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
    ],
    "cta": {"eb": "از اورنج کانتی", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو نگرانی‌ات بیشتر درباره‌ی خودت است، بچه‌ات یا رابطه‌تان. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "City page Orange County (EN)"
en_sections = (
    section("city", head(
        "Orange County · California",
        "A therapist who knows Persian families, for Irvine and the rest of OC",
        "If you grew up in an Iranian home in Irvine, or you're raising kids in one now, NikMind offers 45-minute online sessions with therapists who know that world from the inside. "
        "Sessions are in Farsi, or in English with some of our therapists, with no referral and at a time that suits you.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("Irvine by the numbers", [
                f"Census estimates for 2019–2023 put about {num('37,000')} people of Iranian ancestry in Orange County, with the biggest group in Irvine: "
                f"{num('11,230')} people, around 3.6% of the city. In Laguna Niguel the share is close to 5%."],
                n=1, lang="en", sources=[(OC_POP, "Neilsberg, from ACS 2019–2023")]),
            card("Raised here, still carrying the report card", [
                "Plenty of Iranian-American kids in OC grew up with a short list of careers that counted. Some made it onto the list and still feel empty; some didn't and carry the sense of having let everyone down. "
                "Either way, it's hard to unpack that with a therapist who doesn't know what \"aberoo\" means, and hard to unpack it with one your parents know."],
                n=2, lang="en"),
        ])
        + clock_block("America/Los_Angeles", "Irvine", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-family", head(
        "Families in OC",
        "Who usually books from here",
        "These are situations a therapist sees often in Iranian-American families. We have therapists who work with each of them.")
        + topics([
            topic("i-heart-handshake", "tone-coral", "Couples from two cultures",
                  "Holidays, how to raise the kids, how involved the in-laws should be. In a cross-cultural marriage these questions arrive with two sets of family expectations. Sessions can run in English so both of you are heard.",
                  f"{E} · cross-cultural couples", "Couples Therapy",
                  read=("/en/blog/marrying-a-non-iranian/", "Read: Marrying a non-Iranian partner in the US"), lang="en"),
            topic("i-graduation", "tone-mint", "A teenager under pressure",
                  "Grades, extra classes and college applications can wear a teen down quietly: poor sleep, withdrawal, anger nobody can explain. Our teen therapists see the teen alone and the parents separately.",
                  f"{E} · teens", "Child & Adolescent",
                  read=("/en/blog/iranian-american-parents-and-kids/", "Read: Iranian-American parents and kids"), lang="en"),
            topic("i-users", "tone-sand", "Three generations, a few streets apart",
                  "Grandparents nearby mean more help and more opinions. Family sessions help set boundaries without a falling-out.",
                  f"{E} · family", "Individual Therapy",
                  read=("/en/blog/persian-family-counseling-irvine/", "Read: Persian family counseling in Irvine"), lang="en"),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "Options in Orange County",
        "A local line, and a session in your language",
        None)
        + cards([
            card("OC Links", [
                f"Orange County's OC Links line connects anyone to the county's mental health services, around the clock: {num('(855) 625-4657')}. "
                "According to its own brochure, its navigators speak Farsi as well as English, Spanish and Vietnamese, which helps if you're calling on behalf of a parent."],
                icon="i-phone", lang="en", sources=[(OC_LINKS, "OC Health Care Agency"), (OC_LINKS_LANG, "OC Links brochure")]),
            ours_card("Online sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. US insurance won't pay, "
                "but a session usually costs less than an uncovered private session in the US. Dr. Meysam Nikdanesh and Dr. Zahra Rezazadeh also see clients in English."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If someone is in danger right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. "
                 f"The 988 Suicide & Crisis Lifeline answers 24/7 by call or text, including if you're worried about your teen, and phone callers can ask for a Farsi interpreter.")
        + f'    {src([(L988, "988 Lifeline: languages")])}\n'
        + us_others("orange-county", "en"))
)

en = {
    "path": "en/cities/orange-county/index.html",
    "description": "Farsi-speaking therapist for Iranian families in Orange County and Irvine: 45-minute online sessions in Farsi or English for adults, teens and couples. No referral, any time that suits you. First conversation free.",
    "h1_sub": "Online sessions in Farsi or English, from Orange County",
    "tagline": "A tidy house from the outside can still need somewhere to talk.",
    "subtitle": "Video sessions of 45 minutes, for you, your teen or both of you. If you're not sure where to start, the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "From teen therapists to couples work",
                   "p": "Child and teen therapists, a family counsellor and a couples therapist. Dr. Meysam Nikdanesh and Dr. Zahra Rezazadeh also see clients in English. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 2, 3],
    "faq_h2": "Common questions from Orange County",
    "faqs": [
        {"q": "What times can I book from Orange County?",
         "a": "Whenever suits you. When you book, we set the session in Orange County time, so you don't have to work out the time difference."},
        {"q": "I'm an adult and my parents don't know I'm looking for therapy. Will they find out?",
         "a": "No. What you say stays between you and your therapist, sessions are never recorded and we don't contact your family. The one exception is a serious risk to your life or someone else's."},
        {"q": "My partner isn't Iranian. Can we do couples sessions in English?",
         "a": "Yes. Tell us when you book and we'll suggest a therapist who works with couples in English."},
        {"q": "Will my insurance cover it?",
         "a": "US insurance plans usually won't pay for sessions with NikMind. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "Do you offer a student discount?",
         "a": "Yes, there is a student discount. Ask our team on WhatsApp for the details."},
    ],
    "cta": {"eb": "From Orange County", "h2": "A free 20-minute conversation",
            "p": "Tell us whether you're worried about yourself, your teen or your relationship. We suggest a therapist who has worked with the same thing, at a time that suits you."},
}

PAGES = [fa, en]
