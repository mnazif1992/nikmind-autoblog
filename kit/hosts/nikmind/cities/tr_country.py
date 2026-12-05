from me_common import *

S = "صفحه کشور ترکیه"

fa_sections = (
    section("city", head(
        "ترکیه",
        "روانشناس ایرانی در ترکیه، از ازمیر تا وان",
        "از هر شهر ترکیه می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون نوبت بیمارستان، به فارسی یا انگلیسی، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + cards([
            card("۷۶٬۸۷۶ اقامت", [
                "آمار اداره‌ی مهاجرت ترکیه تا ۲۱ آبان ۱۴۰۵: ایرانی‌ها پنجمین گروه دارنده‌ی اجازه‌ی اقامت‌اند. "
                "به گفته‌ی مؤسسه‌ی آمار ترکیه (به نقل از AP)، نزدیک به ۱۰۰ هزار ایرانی در ۲۰۲۵ در ترکیه زندگی می‌کردند."],
                n=1, sources=[(TR_PERMITS, "اداره‌ی مهاجرت ترکیه"), (TR_AP_2026, "AP، اردیبهشت ۱۴۰۵")]),
            card("۲۸٬۹۲۴ دانشجو", [
                "طبق داده‌های شورای آموزش عالی ترکیه (YÖK)، دانشجوهای ایرانی چهارمین گروه دانشجوهای خارجی‌اند، بعد از سوری‌ها، آذربایجانی‌ها و ترکمن‌ها."],
                n=2, sources=[(TR_STUDENTS, "Ekonomi Gazetesi، از YÖK")]),
            card("۱٬۸۷۸ خانه", [
                "در ۲۰۲۵ ایرانی‌ها بعد از روس‌ها بیشترین خانه را میان خارجی‌ها در ترکیه خریدند. برای خیلی‌ها ماندن در ترکیه دیگر فقط یک ایستگاه نیست."],
                n=3, sources=[(TR_HOMES, "TÜİK، از CNN Türk")]),
        ]),
        comment="COUNTRY: TURKEY")
    + section("country-rules", head(
        "اقامت کوتاه‌مدت",
        "زندگی‌ای که هر یک یا دو سال تمدید می‌شود",
        None)
        + prose([
            "AP در گزارش اردیبهشت ۱۴۰۵ از خانواده‌هایی نوشت که سال‌ها با اقامت کوتاه‌مدت در ترکیه زندگی کرده‌اند؛ اقامتی که هر شش ماه تا دو سال باید تمدید شود. "
            "بعضی بیش از ده سال همین‌طور مانده‌اند. یک مهلت از دست رفته یا یک مدرک جامانده کافی است تا همه‌چیز به هم بریزد.",
            "قاعده‌ها هم گاهی بی‌صدا عوض می‌شوند. به گفته‌ی یک دفتر حقوقی استانبول، محدودیت «محله‌های بسته» که سال‌ها ثبت آدرس خارجی‌ها را در بخش‌هایی از استانبول سخت کرده بود، "
            "از ۱۵ خرداد ۱۴۰۵ در عمل برداشته شد، بی‌آنکه اطلاعیه‌ی جداگانه‌ای روی سایت اداره‌ی مهاجرت منتشر شود.",
            "از نگاه درمانی، این یعنی زندگی با قاعده‌هایی که پیش‌بینی‌پذیر نیستند. اضطرابِ «نکند این بار تمدید نشود» معمولاً از چند هفته پیش از نوبت شروع می‌شود و تا رسیدن کارت ادامه دارد.",
        ])
        + f'    {src([(TR_AP_2026, "AP، ۲ اردیبهشت ۱۴۰۵"), (TR_CLOSED, "Can Aydın Law Office، مرداد ۱۴۰۵")])}\n'
        + topics([
            topic("i-clipboard", "tone-sand", "استرس تمدید اقامت",
                  "وقتی زندگی‌ات به تاریخ انقضای یک کارت بسته است، می‌شود یاد گرفت که این اضطراب همه‌ی سال را نگیرد.",
                  f"{S} · اقامت", "روان‌شناسی مهاجرت", read=blog("turkey-residence-permit-stress")),
        ]),
        cls="section bg-fade-down")
    + section("country-help", head(
        "کمک در ترکیه",
        "خط‌هایی که بهتر است داشته باشی",
        None)
        + steps([
            ("ترکیه خط ملی پیشگیری از خودکشی ندارد",
             f"در خطر فوری، {num('112')} را بگیر یا به اورژانس نزدیک‌ترین بیمارستان برو."),
            ("ALO 183",
             f"خط وزارت خانواده ({num('183')}) شبانه‌روز جواب می‌دهد، به ترکی، با همکارانی که کردی و عربی می‌دانند."),
            ("YİMER 157",
             f"برای سؤال‌های اقامت و ویزا، خط {num('157')} اداره‌ی مهاجرت به فارسی هم جواب می‌دهد. این خط اداری است و مشاوره‌ی روانی نمی‌دهد."),
        ])
        + f'    {src([(TR_LINES, "TherapyRoute"), (TR_ALO183, "وزارت خانواده‌ی ترکیه"), (TR_YIMER, "NTV، مرداد ۱۴۰۵"), (TR_YIMER_FA, "UNHCR ترکیه")])}\n'
        + cards([ours_card("جلسه با نیک‌مایند از ترکیه", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ بیمه‌ی ترکیه هزینه را نمی‌دهد. "
            "ولی به فارسی حرف می‌زنی، نوبت لازم نیست و جلسه معمولاً از جلسه‌ی خصوصی بی‌پوشش در ترکیه ارزان‌تر است.",
            'از ترکیه چند راه برای پرداخت داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · راه‌ها")])
        + prose([
            'برای <a href="/cities/istanbul/">استانبول</a> و <a href="/cities/ankara/">آنکارا</a> صفحه‌ی جدا داریم. '
            "آنتالیا با ۱۳۱٬۴۰۶، بورسا با ۵۰٬۲۷۰ و ازمیر با ۳۳٬۸۹۳ دارنده‌ی اقامت خارجی، شهرهای بعدی‌اند؛ اگر آنجا یا در شهر کوچک‌تری هستی، همین صفحه برای توست.",
        ])
        + f'    {src([(TR_PERMITS, "اداره‌ی مهاجرت ترکیه")])}\n'
        + reading("درباره‌ی زندگی در ترکیه", [
            blog("turkey-residence-permit-stress"),
            blog("iranian-psychologist-istanbul"),
            blog("news-anxiety-iran-abroad"),
        ])
        + others("شهرها و کشورهای نزدیک", [("/cities/istanbul/", "استانبول"), ("/cities/ankara/", "آنکارا"), ("/countries/armenia/", "ارمنستان"), ("/countries/uae/", "امارات"), ("/cities/", "همه‌ی شهرها و کشورها")]))
)

PICK_C = ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "nazanin-mirzakhani", "atefeh-mohammadi", "sareh-askari"]

fa = {
    "path": "countries/turkey/index.html",
    "description": "روانشناس ایرانی در ترکیه: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی یا انگلیسی از هر شهر، بدون نوبت بیمارستان. استرس تمدید اقامت، خط‌های 112، ALO 183 و YİMER 157، و صفحه‌های استانبول و آنکارا. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای ترکیه",
    "tagline": "اقامت را هر سال تمدید می‌کنی؛ آرامشت را لازم نیست.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و نوبت لازم ندارد. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، روانپزشک و روان‌درمانگر کودک و نوجوان. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [0, 1, 2],
    "faq_h2": "پرسش‌های ایرانی‌های ترکیه",
    "faqs": [
        {"q": "از ترکیه چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت ترکیه هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از ترکیه پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت ارزی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "بیمه‌ام در ترکیه هزینه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه‌ات نامه یا گواهی جلسه بخواهد، می‌نویسیم؛ پذیرفتنش با خود بیمه است."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که داروخانه‌ی ترکیه قبول کند باید از پزشک دارای مجوز در ترکیه باشد. روانپزشک ما ارزیابی می‌کند و در صورت نیاز برای پزشک محلی‌ات گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از ترکیه", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و کجای ترکیه‌ای؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page Turkey (EN)"
en_sections = (
    section("city", head(
        "Türkiye",
        "Farsi-speaking therapists across Türkiye",
        "From İzmir, Antalya, Bursa or anywhere else in Türkiye, NikMind offers 45-minute online sessions in Farsi or English, with no hospital appointment, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "Iranians held 76,876 residence permits in Türkiye in November 2026, the fifth-largest group. They are also the fourth-largest group of international students "
            "(28,924, per YÖK data) and in 2025 bought more homes than any other foreign nationality except Russians.",
            "Many still live on short-term permits that need renewing every six months to two years. AP spoke to families who have done this for more than a decade. "
            "That rhythm, with a deadline always somewhere ahead, is something we hear about a lot.",
        ])
        + f'    {src([(TR_PERMITS, "Turkish migration authority"), (TR_STUDENTS, "YÖK via Ekonomi Gazetesi"), (TR_HOMES, "TÜİK via CNN Türk"), (TR_AP_2026, "AP, April 2026")])}\n',
        comment="COUNTRY: TURKEY")
    + section("country-rules", head(
        "Help in Türkiye",
        "Numbers worth saving",
        None)
        + cards([
            card("No national suicide line", [
                f"In immediate danger, call {num('112')} or go to a hospital emergency department. ALO {num('183')} answers 24/7 in Turkish. "
                f"For residence questions, the migration authority's YİMER line ({num('157')}) also answers in Farsi; it's an admin line, not counselling."],
                icon="i-alert", lang="en", sources=[(TR_LINES, "TherapyRoute"), (TR_ALO183, "Family Ministry"), (TR_YIMER, "NTV, Aug 2026")]),
            ours_card("Therapy with NikMind from Türkiye", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Turkish insurance won't pay. "
                "A session usually costs less than an uncovered private one in Türkiye, and our psychiatrists can write an English report for your local doctor.",
                'There are several ways to pay from Türkiye; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + reading("About life in Türkiye", [blog("turkey-residence-permit-stress", "en"), blog("news-anxiety-iran-abroad", "en")], lang="en")
        + others("Nearby", [("/en/cities/istanbul/", "Istanbul"), ("/en/cities/ankara/", "Ankara"), ("/en/countries/armenia/", "Armenia"), ("/en/countries/uae/", "UAE"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/turkey/index.html",
    "description": "Farsi-speaking therapists for Iranians across Türkiye: 45-minute online sessions in Farsi or English from any city, no hospital appointment. Permit renewal stress, 112, ALO 183, YİMER 157, and pages for Istanbul and Ankara.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Türkiye",
    "tagline": "You renew your permit every year. Your peace of mind shouldn't need renewing.",
    "subtitle": "Video sessions of 45 minutes, no appointment needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "Psychotherapists, a psychiatrist and a child and adolescent therapist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [0, 1, 2],
    "faq_h2": "Questions from Iranians in Türkiye",
    "faqs": [
        {"q": "What time are sessions from Türkiye?",
         "a": "Whenever suits you. When you book, we set the session in Turkish time."},
        {"q": "How do I pay from Türkiye?",
         "a": "There are several ways: foreign currency, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can your psychiatrist prescribe for me?",
         "a": "A prescription a Turkish pharmacy will accept has to come from a doctor licensed in Türkiye. Our psychiatrist can assess you and write an English report for your local doctor."},
    ],
    "cta": {"eb": "From Türkiye", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and where in Türkiye you are. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
