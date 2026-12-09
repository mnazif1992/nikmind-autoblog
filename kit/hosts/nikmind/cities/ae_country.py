from me_common import *

S = "صفحه کشور امارات"

fa_sections = (
    section("city", head(
        "امارات",
        "روانشناس ایرانی در امارات، از شارجه تا العین",
        "از هر امارت می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ به فارسی یا انگلیسی، با درمانگری که در جمع ایرانی امارات نیست، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + prose([
            "امارات آمار رسمی جمعیت را به تفکیک ملیت منتشر نمی‌کند. پژوهشی در International Migration Review ایرانی‌های امارات را حدود ۵۰۰ هزار نفر برآورد کرده، پنجمین گروه بزرگ خارجی‌ها؛ "
            "سرکنسول ایران در دبی شهریور ۱۴۰۴ عدد تازه را حدود ۸۰۰ هزار نفر گفت. بیشتر این جمعیت در دبی زندگی می‌کند.",
            'برای <a href="/cities/dubai/">دبی</a> و <a href="/cities/abu-dhabi/">ابوظبی</a> صفحه‌ی جدا داریم. اگر در شارجه، عجمان، رأس‌الخیمه یا فجیره‌ای، همین صفحه برای توست.',
        ])
        + f'    {src([(AE_IMR, "Worrall و Saleh، International Migration Review"), (AE_GN_800K, "Gulf News، شهریور ۱۴۰۴")])}\n',
        comment="COUNTRY: UAE")
    + section("country-rules", head(
        "قانون‌هایی که در همه‌ی امارات یکی است",
        "سه چیز که بهتر است بدانی",
        None)
        + cards([
            card("بیمه‌ی اجباری، با یک استثنا", [
                "از ۱۲ دی ۱۴۰۳ بیمه‌ی درمانی برای همه‌ی کارکنان بخش خصوصی و کارگران خانگی در هر هفت امارت اجباری است. "
                "ولی طبق راهنمای Gulf News، بسته‌ی پایه‌ی کارکنان در امارت‌های شمالی بیماری‌های روان را جز در موارد اورژانسی پوشش نمی‌دهد؛ پیش از هر چیز جدول مزایای بیمه‌ی خودت را ببین."],
                n=1, sources=[(AE_MOHRE, "وزارت منابع انسانی امارات"), (AE_INSURANCE, "Gulf News")]),
            card("محرمانگی، به حکم قانون", [
                "قانون فدرال سلامت روان که آذر ۱۴۰۲ صادر شد، محرمانه ماندن همه‌ی اطلاعات بیمار را تضمین می‌کند و حق شکایت و توضیح کامل حقوق را به رسمیت می‌شناسد."],
                n=2, sources=[(AE_LAW_2023, "خبرگزاری WAM، آذر ۱۴۰۲")]),
            card("خودکشی دیگر جرم نیست", [
                "با اصلاح قانون جرایم و مجازات‌ها در ۱۶ مهر ۱۴۰۵، اقدام به خودکشی در امارات دیگر جرم نیست و تشویق یا کمک به آن مجازات سنگین‌تری دارد. "
                "متخصص‌های امارات می‌گویند تا پیش از این، ترس از پرونده‌ی کیفری خیلی‌ها را از گفتن افکار خودکشی بازمی‌داشت."],
                n=3, sources=[(AE_SUICIDE, "پورتال قوانین امارات، مهر ۱۴۰۵"), (AE_SUICIDE_GN, "Gulf News")]),
        ])
        + prose([
            "فروردین ۱۴۰۵ خبرهای زیادی درباره‌ی وضعیت اقامت ایرانی‌ها در امارات دست‌به‌دست شد و وزارت خارجه‌ی امارات در بیانیه‌ای این ادعاها را نادرست خواند و جامعه‌ی ایرانی را «بخشی جدایی‌ناپذیر» از جامعه‌ی امارات نامید. "
            "از نگاه درمانی، اضطرابی که از شایعه می‌آید شکل خاصی دارد: هر پیام تازه در گروه خانوادگی دوباره ذهن را به حالت آماده‌باش می‌برد. "
            "یاد گرفتن اینکه کِی خبر را چک کنی و کِی گوشی را کنار بگذاری، بخشی از کاری است که در جلسه می‌کنیم.",
        ])
        + f'    {src([(AE_MOFA, "وزارت خارجه‌ی امارات، ۱۳ فروردین ۱۴۰۵")])}\n'
        + topics([
            topic("i-message", "tone-powder", "اضطراب خبر و شایعه",
                  "وقتی هر پیام گروه خانوادگی خواب را می‌برد و تصمیم‌ها را عقب می‌اندازد.",
                  f"{S} · خبر", "درمان فردی", read=blog("news-anxiety-iran-abroad")),
        ]),
        cls="section bg-fade-down")
    + section("country-help", head(
        "کمک در امارات",
        "خط‌ها و جلسه‌ی فارسی",
        None)
        + cards([
            ours_card("جلسه با نیک‌مایند از امارات", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ بیمه‌ی امارات هزینه را نمی‌دهد. "
                "ولی به فارسی حرف می‌زنی، جلسه‌ها ضبط نمی‌شوند و جلسه معمولاً از جلسه‌ی خصوصی بی‌پوشش در امارات ارزان‌تر است.",
                'از امارات چند راه برای پرداخت داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر در خطری",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با آمبولانس ({num('998')}) یا پلیس ({num('999')}) تماس بگیر. "
                 f"خط ملی {num('800 4673')} تلفن و واتس‌اپ جواب می‌دهد. در دبی خط اطمئن ({num('800506')}) و در ابوظبی خط شبانه‌روزی سکینه ({num('800 725462')}) هم هست.")
        + f'    {src([(AE_EMERGENCY, "TherapyRoute"), (AE_HOPE, "Emirates 24|7، مهر ۱۴۰۵"), (DXB_ITMAEN, "دفتر رسانه‌ای دبی"), (AUH_SAKINA, "اداره‌ی بهداشت ابوظبی")])}\n'
        + reading("درباره‌ی زندگی در امارات", [
            blog("work-stress-in-dubai"),
            blog("marriage-counseling-iranians-abroad"),
            blog("news-anxiety-iran-abroad"),
        ])
        + others("شهرها و کشورهای نزدیک", [("/cities/dubai/", "دبی"), ("/cities/abu-dhabi/", "ابوظبی"), ("/countries/turkey/", "ترکیه"), ("/countries/armenia/", "ارمنستان"), ("/cities/", "همه‌ی شهرها و کشورها")]))
)

PICK_C = ["meysam-nikdanesh", "mohammad-ghazanfari", "zahra-rezazadeh", "mohammadreza-mohseni", "fatemeh-shabani"]

fa = {
    "path": "countries/uae/index.html",
    "description": "روانشناس ایرانی در امارات: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی یا انگلیسی از هر امارت، با درمانگری بیرون از جمع ایرانی. بیمه‌ی اجباری، قانون محرمانگی، خط‌های 800 4673، 800506 و 800-SAKINA، و صفحه‌های دبی و ابوظبی.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای امارات",
    "tagline": "نزدیک به خانه، ولی بیرون از جمعی که همه همدیگر را می‌شناسند.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ضبط نمی‌شود. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، زوج‌درمانگر و روانشناس بالینی. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [0, 2, 3],
    "faq_h2": "پرسش‌های ایرانی‌های امارات",
    "faqs": [
        {"q": "از امارات چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت امارات هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از امارات پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت ارزی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "اطلاعات جلسه‌ام کجا می‌ماند؟",
         "a": "جلسه‌ها روی Google Meet برگزار می‌شوند و ضبط نمی‌شوند. پرونده و یادداشت‌ها فقط پیش درمانگر است و اطلاعات کارت پرداخت جایی نگه داشته نمی‌شود."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که داروخانه‌ی امارات قبول کند باید از پزشک دارای مجوز در امارات باشد. روانپزشک ما ارزیابی می‌کند و در صورت نیاز برای پزشک محلی‌ات گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از امارات", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و کجای امارات هستی؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page UAE (EN)"
en_sections = (
    section("city", head(
        "UAE",
        "Farsi-speaking therapists across the UAE",
        "From Sharjah, Ajman, Ras Al Khaimah or anywhere in the Emirates, NikMind offers 45-minute online sessions in Farsi or English, with a therapist outside your community, at a time that suits you.",
        eyebrow_icon="i-globe")
        + steps([
            ("Mandatory insurance, with a gap",
             "Since 1 January 2025, health insurance has been mandatory for private-sector employees and domestic workers in all seven emirates. According to Gulf News, though, the basic workers' package in the northern emirates excludes mental health except in emergencies, so check your own policy's table of benefits."),
            ("Confidentiality in law",
             "The federal mental health law issued in December 2023 guarantees the confidentiality of all patient information and the right to complain."),
            ("Attempted suicide decriminalised",
             "An amendment on 8 October 2026 means attempted suicide is no longer a crime in the UAE; encouraging or assisting it carries heavier penalties. UAE clinicians say fear of a criminal case used to stop people from talking about suicidal thoughts."),
        ], lang="en")
        + f'    {src([(AE_MOHRE, "MOHRE"), (AE_INSURANCE, "Gulf News"), (AE_LAW_2023, "WAM, Dec 2023"), (AE_SUICIDE, "UAE Legislation, Oct 2026"), (AE_SUICIDE_GN, "Gulf News")])}\n',
        comment="COUNTRY: UAE")
    + section("country-rules", head(
        "Help in the UAE",
        "Lines to save, and sessions in Farsi or English",
        None)
        + cards([
            card("Free lines", [
                f"National line {num('800 4673')} (calls and WhatsApp). In Dubai, Itma'en {num('800506')}; in Abu Dhabi, 800-SAKINA {num('800 725462')}, 24/7."],
                icon="i-phone", lang="en", sources=[(AE_HOPE, "Emirates 24|7"), (DXB_ITMAEN, "Dubai Media Office"), (AUH_SAKINA, "DoH Abu Dhabi")]),
            ours_card("Therapy with NikMind from the UAE", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so UAE insurance won't pay. "
                "Sessions aren't recorded, and they usually cost less than an uncovered private session in the UAE.",
                'There are several ways to pay from the UAE; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"NikMind is not an emergency service. Call {num('998')} (ambulance) or {num('999')} (police), or go to a hospital emergency department.")
        + f'    {src([(AE_EMERGENCY, "TherapyRoute")])}\n'
        + reading("About life in the UAE", [blog("work-stress-in-dubai", "en"), blog("marriage-counseling-iranians-abroad", "en")], lang="en")
        + others("Nearby", [("/en/cities/dubai/", "Dubai"), ("/en/cities/abu-dhabi/", "Abu Dhabi"), ("/en/countries/turkey/", "Türkiye"), ("/en/countries/armenia/", "Armenia"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/uae/index.html",
    "description": "Farsi-speaking therapists for Iranians across the UAE: 45-minute online sessions in Farsi or English from any emirate, with a therapist outside your community. Mandatory insurance, confidentiality law, 800 4673, 800506 and 800-SAKINA, plus pages for Dubai and Abu Dhabi.",
    "h1_sub": "Online sessions in Farsi, from anywhere in the UAE",
    "tagline": "Close to home, but outside the circle.",
    "subtitle": "Video sessions of 45 minutes, never recorded. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "Psychotherapists, a couples therapist and a clinical psychologist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [0, 2, 3],
    "faq_h2": "Questions from Iranians in the UAE",
    "faqs": [
        {"q": "What time are sessions from the UAE?",
         "a": "Whenever suits you. When you book, we set the session in UAE time."},
        {"q": "How do I pay from the UAE?",
         "a": "There are several ways: foreign currency, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Where does my information go?",
         "a": "Sessions run on Google Meet and aren't recorded. Your file and notes stay with your therapist, and card details aren't stored anywhere."},
        {"q": "Can your psychiatrist prescribe for me?",
         "a": "A prescription a UAE pharmacy will accept has to come from a doctor licensed in the UAE. Our psychiatrist can assess you and write an English report for your local doctor."},
    ],
    "cta": {"eb": "From the UAE", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and where in the UAE you are. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
