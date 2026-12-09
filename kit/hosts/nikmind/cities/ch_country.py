from de_common import *

S = "صفحه کشور سوئیس"
fa_sections = (
    section("city", head(
        "سوئیس",
        "روانشناس ایرانی در سوئیس: درمان با بیمه هست، ولی از در مطب پزشک",
        "از زوریخ، ژنو، بازل یا هر شهر دیگری در سوئیس می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون دستور پزشک و در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + prose([
            "در سوئیس، از ۱۰ تیر ۱۴۰۱ (اول ژوئیه‌ی ۲۰۲۲)، بیمه‌ی پایه هزینه‌ی روان‌درمانی روانشناس‌ها را هم می‌پردازد؛ ولی فقط با دستور پزشک عمومی یا روانپزشک. "
            "هر دستور برای حداکثر ۱۵ جلسه است و بعد، با تبادل گزارش بین پزشک و درمانگر، تا ۱۵ جلسه‌ی دیگر. فرانشیز و سهم خودت هم جداگانه حساب می‌شود.",
            "برای خیلی از ایرانی‌ها قدم اول همین‌جا سخت است: باید پیش پزشکی که شاید هنوز ندارد برود و به زبانی که هنوز برایش راحت نیست، توضیح بدهد که حالش خوب نیست. "
            "جلسه‌ی فارسی با ما این قدم را لازم ندارد، و می‌تواند کنار درمان محلی هم ادامه پیدا کند.",
        ])
        + f'    {src([(CH_KVG, "BAG، اداره‌ی فدرال سلامت"), (CH_KVG15, "comparis")])}\n'
        + '    <p class="reveal" style="margin-top:1.25rem;font-size:.9rem;font-weight:700;color:var(--foreground)">صفحه‌ی شهر</p>\n'
        + '    <div class="city-others reveal" style="margin-top:.5rem"><a href="/cities/zurich/"><b>زوریخ</b></a></div>\n',
        comment="COUNTRY: SWITZERLAND")
    + section("country-rules", head(
        "چیزهایی که در همه‌ی سوئیس یکی است",
        "دانشگاه، هزینه، و خط‌های کمک",
        None)
        + cards([
            card("دانشجو و پژوهشگر ایرانی زیر ذره‌بین", [
                "از پاییز ۱۴۰۳ ETH زوریخ متقاضیان ارشد و دکترا از کشورهای تحت تحریم، از جمله ایران، را جداگانه بررسی امنیتی می‌کند و دانشگاه‌های سوئیس می‌خواهند معیارهایشان را یکی کنند. "
                "اگر در EPFL، دانشگاه برن یا هر دانشگاه دیگری کار یا درس می‌خوانی، احتمالاً این فضای بی‌اعتمادی را حس کرده‌ای."],
                n=1, sources=[(ZH_ETH, "swissinfo، دی ۱۴۰۴")]),
            ours_card("جلسه با نیک‌مایند از سوئیس", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند، برای همین بیمه‌ی سوئیس هزینه را نمی‌دهد؛ "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در سوئیس کم‌هزینه‌تر است، و اگر بیمه یا دانشگاه بخواهد، نامه و گواهی جلسه می‌نویسیم.",
                'برای پرداخت از سوئیس چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
                f"{S} · قواعد"),
        ])
        + crisis("اگر در خطری",
                 f"در سوئیس {num('144')} شماره‌ی آمبولانس و {num('112')} شماره‌ی اضطراری اروپایی است. Die Dargebotene Hand با {num('143')} و Pro Juventute برای نوجوان‌ها با {num('147')} شبانه‌روز جواب می‌دهند.")
        + f'    {src([(ZH_143, "Kanton Zürich، شماره‌های ضروری"), (ZH_144, "Kanton Zürich، اورژانس")])}\n'
        + reading("برای خواندن", [
            ("/blog/online-therapy-session-how-it-works/", "مشاوره آنلاین برای ایرانیان خارج از کشور: جلسه دقیقاً چطور برگزار می‌شود؟"),
            ("/blog/stress-learning-german/", "فشار یادگیری زبان آلمانی: وقتی در زبان تازه حس می‌کنی دوباره بچه شده‌ای"),
            ("/blog/online-therapy-session-how-it-works/", "مشاوره آنلاین برای ایرانیان خارج از کشور: جلسه دقیقاً چطور برگزار می‌شود؟"),
        ])
        + others("کشورهای نزدیک", [("/countries/germany/", "آلمان"), ("/countries/austria/", "اتریش"), ("/countries/france/", "فرانسه"), ("/countries/italy/", "ایتالیا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "mohammad-ghazanfari", "zahra-rezazadeh", "sadaf-mafhoom", "aliakbar-askari"]

fa = {
    "path": "countries/switzerland/index.html",
    "description": "روانشناس ایرانی در سوئیس: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون دستور پزشک، از زوریخ تا ژنو. بیمه‌ی پایه و Anordnungsmodell، فشار بر دانشجوهای ایرانی، خط ۱۴۳ و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای سوئیس",
    "tagline": "بدون دستور پزشک، به زبان خودت.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روانشناس‌های بالینی، روان‌درمانگر، روانشناس سلامت و زوج‌درمانگر. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه‌ی انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [1, 2, 3],
    "faq_h2": "پرسش‌های ایرانی‌های سوئیس",
    "faqs": [
        {"q": "از سوئیس چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم."},
        {"q": "برای جلسه با شما دستور پزشک لازم است؟",
         "a": "نه. دستور پزشک فقط برای این است که بیمه‌ی پایه هزینه‌ی روانشناس محلی را بدهد."},
        {"q": "هزینه را چطور از سوئیس پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت ارزی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "جلسه به فرانسوی یا آلمانی هم ممکن است؟",
         "a": "جلسه‌ها به فارسی است و چند درمانگر ما جلسه‌ی انگلیسی هم دارند: دکتر میثم نیک‌دانش، دکتر زهرا رضازاده و دکتر محمد غضنفری."},
    ],
    "cta": {"eb": "از سوئیس", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده."},
}

# ---------------------------------------------------------------- English
E = "Country page Switzerland (EN)"
en_sections = (
    section("city", head(
        "Switzerland",
        "Farsi-speaking therapists in Switzerland, without a doctor's order",
        "From Zurich, Geneva, Basel or anywhere else in Switzerland, you can book 45-minute online sessions with NikMind in Farsi or English, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "Since July 2022, Swiss basic insurance pays for psychological psychotherapy, but only when a GP or psychiatrist orders it: up to 15 sessions per order, then up to 15 more after the doctor and therapist confer. "
            "Your deductible and co-pay still apply.",
            "That first step, finding a doctor and explaining in a second or third language that you're not okay, is often the hardest. Sessions with us don't need it, and they can run alongside local care.",
        ])
        + f'    {src([(CH_KVG, "Federal Office of Public Health"), (CH_KVG15, "comparis")])}\n'
        + '    <p class="reveal" style="margin-top:1.25rem;font-size:.9rem;font-weight:700;color:var(--foreground)">City page</p>\n'
        + '    <div class="city-others reveal" style="margin-top:.5rem"><a href="/en/cities/zurich/"><b>Zurich</b></a></div>\n',
        comment="COUNTRY: SWITZERLAND")
    + section("country-rules", head(
        "The same everywhere in Switzerland",
        "Universities, costs and help lines",
        None)
        + cards([
            card("Iranian students under scrutiny", [
                "Since autumn 2024 ETH Zurich has run extra security checks on master's and PhD applicants from sanctioned countries, Iran included, and Swiss universities are working on shared criteria. "
                "Whether you're at ETH, EPFL or elsewhere, you may have felt that background distrust."],
                n=1, lang="en", sources=[(ZH_ETH, "swissinfo, Jan 2026")]),
            ours_card("Therapy with NikMind from Switzerland", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Swiss insurers won't pay; "
                "a session usually costs less than an uncovered private session in Switzerland, though, and we can write letters and session certificates if asked.",
                'There are several ways to pay from Switzerland; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"In Switzerland, {num('144')} is the ambulance and {num('112')} the European emergency number. Die Dargebotene Hand ({num('143')}) and Pro Juventute for young people ({num('147')}) answer 24/7.")
        + f'    {src([(ZH_143, "Canton of Zurich: emergency numbers"), (ZH_144, "Canton of Zurich: emergencies")])}\n'
        + reading("More to read", [
            ("/en/blog/online-therapy-session-how-it-works/", "Therapy in Farsi Online: How a Session Actually Works"),
            ("/en/blog/stress-learning-german/", "Stress Learning German? Why It Wears You Out and How to Keep Going"),
        ], lang="en")
        + others("Nearby countries", [("/en/countries/germany/", "Germany"), ("/en/countries/austria/", "Austria"), ("/en/countries/france/", "France"), ("/en/countries/italy/", "Italy"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/switzerland/index.html",
    "description": "Farsi-speaking therapists for Iranians in Switzerland: 45-minute online sessions in Farsi or English, no doctor's order needed, from Zurich to Geneva. Basic insurance rules, pressure on Iranian students, line 143 and a free first conversation.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Switzerland",
    "tagline": "No doctor's order, in your own language.",
    "subtitle": "Video sessions of 45 minutes. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "Clinical psychologists, a psychotherapist, a health psychologist and a couples therapist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [1, 2, 3],
    "faq_h2": "Questions from Iranians in Switzerland",
    "faqs": [
        {"q": "What time are sessions from Switzerland?",
         "a": "Whenever suits you. When you book, we set the session in your local time."},
        {"q": "Do I need a doctor's order?",
         "a": "No. A doctor's order is only needed for Swiss basic insurance to pay a local therapist."},
        {"q": "How do I pay from Switzerland?",
         "a": "There are several ways: foreign currency, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
    ],
    "cta": {"eb": "From Switzerland", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
