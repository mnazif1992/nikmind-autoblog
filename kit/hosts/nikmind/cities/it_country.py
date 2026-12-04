from eu_common import *

S = "صفحه کشور ایتالیا"

fa_sections = (
    section("city", head(
        "ایتالیا",
        "روانشناس ایرانی در ایتالیا، برای جامعه‌ای که در شش سال دو برابر شد",
        "از میلان، تورین، رم، پادوا، بولونیا یا هر شهر دیگر ایتالیا می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + prose([
            "به گزارش Il Sole 24 Ore از داده‌های بنیاد Leone Moressa، اول ۲۰۲۵ تعداد ایرانی‌های ساکن ایتالیا به <b>۲۳٬۶۲۶</b> نفر رسید؛ تقریباً دو برابر ۲۰۱۹ (۱۱٬۸۳۷ نفر). "
            "در سال گذشته ۸۳٫۴ درصد اجازه‌های اقامتی که به ایرانی‌ها داده شد برای تحصیل بود. بیشترین جمعیت در استان‌های میلان (۳٬۸۳۰)، تورین (۳٬۷۸۲) و رم (۲٬۸۶۷) است.",
            "وزارت دانشگاه ایتالیا هم در بهمن ۱۴۰۴ اعلام کرد ۱۴٬۵۱۵ دانشجوی ایرانی در دانشگاه‌ها و مؤسسه‌های هنری ایتالیا درس می‌خوانند و ۱۰٬۱۱۲ نفرشان بورسیه دارند؛ "
            "بزرگ‌ترین جمعیت دانشجوی خارجی کشور. پس جامعه‌ی ایرانی ایتالیا بیش از هر جای دیگر اروپا، جامعه‌ی دانشجوهاست.",
        ])
        + f'    {src([(IT_POP, "Il Sole 24 Ore، اسفند ۱۴۰۴"), (IT_STUD, "Open، به نقل از وزارت دانشگاه، بهمن ۱۴۰۴")])}\n'
        + others("صفحه‌ی شهر", [("/cities/milan/", "میلان: امتحان، اقامت و اجاره")]),
        comment="COUNTRY: ITALY")
    + section("country-rules", head(
        "چیزهایی که برای همه‌ی دانشجوهای ایرانی ایتالیا یکی است",
        "بورسیه، اقامت، و بیمه‌ای که گران‌تر شد",
        None)
        + cards([
            card("بیمه‌ی درمانی دانشجو", [
                "از ۲۰۲۴ حق عضویت داوطلبانه‌ی دانشجوهای غیراروپایی در سیستم درمانی ملی (SSN) از حدود ۱۵۰ یورو به ۷۰۰ یورو در سال رسید. "
                "برای دانشجویی که با بورسیه زندگی می‌کند، این یعنی بعضی‌ها رفتن پیش پزشک را تا وقتی کار به اورژانس نکشیده عقب می‌اندازند؛ از جمله وقتی حالشان خوب نیست."],
                n=1, sources=[(IT_SSN, "دانشگاه بولونیا"), (IT_SSN_OLD, "Money.it")]),
            card("Bonus psicologo", [
                "ایتالیا برای ساکنانی که شرایط درآمدی (ISEE) را دارند، کمک‌هزینه‌ی یک‌باره برای جلسه‌های روان‌درمانی می‌دهد. "
                "بودجه محدود است و درخواست‌ها رتبه‌بندی می‌شوند؛ اگر ساکن ایتالیا هستی و به ایتالیایی راحتی، درخواستش را از دست نده."],
                n=2, sources=[(IT_BONUS, "INPS")]),
            card("درسی که به اقامت بسته است", [
                "برای تمدید اقامت تحصیلی باید نشان بدهی امتحان‌هایت را پاس کرده‌ای. "
                "از نگاه یک درمانگر، این یعنی یک ترم بد فقط نمره‌ی بد نیست و می‌تواند اقامت را هم به خطر بیندازد؛ و همین ترس، خودش تمرکز را می‌گیرد. "
                '<a href="/blog/iranian-students-in-italy-stress/">بخوان: استرس دانشجویان ایرانی در ایتالیا</a>'],
                n=3, sources=[(MIL_EXAMS, "دانشگاه میلان‑بیکوکا")]),
        ])
        + cards([ours_card("جلسه با نیک‌مایند از ایتالیا", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند، پس SSN و Bonus psicologo شامل جلسه‌های ما نمی‌شود. "
            "ولی جلسه به فارسی است، صف ندارد و برای دانشجوها تخفیف داریم.",
            'برای پرداخت از ایتالیا چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · قواعد")])
        + crisis("اگر در خطری",
                 f"در همه‌ی ایتالیا {num('112')} شماره‌ی اورژانس است. Telefono Amico Italia با {num('02 2327 2327')} و WhatsApp {num('324 011 72 52')} برای حرف زدن.")
        + f'    {src([(IT_AMICO, "TherapyRoute، خطوط بحران ایتالیا")])}\n'
        + reading("درباره‌ی ایتالیا", [
            ("/blog/iranian-students-in-italy-stress/", "استرس دانشجویان ایرانی در ایتالیا: بورسیه، اقامت و زبانی که هنوز جا نیفتاده"),
            ("/blog/farsi-speaking-psychiatrist-online/", "روانپزشک آنلاین فارسی‌زبان: کی لازم است و دارو از راه دور چطور پیش می‌رود"),
            ("/blog/online-therapy-session-how-it-works/", "مشاوره آنلاین برای ایرانیان خارج از کشور: جلسه دقیقاً چطور برگزار می‌شود"),
        ])
        + others("کشورهای نزدیک", [("/countries/switzerland/", "سوئیس"), ("/countries/austria/", "اتریش"), ("/countries/france/", "فرانسه"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "hani-rahimi", "yousef-asmari"]

fa = {
    "path": "countries/italy/index.html",
    "description": "روانشناس ایرانی در ایتالیا: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی از میلان، تورین، رم و هر شهر دیگر. برای دانشجوها، اضطراب امتحان و تمدید اقامت، و بیمه‌ی گران‌تر. تخفیف دانشجویی و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای ایتالیا",
    "tagline": "بزرگ‌ترین جمع دانشجوی خارجی ایتالیا، با یک زبان مشترک.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر و روانشناس‌های بالینی که با اضطراب و فرسودگی دانشجوها کار می‌کنند. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [0, 3, 4],
    "faq_h2": "پرسش‌های ایرانی‌های ایتالیا",
    "faqs": [
        {"q": "SSN یا Bonus psicologo هزینه‌ی جلسه را می‌دهد؟",
         "a": "نه، چون درمانگرهای نیک‌مایند پروانه‌ی ایران را دارند. اگر دانشگاه یا بیمه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم."},
        {"q": "از ایتالیا چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت ایتالیا هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از ایتالیا پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت یورویی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "تخفیف دانشجویی دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ می‌گوییم."},
        {"q": "روانپزشک شما می‌تواند دارو بنویسد؟",
         "a": "نسخه‌ی داروخانه‌ی ایتالیا باید از پزشک دارای مجوز در ایتالیا یا اتحادیه‌ی اروپا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
    ],
    "cta": {"eb": "از ایتالیا", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و کجای ایتالیایی؛ درمانگری پیشنهاد می‌شود که با دانشجوها و همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page Italy (EN)"
en_sections = (
    section("city", head(
        "Italy",
        "Farsi-speaking therapists across Italy, for a community that doubled in six years",
        "From Milan, Turin, Rome, Padua, Bologna or anywhere else in Italy, NikMind offers 45-minute online sessions in Farsi or English, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "Il Sole 24 Ore, using Leone Moressa Foundation data, counts <b>23,626</b> Iranian residents in Italy at the start of 2025, up from 11,837 in 2019, with 83.4% of last year's permits issued for study. "
            "The university ministry reported 14,515 Iranian students in February 2026, 10,112 of them on scholarships: the largest group of foreign students in the country.",
        ])
        + f'    {src([(IT_POP, "Il Sole 24 Ore, March 2026"), (IT_STUD, "Open, citing the university ministry, Feb 2026")])}\n'
        + others("City page", [("/en/cities/milan/", "Milan: exams, permits and rent")]),
        comment="COUNTRY: ITALY")
    + section("country-rules", head(
        "The same for students everywhere in Italy",
        "Scholarships, permits and pricier health cover",
        None)
        + cards([
            card("Health cover for students", [
                "Since 2024 the voluntary SSN enrolment for non-EU students has risen from about 150 to 700 euros a year. On a scholarship budget, some students put off seeing a doctor, including when their mental health is slipping."],
                n=1, lang="en", sources=[(IT_SSN, "University of Bologna"), (IT_SSN_OLD, "Money.it")]),
            card("Bonus psicologo", [
                "Residents who meet the ISEE income criteria can apply for a one-off contribution towards psychotherapy sessions. Funds are limited and applications are ranked."],
                n=2, lang="en", sources=[(IT_BONUS, "INPS")]),
            ours_card("Therapy with NikMind from Italy", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so neither the SSN nor the Bonus psicologo applies. "
                "Sessions are in your language, there's no queue, and students get a discount.",
                'There are several ways to pay from Italy; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"Across Italy, {num('112')} is the emergency number. Telefono Amico Italia listens on {num('02 2327 2327')} or WhatsApp {num('324 011 72 52')}.")
        + f'    {src([(IT_AMICO, "TherapyRoute: Italy crisis lines")])}\n'
        + reading("About Italy", [
            ("/en/blog/iranian-students-in-italy-stress/", "Iranian Students in Italy Stress: Scholarships, Permits and Burnout"),
            ("/en/blog/online-therapy-session-how-it-works/", "Therapy in Farsi Online: How a Session Actually Works"),
        ], lang="en")
        + others("Nearby countries", [("/en/countries/switzerland/", "Switzerland"), ("/en/countries/austria/", "Austria"), ("/en/countries/france/", "France"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/italy/index.html",
    "description": "Farsi-speaking therapists for Iranians across Italy: 45-minute online sessions in Farsi or English from Milan, Turin, Rome and anywhere else. For students, exam and permit anxiety, and pricier health cover. Student discount, first conversation free.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Italy",
    "tagline": "Italy's largest group of foreign students, one shared language.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. We match the time to your city, the first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "A psychotherapist and clinical psychologists who work with student anxiety and burnout. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [0, 3, 4],
    "faq_h2": "Questions from Iranians in Italy",
    "faqs": [
        {"q": "Will the SSN or the Bonus psicologo cover sessions?",
         "a": "No, because NikMind's therapists are licensed in Iran. If your university or insurer asks, we can write a letter and session certificates."},
        {"q": "What time are sessions from Italy?",
         "a": "Whenever suits you. When you book, we set the session in Italian time."},
        {"q": "How do I pay from Italy?",
         "a": "There are several ways: euros, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can your psychiatrist prescribe medication?",
         "a": "A prescription filled in Italy has to come from a doctor licensed in Italy or the EU. Our psychiatrist can assess you and write an English report for your own doctor."},
    ],
    "cta": {"eb": "From Italy", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and where in Italy you are. We'll suggest a therapist who has worked with students and the same thing."},
}

PAGES = [fa, en]
