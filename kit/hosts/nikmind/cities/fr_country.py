from eu_common import *

S = "صفحه کشور فرانسه"

fa_sections = (
    section("city", head(
        "فرانسه",
        "روانشناس ایرانی در فرانسه، برای جامعه‌ای کوچک با سابقه‌ای طولانی",
        "از پاریس، لیون، تولوز، مارسی یا هر شهر دیگر فرانسه می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + prose([
            "طبق سرشماری INSEE، در ۲۰۱۷ حدود <b>۲۱٬۳۰۰</b> مهاجر متولد ایران در فرانسه زندگی می‌کردند؛ جامعه‌ای کوچک‌تر از آلمان یا بریتانیا، با ریشه‌ای که به تبعیدی‌های دهه‌ی ۶۰ خورشیدی برمی‌گردد. "
            "در سال تحصیلی ۲۰۲۲–۲۰۲۳ هم ۲٬۶۷۱ دانشجوی ایرانی در فرانسه درس می‌خواندند؛ ۳۶ درصد بیشتر از پنج سال قبل و ۶۰ درصدشان زن.",
            "پس دو تصویر کنار هم است: خانواده‌هایی که چهل سال است اینجا هستند و حالا با پیری و مراقبت درگیرند، و جوان‌هایی که سال‌های اولشان با زبان، اجاره و پرفکتور می‌گذرد. "
            '<a href="/cities/paris/">صفحه‌ی پاریس</a> هر دو را از نزدیک‌تر نشان می‌دهد.',
        ])
        + f'    {src([(FR_INSEE, "INSEE، سرشماری"), (FR_STUD, "Campus France، ایران")])}\n',
        comment="COUNTRY: FRANCE")
    + section("country-rules", head(
        "چیزهایی که در همه‌ی فرانسه یکی است",
        "تمدید اقامت کندتر شده؛ روانشناس در دسترس‌تر",
        None)
        + cards([
            card("۱۱۷ روز برای تمدید", [
                "طبق گزارش تیر ۱۴۰۵ نهاد مدافع حقوق (Défenseur des droits)، میانگین زمان رسیدگی به تمدید اقامت در ۲۰۲۵ به ۱۱۷ روز رسید؛ در ۲۰۱۹، ۵۸ روز بود. "
                "در ۲۰۲۵، ۴۱ درصد کل شکایت‌هایی که به این نهاد رسید درباره‌ی حقوق خارجی‌ها بود.",
                "برای کسی که کار و خانه‌اش به این کارت بسته است، این ماه‌ها فقط کاغذبازی نیست؛ اضطرابی است که هر روز با باز کردن ایمیل تکرار می‌شود. "
                '<a href="/blog/titre-de-sejour-renewal-stress/">بخوان: استرس تمدید اقامت فرانسه</a>'],
                n=1, sources=[(FR_DDD, "Défenseur des droits، تیر ۱۴۰۵")]),
            card("Mon soutien psy، بدون نسخه‌ی پزشک", [
                "از اردیبهشت ۱۴۰۴ برای استفاده از Mon soutien psy دیگر لازم نیست اول پیش پزشک بروی؛ تا ۱۲ جلسه در سال با روانشناس همکار این طرح بازپرداخت می‌شود. "
                "اگر به فرانسوی راحتی، از این امکان استفاده کن."],
                n=2, sources=[(FR_PSY, "info.gouv.fr")]),
        ])
        + cards([ours_card("جلسه با نیک‌مایند از فرانسه", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند، پس Mon soutien psy شامل جلسه‌های ما نمی‌شود. "
            "ولی جلسه به فارسی است، صف ندارد و معمولاً از جلسه‌ی خصوصی بدون بازپرداخت کم‌هزینه‌تر است.",
            'برای پرداخت از فرانسه چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · قواعد")])
        + crisis("اگر در خطری",
                 f"در همه‌ی فرانسه {num('15')} (SAMU) و {num('112')} شماره‌های اورژانس‌اند. {num('3114')} خط ملی پیشگیری از خودکشی است، رایگان و شبانه‌روزی. "
                 f"SOS Amitié با {num('09 72 39 40 50')} برای حرف زدن.")
        + f'    {src([(FR_3114, "sante.fr، ۳۱۱۴"), (FR_LINES, "sante.fr، خطوط کمک")])}\n'
        + reading("درباره‌ی فرانسه", [
            ("/blog/titre-de-sejour-renewal-stress/", "استرس تمدید اقامت فرانسه: وقتی هر سال پرونده‌ات را از نو می‌سازی"),
            ("/blog/family-counseling-iranians-abroad/", "مشاوره خانواده برای ایرانیان خارج از کشور: وقتی نقش‌ها در خانه جابه‌جا می‌شوند"),
            ("/blog/culture-shock-after-immigration/", "شوک فرهنگی بعد از مهاجرت: مراحلش، غافلگیری‌ها و راه سازگاری"),
        ])
        + others("کشورهای نزدیک", [("/cities/paris/", "پاریس"), ("/countries/belgium/", "بلژیک"), ("/countries/switzerland/", "سوئیس"), ("/countries/italy/", "ایتالیا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "saeedeh-izadi", "azin-fathi"]

fa = {
    "path": "countries/france/index.html",
    "description": "روانشناس ایرانی در فرانسه: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی از هر شهر. تمدید اقامت ۱۱۷ روزه، Mon soutien psy بدون نسخه، خط ۳۱۱۴ و صفحه‌ی پاریس. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای فرانسه",
    "tagline": "از منطقه‌ی ۱۵ پاریس تا تولوز، یک زبان.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، روانشناس بالینی و درمانگر کودک. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [1, 2, 4],
    "faq_h2": "پرسش‌های ایرانی‌های فرانسه",
    "faqs": [
        {"q": "Assurance Maladie هزینه‌ی جلسه را می‌دهد؟",
         "a": "نه، چون درمانگرهای نیک‌مایند پروانه‌ی ایران را دارند و جزو Mon soutien psy نیستند. اگر mutuelle یا کارفرما مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم."},
        {"q": "از فرانسه چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت فرانسه هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از فرانسه پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت یورویی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "دانشجو هستم؛ تخفیف دارید؟",
         "a": "بله. جزئیات تخفیف دانشجویی را در واتس‌اپ می‌گوییم."},
        {"q": "روانپزشک شما می‌تواند دارو بنویسد؟",
         "a": "نسخه‌ی داروخانه‌ی فرانسه باید از پزشک دارای مجوز در فرانسه یا اتحادیه‌ی اروپا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
    ],
    "cta": {"eb": "از فرانسه", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و کجای فرانسه‌ای؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page France (EN)"
en_sections = (
    section("city", head(
        "France",
        "Farsi-speaking therapists across France",
        "From Paris, Lyon, Toulouse, Marseille or anywhere else in France, NikMind offers 45-minute online sessions in Farsi or English, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "INSEE's census counted about <b>21,300</b> Iranian-born immigrants in France in 2017, a smaller community than in Germany or the UK but one with deep roots in the post-1979 exile. "
            "Campus France counted 2,671 Iranian students in 2022–23, up 36% in five years, 60% of them women.",
            'Our <a href="/en/cities/paris/">Paris page</a> looks at both the older exile families and the newer arrivals.',
        ])
        + f'    {src([(FR_INSEE, "INSEE, census"), (FR_STUD, "Campus France: Iran")])}\n',
        comment="COUNTRY: FRANCE")
    + section("country-rules", head(
        "The same everywhere in France",
        "Slower renewals, easier access to psychologists",
        None)
        + cards([
            card("117 days to renew", [
                "The rights ombudsman's 2026 report gives an average of 117 days to process a residence permit renewal in 2025, up from 58 in 2019. Foreigners' rights made up 41% of all complaints it received in 2025."],
                n=1, lang="en", sources=[(FR_DDD, "Défenseur des droits, 2026")]),
            card("Mon soutien psy, no prescription", [
                "Since May 2025 you no longer need a doctor's referral for Mon soutien psy, which reimburses up to 12 sessions a year with participating psychologists. Worth using if you're comfortable in French."],
                n=2, lang="en", sources=[(FR_PSY, "info.gouv.fr")]),
            ours_card("Therapy with NikMind from France", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Mon soutien psy doesn't apply. "
                "Sessions are in your language, with no queue, and usually cost less than an unreimbursed private session.",
                'There are several ways to pay from France; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"Across France, {num('15')} (SAMU) and {num('112')} are the emergency numbers. {num('3114')} is the national suicide prevention line, free and 24/7. SOS Help answers in English on {num('01 46 21 46 46')}.")
        + f'    {src([(FR_3114, "sante.fr: 3114"), (FR_LINES, "sante.fr: helplines")])}\n'
        + reading("About France", [
            ("/en/blog/titre-de-sejour-renewal-stress/", "Titre de Séjour Renewal Stress: Rebuilding Your File Every Year"),
            ("/en/blog/culture-shock-after-immigration/", "Culture Shock After Moving Abroad: Stages, Surprises and How to Adjust"),
        ], lang="en")
        + others("Nearby", [("/en/cities/paris/", "Paris"), ("/en/countries/belgium/", "Belgium"), ("/en/countries/switzerland/", "Switzerland"), ("/en/countries/italy/", "Italy"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/france/index.html",
    "description": "Farsi-speaking therapists for Iranians across France: 45-minute online sessions in Farsi or English from any city. 117-day permit renewals, Mon soutien psy without a prescription, the 3114 line and a Paris page. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from anywhere in France",
    "tagline": "From the 15th arrondissement to Toulouse, one language.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "A psychotherapist, clinical psychologists and a child therapist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [1, 2, 4],
    "faq_h2": "Questions from Iranians in France",
    "faqs": [
        {"q": "Will Assurance Maladie pay for sessions?",
         "a": "No. NikMind's therapists are licensed in Iran and aren't part of Mon soutien psy. If your mutuelle or employer asks, we can write a letter and session certificates."},
        {"q": "What time are sessions from France?",
         "a": "Whenever suits you. When you book, we set the session in French time."},
        {"q": "How do I pay from France?",
         "a": "There are several ways: euros, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can your psychiatrist prescribe medication?",
         "a": "A prescription filled in France has to come from a doctor licensed in France or the EU. Our psychiatrist can assess you and write an English report for your own doctor."},
    ],
    "cta": {"eb": "From France", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and where in France you are. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
