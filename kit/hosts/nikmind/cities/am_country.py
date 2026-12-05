from me_common import *

S = "صفحه کشور ارمنستان"

fa_sections = (
    section("city", head(
        "ارمنستان",
        "روانشناس ایرانی در ارمنستان، از ایروان تا گیومری",
        "از هر شهر ارمنستان می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ به فارسی یا انگلیسی، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + cards([
            card("۱۰٬۵۶۱ اقامت در شش ماه", [
                "اداره‌ی مهاجرت و تابعیت ارمنستان در نیمه‌ی اول ۲۰۲۶ به خارجی‌ها ۱۰٬۵۶۱ اقامت داد؛ ۵۹ درصد بیشتر از همان مدت در ۲۰۲۵. "
                "ایرانی‌ها در هر سه نوع اقامت موقت، دائم و ویژه جزو سه ملیت اول بودند."],
                n=1, sources=[(AM_PERMITS, "Armenpress، از وزارت کشور ارمنستان، شهریور ۱۴۰۵")]),
            card("۹۰ روز بدون ویزا", [
                "طبق تفاهم‌نامه‌ی دو کشور، ایرانی‌ها می‌توانند در هر دوره‌ی ۱۸۰ روزه تا ۹۰ روز بدون ویزا در ارمنستان بمانند. "
                "برای خیلی‌ها همین شروع ماجراست: آمدن برای چند هفته و ماندن برای چند سال."],
                n=2, sources=[(AM_VISAFREE, "پایگاه قوانین ارمنستان")]),
        ]),
        comment="COUNTRY: ARMENIA")
    + section("country-rules", head(
        "زبان، بزرگ‌ترین مانع",
        "کمک محلی هست، ولی به ارمنی",
        None)
        + prose([
            "ارمنستان خط ملی حمایت عاطفی دارد که از یک برنامه‌ی آزمایشی شهرداری ایروان شروع شد. ولی جواب‌ها به ارمنی است و ساعت کارش محدود. "
            "برای کسی که تازه آمده، حتی پیدا کردن روانشناسی که انگلیسی حرف بزند وقت می‌گیرد؛ و حرف زدن از چیزهای سخت به زبان دوم یا سوم، همیشه چیزی را جا می‌گذارد.",
            "ارمنستان نزدیک است و بی‌ویزا؛ ولی نزدیکی جای کمک به زبان خودت را نمی‌گیرد. جلسه‌ی آنلاین فارسی همین جای خالی را پر می‌کند.",
        ])
        + f'    {src([(AM_HOTLINE_NATIONAL, "شهرداری ایروان، گزارش ۲۰۲۵"), (AM_LINES, "TherapyRoute")])}\n'
        + steps([
            ("اگر در خطری",
             f"{num('112')} از ۲۶ بهمن ۱۴۰۴ شماره‌ی واحد پلیس و امداد ارمنستان است. اورژانس بیمارستان هم بدون نوبت پذیرش می‌کند."),
            ("اگر می‌خواهی با کسی حرف بزنی",
             f"خط حمایت عاطفی {num('0800 00 900')} رایگان است؛ دوشنبه تا جمعه، ۹ صبح تا ۶ عصر، به ارمنی."),
            ("اگر می‌خواهی به فارسی کار کنی",
             "با گفت‌وگوی رایگان ۲۰ دقیقه‌ای نیک‌مایند شروع کن؛ بعد درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."),
        ])
        + f'    {src([(AM_112, "Armenpress"), (AM_HOTLINE, "شهرداری ایروان")])}\n',
        cls="section bg-fade-down")
    + section("country-help", head(
        "جلسه با نیک‌مایند",
        "از هر شهر ارمنستان",
        None)
        + cards([
            ours_card("جلسه با نیک‌مایند از ارمنستان", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. "
                "جلسه آنلاین است و اگر از ارمنستان به کشور دیگری رفتی، با همان درمانگر ادامه می‌دهی.",
                'از ارمنستان چند راه برای پرداخت داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
                f"{S} · راه‌ها"),
            card("ایروان", [
                'برای <a href="/cities/yerevan/">ایروان</a> صفحه‌ی جدا داریم: از کسانی که کارشان را با خودشان آورده‌اند تا دانشجوهای پزشکی. '
                "اگر در گیومری، وانادزور یا شهر دیگری هستی، همین صفحه برای توست."],
                icon="i-map-pin"),
        ])
        + reading("درباره‌ی زندگی در ارمنستان", [
            blog("living-in-limbo-armenia"),
            blog("anxiety-before-immigration"),
            blog("loneliness-after-immigration"),
        ])
        + others("شهرها و کشورهای نزدیک", [("/cities/yerevan/", "ایروان"), ("/countries/turkey/", "ترکیه"), ("/countries/uae/", "امارات"), ("/cities/", "همه‌ی شهرها و کشورها")]))
)

