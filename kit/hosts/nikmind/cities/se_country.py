from nord_common import *

S = "صفحه کشور سوئد"

fa_sections = (
    section("city", head(
        "سوئد",
        "روانشناس ایرانی در سوئد، برای ۸۷ هزار نفر و چند قانون تازه",
        "از استکهلم، گوتنبرگ، مالمو، اوپسالا یا هر شهر کوچک‌تری در سوئد می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ "
        "بدون ارجاع vårdcentral، به فارسی یا انگلیسی، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + prose([
            "طبق آمار SCB، آخر ۲۰۲۵ در سوئد <b>۸۷٬۲۹۲</b> نفر متولد ایران زندگی می‌کردند. بیشترشان در سه استان‌اند: استکهلم ۳۲٬۸۵۲، وسترا گوتالاند ۲۱٬۲۸۹ و اسکونه ۹٬۰۹۴؛ اوپسالا هم ۴٬۰۵۱ نفر دارد.",
            'برای سه شهر صفحه‌ی جدا داریم: <a href="/cities/stockholm/">استکهلم</a> (پدر و مادرهایی که پیر می‌شوند و اجازه‌های کاری که تمدید می‌شوند)، '
            '<a href="/cities/gothenburg/">گوتنبرگ</a> (بزرگ‌ترین جمع ایرانی یک کمون سوئد) و <a href="/cities/malmo/">مالمو</a> (زندگی دو طرف پل). برای بقیه‌ی سوئد، همین صفحه.',
        ])
        + f'    {src([(SCB_2025, "SCB، جدول TAB6646، پایان ۲۰۲۵")])}\n',
        comment="COUNTRY: SWEDEN")
    + section("country-rules", head(
        "۱۴۰۵ در سوئد",
        "سالی که قواعد ماندن سخت‌تر شد",
        "سه تغییر امسال روی زندگی خیلی از ایرانی‌های سوئد اثر گذاشته. هیچ‌کدام موضوع روان‌درمانی نیست، ولی هر سه را بارها در جلسه‌ها می‌شنویم؛ چون هر سه انتظار را طولانی‌تر کرده‌اند.")
        + cards([
            card("شهروندی: از پنج سال به هشت سال", [
                "از ۱۶ خرداد ۱۴۰۵ حداقل اقامت برای درخواست شهروندی سوئد از پنج سال به هشت سال رسیده و شرط درآمد کافی هم اضافه شده است. "
                "این قاعده بدون دوره‌ی گذار اجرا شد؛ یعنی پرونده‌هایی هم که پیش از آن داده شده بودند و هنوز جواب نگرفته بودند، با قاعده‌ی تازه بررسی می‌شوند. شرط دانستن زبان سوئدی و شناخت جامعه هم اضافه شده و آزمون زبانش حداکثر تا مهر ۱۴۰۶ راه می‌افتد.",
                "برای کسی که سال‌ها روزشماری کرده، این یعنی برگشتن به خانه‌ی اول. ناامیدی‌ای که از این‌جا می‌آید واقعی است و ارزش حرف زدن دارد."],
                n=1, sources=[(SE_CITIZEN, "Migrationsverket، اردیبهشت ۱۴۰۵"), (SE_CITIZEN_TEST, "Riksdagen")]),
            card("آوردن خانواده، با شرط‌های بیشتر", [
                "از ۹ مهر ۱۴۰۵ شرط تأمین مالی برای آوردن همسر و خانواده سخت‌تر شده و برای تمدید هم حساب می‌شود؛ کسی که خودش اقامت موقت دارد، اصولاً باید دست‌کم دو سال در سوئد اقامت داشته باشد."],
                n=2, sources=[(SE_FAMILY, "Riksdagen، مرداد ۱۴۰۵")]),
            card("اجازه‌ی کار، با حقوق بالاتر", [
                "حداقل حقوق برای اجازه‌ی کار از ۱۱ خرداد ۱۴۰۵ به ۹۰ درصد میانه‌ی حقوق سوئد رسید و از ۱۱ آذر برای تمدیدها هم اجرا می‌شود."],
                n=3, sources=[(SE_WORK_RENEW, "Migrationsverket")]),
        ])
        + cards([
            card("vårdcentral و 1177", [
                f"در سوئد معمولاً اول به vårdcentral می‌روی یا با {num('1177')} تماس می‌گیری. طبق قانون vårdgaranti باید ظرف سه روز در مراقبت اولیه ارزیابی شوی و نوبت اول متخصص حداکثر ۹۰ روز طول بکشد؛ "
                "در عمل گاهی بیشتر طول می‌کشد؛ مثلاً در Östergötland در مارس ۲۰۲۵، ۳۸ درصدِ کسانی که در صف بودند بیش از ۹۰ روز برای اولین تماس با متخصص صبر کرده بودند. جلسه معمولاً به سوئدی است و گاهی با مترجم."],
                icon="i-stethoscope", sources=[(SE_VARDGARANTI, "Socialstyrelsen"), (SE_WAIT_VF, "Vårdföretagarna، ۲۰۲۵")]),
            ours_card("جلسه با نیک‌مایند از سوئد", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند، پس region هزینه را نمی‌دهد. "
                "در عوض صف و مترجم در کار نیست و روانپزشک‌های ما در صورت نیاز برای پزشک خودت گزارش کتبی انگلیسی می‌نویسند.",
                'از سوئد چند راه برای پرداخت داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
                f"{S} · قواعد"),
        ])
        + crisis("اگر در خطری",
                 f"در همه‌ی سوئد {num('112')} شماره‌ی اورژانس است. Mind Självmordslinjen با {num('90101')} و چت mind.se، و Hjälplinjen با {num('90390')}، هر دو شبانه‌روزی‌اند. "
                 f"برای این‌که بدانی کجا بروی، {num('1177')} را بگیر.")
        + f'    {src([(SE_MIND, "Mind"), (SE_LINES, "Karolinska Institutet")])}\n'
        + reading("درباره‌ی زندگی در سوئد", [
            ("/blog/dark-winter-sweden/", "زمستان تاریک سوئد و حال روحی: وقتی ساعت سه بعدازظهر شب می‌شود"),
            ("/blog/making-friends-in-sweden/", "دوست پیدا کردن در سوئد: وقتی دعوتی که منتظرش هستی نمی‌رسد"),
            ("/blog/regret-after-immigration/", "پشیمانی از مهاجرت: حس طبیعی یا زنگ خطر؟"),
        ])
        + others("شهرها و کشورهای نزدیک", [("/cities/stockholm/", "استکهلم"), ("/cities/gothenburg/", "گوتنبرگ"), ("/cities/malmo/", "مالمو"),
                                         ("/countries/norway/", "نروژ"), ("/countries/denmark/", "دانمارک"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "mohammad-ghazanfari", "zahra-rezazadeh", "sareh-askari", "azin-fathi"]

fa = {
    "path": "countries/sweden/index.html",
    "description": "روانشناس ایرانی در سوئد: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی یا انگلیسی از هر شهر. شهروندی هشت‌ساله، شرط‌های تازه‌ی خانواده و اجازه‌ی کار، vårdcentral و خط 90101، و صفحه‌های استکهلم، گوتنبرگ و مالمو.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای سوئد",
    "tagline": "انتظار طولانی‌تر شد؛ لازم نیست تنها منتظر بمانی.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، روانپزشک و روانکاو، و درمانگر کودک و نوجوان. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [1, 3, 4],
    "faq_h2": "پرسش‌های ایرانی‌های سوئد",
    "faqs": [
        {"q": "region یا بیمه هزینه‌ی جلسه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای نیک‌مایند پروانه‌ی ایران را دارند. اگر کارفرما یا بیمه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "از سوئد چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت سوئد هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از سوئد پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت یورویی یا دلاری، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "پرونده‌ی شهروندی‌ام با قانون تازه عقب افتاد و خیلی به‌هم ریخته‌ام؛ جلسه کمکی می‌کند؟",
         "a": "درباره‌ی خود پرونده نظر حقوقی نمی‌دهیم. ولی ناامیدی، خشم و حس معلق بودن بعد از چنین خبری موضوع جلسه است، و می‌شود کمک کرد که زندگی تا رسیدن جواب متوقف نماند."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که داروخانه‌ی سوئد قبول کند باید از پزشک دارای مجوز در سوئد یا اتحادیه‌ی اروپا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
    ],
    "cta": {"eb": "از سوئد", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و کجای سوئدی؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page Sweden (EN)"
en_sections = (
    section("city", head(
        "Sweden",
        "Farsi-speaking therapists across Sweden",
        "From Stockholm, Gothenburg, Malmö, Uppsala or a small town up north, NikMind offers 45-minute online sessions in Farsi or English with no referral, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "SCB counted 87,292 people born in Iran living in Sweden at the end of 2025, most of them in the Stockholm, Västra Götaland and Skåne regions. "
            'We have separate pages for <a href="/en/cities/stockholm/">Stockholm</a>, <a href="/en/cities/gothenburg/">Gothenburg</a> and <a href="/en/cities/malmo/">Malmö</a>; '
            "for everywhere else, this page is for you.",
        ])
        + f'    {src([(SCB_2025, "SCB, table TAB6646")])}\n',
        comment="COUNTRY: SWEDEN")
    + section("country-rules", head(
        "Sweden in 2026",
        "A year of longer waits",
        None)
        + cards([
            card("Citizenship after eight years", [
                "Since 6 June 2026 the main residence requirement for Swedish citizenship is eight years instead of five, with a new self-support requirement, and pending applications were moved onto the new rules. "
                "Knowledge of Swedish and Swedish society is now required too, with a language test due by October 2027 at the latest. If you'd been counting down, that can feel like being sent back to square one."],
                n=1, lang="en", sources=[(SE_CITIZEN, "Migrationsverket"), (SE_CITIZEN_TEST, "Riksdagen")]),
            card("Family and work permits", [
                "Stricter maintenance requirements for bringing family apply from 1 October 2026, and work permits now need a salary of at least 90% of the Swedish median, for renewals too since 2 December 2026."],
                n=2, lang="en", sources=[(SE_FAMILY, "Riksdagen"), (SE_WORK_RENEW, "Migrationsverket")]),
            ours_card("Therapy with NikMind from Sweden", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so your region won't pay. "
                "No queue, no interpreter, and English reports for your doctor from our psychiatrists if needed.",
                'There are several ways to pay from Sweden; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"Across Sweden, {num('112')} is the emergency number. Mind's suicide line ({num('90101')}) and Hjälplinjen ({num('90390')}) both answer around the clock; {num('1177')} tells you where to go.")
        + f'    {src([(SE_LINES_EN, "UNHCR Sweden"), (SE_LINES, "Karolinska Institutet")])}\n'
        + reading("About life in Sweden", [
            ("/en/blog/dark-winter-sweden/", "The Dark Winter Sweden Mood Slump: When Night Falls at 3 PM"),
            ("/en/blog/making-friends-in-sweden/", "Making Friends in Sweden: When the Invitation Never Comes"),
        ], lang="en")
        + others("Cities and nearby countries", [("/en/cities/stockholm/", "Stockholm"), ("/en/cities/gothenburg/", "Gothenburg"), ("/en/cities/malmo/", "Malmö"),
                                               ("/en/countries/norway/", "Norway"), ("/en/countries/denmark/", "Denmark"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/sweden/index.html",
    "description": "Farsi-speaking therapists for Iranians across Sweden: 45-minute online sessions in Farsi or English from any city. Eight-year citizenship, new family and work permit rules, Mind 90101, and pages for Stockholm, Gothenburg and Malmö.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Sweden",
    "tagline": "The waits got longer. You don't have to wait alone.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "Psychotherapists, a psychiatrist and psychoanalyst, and a child and adolescent therapist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [1, 3, 4],
    "faq_h2": "Questions from Iranians in Sweden",
    "faqs": [
        {"q": "Will my region or insurer pay for sessions?",
         "a": "Usually not, because NikMind's therapists are licensed in Iran. If your employer or insurer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What time are sessions from Sweden?",
         "a": "Whenever suits you. When you book, we set the session in Swedish time."},
        {"q": "How do I pay from Sweden?",
         "a": "There are several ways: euros or dollars, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can your psychiatrist prescribe for me?",
         "a": "A prescription a Swedish pharmacy will accept has to come from a doctor licensed in Sweden or the EU. Our psychiatrist can assess you and write an English report for your own doctor."},
    ],
    "cta": {"eb": "From Sweden", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and where in Sweden you are. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
