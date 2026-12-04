from eu_common import *

S = "صفحه شهر میلان"
fa_sections = (
    section("city", head(
        "میلان · ایتالیا",
        "روانشناس ایرانی در میلان، وقتی هر امتحان سرنوشت اقامتت را هم تعیین می‌کند",
        "از میلان می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون صف و به زبان خودت، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
        eyebrow_icon="i-map-pin")
        + prose([
            "به نوشته‌ی Il Foglio با استناد به Istat، حدود ۲٬۸۰۰ ایرانی در خود شهر میلان زندگی می‌کنند و در کل منطقه‌ی شهری بیش از ۳٬۵۰۰ نفر؛ نیمی از این جمع دانشجوست، بیشتر در پلی‌تکنیک. "
            "اگر بخواهی فارسی بشنوی، به گفته‌ی همان گزارش، چیتا استودی (Città Studi) جای مطمئنی است.",
            "یعنی جامعه‌ی ایرانی میلان جوان است و بیشترش زیر یک فشار مشترک زندگی می‌کند: درس به زبانی تازه، در گران‌ترین شهر ایتالیا، دور از خانواده.",
        ])
        + f'    {src([(MIL_COMM, "Il Foglio، تیر ۱۴۰۴")])}\n'
        + clock_block("Europe/Rome", "میلان"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-pressure", head(
        "از نگاه یک درمانگر",
        "سه گره‌ای که در جلسه‌های دانشجوهای میلان زیاد می‌بینیم",
        None)
        + steps([
            ("امتحانی که فقط نمره نیست",
             "برای تمدید permesso di soggiorno باید نشان بدهی امتحان پاس کرده‌ای؛ دست‌کم یک امتحان برای تمدید اول و دو امتحان برای تمدیدهای بعد. "
             "وقتی شکست در یک درس می‌تواند اقامت را به خطر بیندازد، اضطراب امتحان به وحشت تبدیل می‌شود و تمرکز را هم از بین می‌برد."),
            ("اتاقی که نصف بورسیه را می‌خورد",
             "طبق Immobiliare.it، میلان با میانگین ۷۰۴ یورو در ماه برای یک اتاق تکی هنوز گران‌ترین شهر ایتالیا برای دانشجوست. "
             "خیلی‌ها کار پاره‌وقت را کنار درس می‌گذارند و خواب و استراحت اولین چیزی است که حذف می‌شود."),
            ("«حق ندارم کم بیاورم»",
             "خانواده‌ای که با زحمت فرستاده، و خبرهایی که از ایران می‌رسد. احساس گناه از «خوش‌گذرانی در ایتالیا» گاهی اجازه نمی‌دهد دانشجو حتی خستگی‌اش را جدی بگیرد."),
        ])
        + f'    {src([(MIL_EXAMS, "دانشگاه میلان‑بیکوکا، تمدید اقامت"), (MIL_RENT, "Il Sole 24 Ore، به نقل از Immobiliare.it")])}\n'
        + cards([ours_card("جلسه‌ی فارسی با نیک‌مایند", [
            "درمانگرهای نیک‌مایند در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. برای دانشجوها تخفیف داریم و وقت جلسه را دور کلاس و کار تنظیم می‌کنیم. "
            '<a href="/blog/iranian-students-in-italy-stress/">بخوان: استرس دانشجویان ایرانی در ایتالیا</a>'],
            f"{S} · دانشجو")]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در میلان",
        "Telefono Amico، و ۱۱۲ برای خطر فوری",
        None)
        + cards([
            card("Telefono Amico Italia", [
                f"شماره‌ی ملی {num('02 2327 2327')} برای حرف زدن با یک داوطلب، به ایتالیایی. اگر نوشتن راحت‌تر است، WhatsApp {num('324 011 72 52')}."],
                icon="i-phone", sources=[(IT_AMICO, "TherapyRoute، خطوط بحران ایتالیا")]),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('112')} را بگیر. Telefono Amico با {num('02 2327 2327')} جواب می‌دهد.")
        + reading("برای خواندن", [
            ("/blog/iranian-students-in-italy-stress/", "استرس دانشجویان ایرانی در ایتالیا: بورسیه، اقامت و زبانی که هنوز جا نیفتاده"),
            ("/blog/imposter-syndrome-international-students/", "سندرم ایمپاستر در دانشجویان ایرانی"),
            ("/blog/loneliness-after-immigration/", "تنهایی بعد از مهاجرت: چرا سراغت می‌آید و چه کمکی می‌کند"),
        ])
        + near("milan", ["it", "fr"], "ایتالیا و کشورهای نزدیک"))
)

PICK = ["meysam-nikdanesh", "mohammadhossein-farvardin", "zahra-asl-soleimani", "nima-khazri", "sareh-askari"]

fa = {
    "path": "cities/milan/index.html",
    "description": "روانشناس ایرانی در میلان: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی برای دانشجوهای پلی‌تکنیک و دیگر دانشگاه‌ها؛ اضطراب امتحان و تمدید اقامت، اجاره‌ی سنگین و احساس گناه. تخفیف دانشجویی و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از میلان",
    "tagline": "درس، اقامت و دلتنگی؛ لازم نیست هر سه را تنها حمل کنی.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای اضطراب، فرسودگی و تنهایی",
                   "p": "روان‌درمانگرهای EFT و ACT، روانشناس‌های بالینی و روانپزشک. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [2, 3, 4],
    "faq_h2": "پرسش‌های رایج دانشجوها و ایرانی‌های میلان",
    "faqs": [
        {"q": "از میلان چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد؛ بین کلاس، بعد از کار یا آخر شب. موقع رزرو، وقت جلسه را با ساعت میلان هماهنگ می‌کنیم."},
        {"q": "تخفیف دانشجویی چطور است؟",
         "a": "برای دانشجوها تخفیف داریم و جزئیاتش را در واتس‌اپ می‌گوییم. گفت‌وگوی ۲۰ دقیقه‌ای اول هم برای همه رایگان است."},
        {"q": "قبل از امتحان آن‌قدر مضطربم که نمی‌توانم درس بخوانم؛ چند جلسه لازم است؟",
         "a": "بستگی دارد. برای اضطراب امتحان معمولاً چند جلسه‌ی متمرکز کمک می‌کند تکنیک‌هایی دستت بیاید؛ اگر پشتش مسئله‌ی عمیق‌تری باشد، درمانگر با تو مسیر را تنظیم می‌کند."},
        {"q": "دانشگاه برای پرونده یا تمدید، گواهی جلسه می‌خواهد؛ می‌نویسید؟",
         "a": "بله، نامه و گواهی جلسه می‌نویسیم. پذیرفتنش با خود دانشگاه یا اداره است."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از میلان", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو بین درس و اقامت و خانواده چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با دانشجوها زیاد کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Milan (EN)"
en_sections = (
    section("city", head(
        "Milan · Italy",
        "A Farsi-speaking therapist in Milan, where every exam also counts for your permit",
        "Anywhere in Milan, NikMind offers 45-minute online sessions in Farsi or English, with no queue, at a time that fits around classes and work. "
        "The first 20-minute conversation is free and students get a discount.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("A young community", [
                "Il Foglio, citing Istat, counts about 2,800 Iranians in the city of Milan and more than 3,500 in the metropolitan area, half of them students, mostly at the Politecnico. Città Studi is where you'll hear Farsi."],
                n=1, lang="en", sources=[(MIL_COMM, "Il Foglio, June 2025")]),
            card("Exams that decide more than grades", [
                "To renew a student permesso di soggiorno you need proof of passing at least one exam for the first renewal and two for later ones. "
                "When a failed exam can threaten your right to stay, ordinary exam nerves can turn into something that stops you studying at all."],
                n=2, lang="en", sources=[(MIL_EXAMS, "University of Milano-Bicocca")]),
            card("Italy's most expensive room", [
                "Immobiliare.it puts the average single room in Milan at 704 euros a month, still the highest in Italy. Part-time jobs and sleep are usually what give."],
                n=3, lang="en", sources=[(MIL_RENT, "Il Sole 24 Ore, citing Immobiliare.it")]),
        ])
        + clock_block("Europe/Rome", "Milan", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Milan",
        "Telefono Amico, and 112 in an emergency",
        None)
        + topics([
            topic("i-heart", "tone-powder", "Exam anxiety and burnout",
                  "Focused sessions to get through exam season, and longer work if something deeper sits underneath.",
                  f"{E} · students", "Individual Therapy",
                  read=("/en/blog/iranian-students-in-italy-stress/", "Read: Iranian Students in Italy Stress"), lang="en"),
            topic("i-users", "tone-mint", "Far from family",
                  "Guilt about the money your family sends, worry about news from home, and no one nearby who gets it.",
                  f"{E} · family", "Individual Therapy",
                  read=("/en/blog/homesickness-family-after-immigration/", "Read: Homesickness Abroad"), lang="en"),
        ])
        + cards([
            card("Telefono Amico Italia", [
                f"National line {num('02 2327 2327')} (Italian), or WhatsApp {num('324 011 72 52')}."],
                icon="i-phone", lang="en", sources=[(IT_AMICO, "TherapyRoute: Italy crisis lines")]),
            ours_card("Sessions with NikMind", [
                "Our therapists are based in Tehran and licensed by Iran's Psychology and Counselling Organization or Medical Council. Students get a discount, and we'll schedule around your timetable."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. Telefono Amico answers on {num('02 2327 2327')}.")
        + reading("More to read", [
            ("/en/blog/iranian-students-in-italy-stress/", "Iranian Students in Italy Stress: Scholarships, Permits and Burnout"),
            ("/en/blog/imposter-syndrome-international-students/", "Imposter Syndrome International Students Feel"),
        ], lang="en")
        + near("milan", ["it", "fr"], "Italy and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/milan/index.html",
    "description": "Farsi-speaking therapist in Milan: 45-minute online sessions in Farsi or English for Politecnico and other students; exam anxiety tied to permit renewals, Italy's highest rents and guilt about family. Student discount, first conversation free.",
    "h1_sub": "Online sessions in Farsi, from Milan",
    "tagline": "Studies, permit, homesickness. You don't have to carry all three alone.",
    "subtitle": "Video sessions of 45 minutes. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for anxiety, burnout and loneliness",
                   "p": "EFT and ACT psychotherapists, clinical psychologists and a psychiatrist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [2, 3, 4],
    "faq_h2": "Common questions from students in Milan",
    "faqs": [
        {"q": "What times can I book from Milan?",
         "a": "Whenever suits you: between classes, after work or late evening. When you book, we set the session in Milan time."},
        {"q": "How does the student discount work?",
         "a": "Students get a discount; we'll give you the details on WhatsApp. The first 20-minute conversation is free for everyone."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can you write a letter for my university?",
         "a": "Yes, we can write letters and session certificates. Whether they're accepted is up to the university or office."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Say so and we'll match you with another therapist at no charge. Refunds for a session you weren't happy with are processed within 72 hours."},
    ],
    "cta": {"eb": "From Milan", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy between studies, permits and family. We'll suggest a therapist who works a lot with students."},
}

PAGES = [fa, en]