PICK_C = ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "mina-ansari", "fariba-kamali"]

fa = {
    "path": "countries/armenia/index.html",
    "description": "روانشناس ایرانی در ارمنستان: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی یا انگلیسی از هر شهر، وقتی کمک محلی به ارمنی است. اقامت و ۹۰ روز بدون ویزا، خط‌های 112 و 0800 00 900، و صفحه‌ی ایروان. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای ارمنستان",
    "tagline": "نزدیک و بی‌ویزا؛ ولی حرف دل را بهتر است به زبان خودت بزنی.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است. وقت جلسه را با ساعت ارمنستان هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، دکترای روانشناسی و روان‌درمانگر کودک و نوجوان. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [1, 2, 3],
    "faq_h2": "پرسش‌های ایرانی‌های ارمنستان",
    "faqs": [
        {"q": "از ارمنستان چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت ارمنستان هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از ارمنستان پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت ارزی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "اگر از ارمنستان به کشور دیگری بروم، درمان قطع می‌شود؟",
         "a": "نه. جلسه آنلاین است و با همان درمانگر از هر جا ادامه می‌دهی؛ فقط وقت جلسه را با ساعت شهر تازه هماهنگ می‌کنیم."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که داروخانه‌ی ارمنستان قبول کند باید از پزشک دارای مجوز در ارمنستان باشد. روانپزشک ما ارزیابی می‌کند و در صورت نیاز برای پزشک محلی‌ات گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از ارمنستان", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و کجای ارمنستان هستی؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page Armenia (EN)"
en_sections = (
    section("city", head(
        "Armenia",
        "Farsi-speaking therapists across Armenia",
        "From Yerevan, Gyumri, Vanadzor or anywhere else in Armenia, NikMind offers 45-minute online sessions in Farsi or English at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "Armenia granted 10,561 residence statuses to foreigners in the first half of 2026, 59% more than a year earlier, and Iranians were among the top three nationalities "
            "for temporary, permanent and special residence. Iranians can stay up to 90 days in any 180 without a visa, which is often how a few weeks becomes a few years.",
            "Local help exists, but mostly in Armenian. The national Emotional Support Hotline grew out of a Yerevan pilot and answers on weekdays only.",
        ])
        + f'    {src([(AM_PERMITS, "Armenpress, Interior Ministry data"), (AM_VISAFREE, "Armenian legal database"), (AM_HOTLINE_NATIONAL, "Yerevan Municipality")])}\n',
        comment="COUNTRY: ARMENIA")
    + section("country-rules", head(
        "Help in Armenia",
        "Lines to save, and sessions in Farsi or English",
        None)
        + cards([
            card("Local lines", [
                f"Emergency: {num('112')}, the single number for police and rescue since 15 February 2026. "
                f"Emotional Support Hotline: {num('0800 00 900')}, free, Monday to Friday, 9 am to 6 pm, in Armenian."],
                icon="i-phone", lang="en", sources=[(AM_112, "Armenpress"), (AM_HOTLINE, "Yerevan Municipality"), (AM_LINES, "TherapyRoute")]),
            ours_card("Therapy with NikMind from Armenia", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. "
                "Sessions are online, so if you move on from Armenia you keep the same therapist.",
                'There are several ways to pay from Armenia; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + reading("About life in Armenia", [blog("living-in-limbo-armenia", "en"), blog("loneliness-after-immigration", "en")], lang="en")
        + others("Nearby", [("/en/cities/yerevan/", "Yerevan"), ("/en/countries/turkey/", "Türkiye"), ("/en/countries/uae/", "UAE"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/armenia/index.html",
    "description": "Farsi-speaking therapists for Iranians across Armenia: 45-minute online sessions in Farsi or English from any city, when local help is mostly in Armenian. Residence, 90 days visa-free, 112, 0800 00 900, and a page for Yerevan.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Armenia",
    "tagline": "Close and visa-free, but some things are better said in your own language.",
    "subtitle": "Video sessions of 45 minutes. We match the time to Armenian time, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "Psychotherapists, a PhD psychologist and a child and adolescent therapist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [1, 2, 3],
    "faq_h2": "Questions from Iranians in Armenia",
    "faqs": [
        {"q": "What time are sessions from Armenia?",
         "a": "Whenever suits you. When you book, we set the session in Armenian time."},
        {"q": "How do I pay from Armenia?",
         "a": "There are several ways: foreign currency, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "If I leave Armenia, does therapy stop?",
         "a": "No. Sessions are online, so you carry on with the same therapist wherever you go."},
    ],
    "cta": {"eb": "From Armenia", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and where in Armenia you are. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
