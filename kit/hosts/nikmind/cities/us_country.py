from us_common import *

S = "صفحه کشور آمریکا"

STATES_FA = [
    ("کالیفرنیا", [("/cities/los-angeles/", "لس‌آنجلس"), ("/cities/orange-county/", "اورنج کانتی و ارواین"), ("/cities/san-diego/", "سن‌دیگو"), ("/cities/san-francisco/", "سان‌فرانسیسکو و سیلیکون‌ولی")]),
    ("تگزاس", [("/cities/houston/", "هیوستون"), ("/cities/dallas/", "دالاس و پلانو")]),
    ("شرق آمریکا", [("/cities/new-york/", "نیویورک و لانگ‌آیلند"), ("/cities/washington-dc/", "واشنگتن، مریلند و ویرجینیا"), ("/cities/boston/", "بوستون"), ("/cities/atlanta/", "آتلانتا")]),
    ("غرب میانه و شمال غرب", [("/cities/chicago/", "شیکاگو"), ("/cities/seattle/", "سیاتل")]),
]
STATES_EN = [
    ("California", [("/en/cities/los-angeles/", "Los Angeles"), ("/en/cities/orange-county/", "Orange County & Irvine"), ("/en/cities/san-diego/", "San Diego"), ("/en/cities/san-francisco/", "San Francisco & Silicon Valley")]),
    ("Texas", [("/en/cities/houston/", "Houston"), ("/en/cities/dallas/", "Dallas & Plano")]),
    ("East Coast & South", [("/en/cities/new-york/", "New York & Long Island"), ("/en/cities/washington-dc/", "Washington, Maryland & Virginia"), ("/en/cities/boston/", "Boston"), ("/en/cities/atlanta/", "Atlanta")]),
    ("Midwest & Northwest", [("/en/cities/chicago/", "Chicago"), ("/en/cities/seattle/", "Seattle")]),
]


def state_links(lang):
    out = ""
    for label, items in (STATES_FA if lang == "fa" else STATES_EN):
        a = "".join(f'<a href="{u}"><b>{t}</b></a>' for u, t in items)
        out += (f'    <p class="reveal" style="margin-top:1.25rem;font-size:.9rem;font-weight:700;color:var(--foreground)">{label}</p>\n'
                f'    <div class="city-others reveal" style="margin-top:.5rem">{a}</div>\n')
    return out


fa_sections = (
    section("city", head(
        "آمریکا",
        "روانشناس ایرانی در آمریکا: یک جامعه، دو نسل، دوازده شهر",
        "از هر جای آمریکا می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون بیمه و بدون ارجاع، در هر ساعتی که برایت راحت است. "
        "برای دوازده شهر صفحه‌ی جدا نوشته‌ایم، با خط‌های کمک همان شهر و چیزهایی که زندگی آنجا را سخت یا آسان می‌کند.",
        eyebrow_icon="i-globe")
        + prose([
            "طبق تحلیل مرکز پژوهشی پیو از داده‌های سرشماری، در ۲۰۲۴ حدود <b>۷۵۰ هزار</b> ایرانی‌آمریکایی در آمریکا زندگی می‌کردند. ۵۹ درصدشان مهاجرند و ۷۹ درصد مهاجرها تابعیت آمریکا را گرفته‌اند. "
            "نزدیک به نیمی در کالیفرنیا زندگی می‌کنند (حدود ۳۷۵ هزار نفر)؛ بعد تگزاس با ۵۵ هزار، نیویورک با ۴۰ هزار و ویرجینیا با ۳۰ هزار نفر.",
            "یک عدد این گزارش برای هر کسی که با خانواده‌ها کار می‌کند معنای خاصی دارد: میانه‌ی سنی مهاجرهای ایرانی ۵۴ سال است و میانه‌ی سنی ایرانی‌آمریکایی‌هایی که در آمریکا به دنیا آمده‌اند، ۱۹ سال. "
            "یعنی در خیلی از خانه‌ها پدر و مادری هستند که ایران را با خودشان آورده‌اند و نوجوانی که ایران را فقط از قصه‌ها می‌شناسد. "
            '<a href="/blog/iranian-american-parents-and-kids/">بخوان: شکاف نسلی والدین ایرانی و فرزندان آمریکایی</a>',
        ])
        + f'    {src([(PEW, "Pew Research Center، ۲۰۲۶")])}\n'
        + state_links("fa"),
        comment="COUNTRY: USA")
    + section("country-rules", head(
        "چیزهایی که در همه‌ی آمریکا یکی است",
        "ویزا، پرونده‌ی مهاجرتی، بیمه",
        "قانون‌ها و خدمات محلی را در صفحه‌ی هر شهر آورده‌ایم. این‌ها چیزهایی است که برای ایرانی‌های همه‌ی ایالت‌ها یکسان است.")
        + cards([
            card("خانواده‌ای که دیگر نمی‌تواند بیاید", [
                "از ۱۹ خرداد ۱۴۰۴ (۹ ژوئن ۲۰۲۵) صدور ویزای تازه‌ی مهاجرتی و غیرمهاجرتی برای اتباع ایران متوقف شده و از اول ژانویه‌ی ۲۰۲۶ استثنای بستگان درجه‌یک هم برداشته شد. "
                "دارندگان گرین‌کارت و کسانی که با گذرنامه‌ی کشور دیگری سفر می‌کنند مشمول این ممنوعیت نیستند.",
                "یعنی پدر و مادری که قرار بود برای تولد نوه بیایند، نمی‌آیند؛ و سوگ و شادی، هر دو، از پشت گوشی می‌گذرد. "
                '<a href="/blog/cant-see-family-visa-usa/">بخوان: سال‌ها ندیدن خانواده به خاطر ویزا</a>'],
                n=1, sources=[(NIAC_BAN, "NIAC، پرسش و پاسخ ممنوعیت ورود ۲۰۲۵")]),
            card("پرونده‌ای که ماه‌ها دست نخورد", [
                "از ۱۱ آذر ۱۴۰۴ (۲ دسامبر ۲۰۲۵) اداره‌ی مهاجرت آمریکا (USCIS) رسیدگی به بسیاری از درخواست‌های اتباع کشورهای مشمول ممنوعیت، از جمله ایران، را متوقف کرد؛ "
                "از گرین‌کارت تا اجازه‌ی کار. در ژوئن ۲۰۲۶ دادگاهی فدرال این توقف را غیرقانونی اعلام و باطل کرد، ولی برای خیلی‌ها ماه‌ها زندگی معلق مانده بود.",
                "زندگی‌ای که «در جریان بررسی» است، اضطراب خاص خودش را دارد: نمی‌شود برنامه ریخت، نمی‌شود سفر رفت، و هر نامه‌ی اداری دل آدم را می‌لرزاند. "
                '<a href="/blog/green-card-waiting-anxiety/">بخوان: استرس انتظار گرین کارت</a>'],
                n=2, sources=[(USCIS_HOLD, "University of Pittsburgh OIS، خرداد ۱۴۰۵")]),
            card("بیمه، in-network و جلسه‌ی آنلاین", [
                "بیمه‌های آمریکا معمولاً هزینه‌ی جلسه با درمانگر خارج از آمریکا را نمی‌دهند. ولی پیدا کردن روانشناس فارسی‌زبانِ طرف قرارداد بیمه هم، بیرون از چند شهر بزرگ، آسان نیست. "
                '<a href="/blog/therapy-insurance-usa-farsi/">بخوان: بیمه و روانشناس فارسی‌زبان در آمریکا</a>'],
                n=3),
        ])
        + cards([ours_card("جلسه با نیک‌مایند از آمریکا", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کم‌هزینه‌تر است "
            "و اگر بیمه یا کارفرما مدرک بخواهد، نامه و گواهی جلسه می‌نویسیم. روانپزشک‌های ما برای پزشک خودت گزارش کتبی انگلیسی می‌نویسند.",
            'برای پرداخت از آمریکا چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · قواعد")])
        + crisis("اگر در خطری",
                 f"در همه‌ی آمریکا {num('911')} شماره‌ی اورژانس است. خط ملی بحران و خودکشی با تماس یا پیامک به {num('988')} شبانه‌روز جواب می‌دهد و در تماس تلفنی می‌توانی مترجم فارسی بخواهی. "
                 "خط‌های محلی هر شهر را در صفحه‌ی همان شهر آورده‌ایم.")
        + f'    {src([(L988, "988 Lifeline، زبان‌ها")])}\n'
        + reading("درباره‌ی آمریکا", [
            ("/blog/regret-immigration-usa/", "پشیمانی از مهاجرت به آمریکا: وقتی رؤیا با واقعیت فرق دارد"),
            ("/blog/culture-shock-usa/", "شوک فرهنگی در آمریکا: چیزهایی که ایرانی‌ها را غافلگیر می‌کند و راه کنار آمدن"),
            ("/blog/online-therapy-in-farsi-from-the-us/", "مشاوره آنلاین فارسی با اختلاف ساعت آمریکا: ساعت جلسه، حریم خصوصی و حد و مرزها"),
            ("/blog/caring-for-aging-parents-in-the-us/", "مراقبت از پدر و مادر سالمند در آمریکا: وقتی آن‌ها تنها هستند و تو خسته"),
        ])
        + others("کشورهای دیگر", [("/countries/canada/", "کانادا"), ("/countries/australia/", "استرالیا"), ("/countries/new-zealand/", "نیوزیلند"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "aliakbar-askari", "atefeh-mohammadi", "sareh-askari"]

fa = {
    "path": "countries/usa/index.html",
    "description": "روانشناس ایرانی در آمریکا: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون بیمه و ارجاع، از هر ایالت. ممنوعیت ویزا، پرونده‌های مهاجرتی و بیمه برای ایرانی‌ها، و صفحه‌ی دوازده شهر از لس‌آنجلس تا نیویورک. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای آمریکا",
    "tagline": "دوازده شهر، یک زبان.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و نه بیمه لازم دارد نه ارجاع. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روانشناس بالینی، روان‌درمانگر، زوج‌درمانگر، درمانگر کودک و روانپزشک. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [0, 1, 3],
    "faq_h2": "پرسش‌های ایرانی‌های آمریکا",
    "faqs": [
        {"q": "بیمه‌ی آمریکا هزینه‌ی جلسه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای نیک‌مایند پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. اگر بیمه یا کارفرما بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "از آمریکا چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "هزینه را چطور از آمریکا پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت دلاری، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که در داروخانه‌ی آمریکا پیچیده شود باید از پزشک دارای مجوز آمریکا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "برای دانشجوها تخفیف دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
    ],
    "cta": {"eb": "از آمریکا", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و از کدام شهری. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "Country page USA (EN)"
en_sections = (
    section("city", head(
        "United States",
        "Farsi-speaking therapists across the US: one community, two generations",
        "Wherever you live in the US, you can book 45-minute online sessions with NikMind, in Farsi or English, with no insurance or referral needed and at a time that suits you. "
        "We've written a page for twelve cities, with local help lines and what makes life there easier or harder.",
        eyebrow_icon="i-globe")
        + prose([
            "Pew Research Center counted about <b>750,000</b> Iranian Americans in 2024. Fifty-nine percent are immigrants, and 79% of them are US citizens. "
            "Nearly half live in California (about 375,000), followed by Texas (55,000), New York (40,000) and Virginia (30,000).",
            "One figure stands out if you grew up here: the median age of Iranian immigrants is 54, while the median age of US-born Iranian Americans is 19. "
            "In many homes that means parents who carry Iran with them and kids who know it from stories, and the gap shows up in arguments about curfews, careers and who you're allowed to love. "
            "Our English-speaking therapists work with second-generation clients and with mixed couples.",
        ])
        + f'    {src([(PEW, "Pew Research Center, 2026")])}\n'
        + state_links("en"),
        comment="COUNTRY: USA")
    + section("country-rules", head(
        "The same in every state",
        "Visas, immigration files, insurance",
        None)
        + cards([
            card("Family who can't visit", [
                "Since June 9, 2025, new immigrant and nonimmigrant visas for Iranian nationals have been suspended, and from January 1, 2026 the exception for immediate relatives was removed too. "
                "Green card holders and dual nationals travelling on another passport are not covered. For many families, births, weddings and funerals now happen over a video call."],
                n=1, lang="en", sources=[(NIAC_BAN, "NIAC: 2025 travel ban FAQ")]),
            card("Files on hold", [
                "From December 2, 2025, USCIS put many applications from nationals of travel-ban countries, Iran included, on hold, from green cards to work permits. "
                "A federal court vacated that policy in June 2026, but months of living \"pending\" leave their own kind of anxiety."],
                n=2, lang="en", sources=[(USCIS_HOLD, "University of Pittsburgh OIS")]),
            ours_card("Therapy with NikMind from the US", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so US plans usually won't pay; "
                "a session usually costs less than an uncovered private session in the US, though, and we can write letters and session certificates if asked.",
                'There are several ways to pay from the US; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"Across the US, {num('911')} is the emergency number. The 988 Suicide & Crisis Lifeline answers calls and texts on {num('988')}, 24/7, and phone callers can ask for a Farsi interpreter. "
                 "Each city page lists its local lines.")
        + f'    {src([(L988, "988 Lifeline: languages")])}\n'
        + reading("About the US", [
            ("/en/blog/therapy-insurance-usa-farsi/", "Does Insurance Cover Therapy in the US? A Guide for Farsi Speakers"),
            ("/en/blog/iranian-american-parents-and-kids/", "Iranian American Parents and Kids: Building a Bridge Between Two Worlds"),
            ("/en/blog/green-card-waiting-anxiety/", "Green Card Waiting Anxiety: How to Live While Your Case Is Pending"),
        ], lang="en")
        + others("Other countries", [("/en/countries/canada/", "Canada"), ("/en/countries/australia/", "Australia"), ("/en/countries/new-zealand/", "New Zealand"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/usa/index.html",
    "description": "Farsi-speaking therapists for Iranians across the US: 45-minute online sessions in Farsi or English, no insurance or referral needed. Visa bans, immigration holds and insurance, plus pages for twelve cities from Los Angeles to New York. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from anywhere in the US",
    "tagline": "Twelve cities, one language.",
    "subtitle": "Video sessions of 45 minutes, no insurance or referral needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "Clinical psychologists, a psychotherapist, a couples therapist, a child therapist and a psychiatrist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [0, 1, 3],
    "faq_h2": "Questions from Iranians in the US",
    "faqs": [
        {"q": "Will my US insurance pay for sessions?",
         "a": "Usually not, because NikMind's therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What time are sessions from the US?",
         "a": "Whenever suits you. When you book, we set the session in your local time, so you don't have to work out the time difference yourself."},
        {"q": "How do I pay from the US?",
         "a": "There are several ways: US dollars, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English. Mention it when you book."},
        {"q": "Do you have a student discount?",
         "a": "Yes. Ask on WhatsApp for details."},
    ],
    "cta": {"eb": "From the US", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and which city you're in. We'll suggest a therapist who has worked with the same thing, at a time that suits you."},
}

PAGES = [fa, en]
