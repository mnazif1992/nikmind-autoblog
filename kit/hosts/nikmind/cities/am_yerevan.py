from me_common import *

S = "صفحه شهر ایروان"
fa_sections = (
    section("city", head(
        "ایروان · ارمنستان",
        "روانشناس ایرانی در ایروان، برای کسانی که کارشان را با خودشان آورده‌اند",
        "از ایروان می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ همان‌قدر نزدیک به خانه که با یک ساعت پرواز، و با اینترنتی که وسط جلسه قطع نمی‌شود. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "فروردین ۱۴۰۵ آگوس، به نقل از گزارشی در CivilNet، از «تبعیدی‌های دیجیتال» ایرانی در ایروان نوشت: برنامه‌نویس‌ها، طراح‌ها، فریلنسرها و شرکت‌هایی که دفترشان را از تهران به ایروان آوردند تا کارشان با مشتری خارجی قطع نشود. "
            "به گفته‌ی NetBlocks که در همان گزارش آمده، ایران تا آن زمان تقریباً یک‌سوم روزهای ۲۰۲۶ را بی‌اینترنت گذرانده بود. یکی از شرکت‌ها ده نفر از کارمندانش را با خانواده‌هایشان به ایروان آورده بود.",
            "همان گزارش می‌گوید برای خیلی‌ها ایروان «اتاق انتظار» است: جایی برای کار کردن تا ویزای اروپا برسد. برای بعضی دیگر، نزدیکی فرهنگی ارمنستان به ایران فکر ماندن را جدی کرده است.",
        ])
        + f'    {src([(AM_DIGITAL, "Agos، از گزارش CivilNet، فروردین ۱۴۰۵")])}\n'
        + clock_block("Asia/Yerevan", "ایروان"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-digital", head(
        "اینترنت این‌طرف، خانواده آن‌طرف",
        "آنچه در جلسه‌ها از ایروان می‌شنویم",
        None)
        + steps([
            ("حس گناه کسی که وصل است",
             "تو کار می‌کنی، پیام می‌دهی، قرارداد می‌بندی؛ پدر و مادر و دوستانت گاهی هفته‌ها در دسترس نیستند. این فاصله‌ی ناعادلانه، حتی وقتی تقصیر تو نیست، روی دوش آدم می‌ماند."),
            ("زندگی با چمدان نیمه‌باز",
             "اجاره‌ی کوتاه، ارمنی‌ای که یاد نمی‌گیری چون «شاید رفتیم»، و برنامه‌ای که هر ماه یک ماه عقب می‌افتد. انتظار وقتی طولانی شود، خودش تبدیل به سبک زندگی می‌شود."),
            ("کار بی‌مرز، روز بی‌مرز",
             "وقتی دفتر همان آپارتمان است و مشتری در منطقه‌ی زمانی دیگری، روز کاری تمامی ندارد. فرسودگی معمولاً آرام می‌آید و دیر دیده می‌شود."),
        ])
        + topics([
            topic("i-clock", "tone-sand", "انتظار و نامعلومی",
                  "اگر ایروان برایت ایستگاه است، می‌شود یاد گرفت در همین ایستگاه هم زندگی کرد.",
                  f"{S} · انتظار", "روان‌شناسی مهاجرت", read=blog("living-in-limbo-armenia")),
            topic("i-message", "tone-powder", "اضطراب خبر و بی‌خبری",
                  "وقتی از خانواده خبر نداری و هر خبر تازه خواب را می‌برد.",
                  f"{S} · خبر", "درمان فردی", read=blog("news-anxiety-iran-abroad")),
        ]),
        cls="section bg-fade-down")
    + section("city-students", head(
        "دانشجوهای پزشکی",
        "شش سال درس در زبانی دیگر",
        None)
        + prose([
            "دانشگاه علوم پزشکی دولتی ایروان در سال تحصیلی ۱۴۰۳–۱۴۰۴، ۱٬۱۰۶ دانشجوی خارجی داشت و ایرانی‌ها، بعد از هندی‌ها و اردنی‌ها، از گروه‌های اصلی‌شان‌اند. "
            "فشار امتحان، دوری از خانواده و نگرانی برای کار بعد از فارغ‌التحصیلی، برای دانشجوی پزشکی‌ای که زبان کلاس زبان خودش نیست، سنگین‌تر است.",
        ])
        + f'    {src([(AM_YSMU, "دانشگاه علوم پزشکی ایروان"), (AM_YSMU_IRAN, "Armenpress")])}\n'
        + topics([
            topic("i-graduation", "tone-mint", "فشار درس و امتحان",
                  "اگر خوابت به هم ریخته یا قبل از امتحان‌ها دچار حمله‌ی اضطراب می‌شوی، زودتر حرف بزن. دانشجوها تخفیف دارند.",
                  f"{S} · دانشجو", "درمان فردی", read=blog("moving-abroad-alone")),
        ]))
    + section("city-help", head(
        "کمک در ایروان",
        "خط‌های محلی به ارمنی است",
        None)
        + cards([
            card("خط حمایت عاطفی", [
                f"شهرداری ایروان و یک سازمان مردم‌نهاد خط رایگان {num('0800 00 900')} را راه انداخته‌اند؛ دوشنبه تا جمعه، ۹ صبح تا ۶ عصر، به ارمنی. "
                "این خط اورژانسی نیست و شبانه‌روزی هم نیست."],
                icon="i-phone", sources=[(AM_HOTLINE, "شهرداری ایروان"), (AM_LINES, "TherapyRoute")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. "
                "از ایروان، به فارسی و بدون واسطه، از همین هفته می‌توانی شروع کنی."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('112')} را بگیر؛ شماره‌ی واحد اورژانس ارمنستان از ۲۶ بهمن ۱۴۰۴ فعال است. "
                 "اورژانس بیمارستان هم بدون نوبت پذیرش می‌کند.")
        + f'    {src([(AM_112, "Armenpress"), (AM_LINES, "TherapyRoute")])}\n'
        + reading("برای خواندن", [
            blog("living-in-limbo-armenia"),
            blog("news-anxiety-iran-abroad"),
            blog("homesickness-family-after-immigration"),
        ])
        + near("yerevan", ["am", "tr", "ae"], "ارمنستان و کشورهای نزدیک"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "nima-khazri", "mohammadhossein-farvardin", "farimah-zare", "zahra-asl-soleimani"]

fa = {
    "path": "cities/yerevan/index.html",
    "description": "روانشناس ایرانی در ایروان: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی برای فریلنسرها و کارکنانی که کارشان را به ایروان آورده‌اند، دانشجوهای پزشکی و کسانی که منتظر قدم بعدی‌اند. خط 0800 00 900 و 112، گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از ایروان",
    "tagline": "یک ساعت پرواز تا خانه، ولی گاهی فرسنگ‌ها دور.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای انتظار، فرسودگی و فشار درس",
                   "p": "روان‌درمانگر، روان‌درمانگر EFT و ACT، روانشناس بالینی و دکترای روانشناسی بالینی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [2, 3, 1],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از ایروان",
    "faqs": [
        {"q": "از ایروان چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت ایروان هماهنگ می‌کنیم."},
        {"q": "فقط چند ماه اینجا هستم؛ شروع درمان منطقی است؟",
         "a": "بله. جلسه آنلاین است و اگر به شهر یا کشور دیگری رفتی، با همان درمانگر ادامه می‌دهی."},
        {"q": "خانواده‌ام در ایران است و گاهی اینترنت ندارند؛ جلسه‌ی خانوادگی ممکن است؟",
         "a": "اگر وصل باشند، بله؛ هر کدام از جای خودتان. اگر نه، می‌شود جلسه‌ها را با خودت شروع کرد و بعد آن‌ها را اضافه کرد."},
        {"q": "تخفیف دانشجویی چطور است؟",
         "a": "دانشجوها تخفیف دارند. در واتس‌اپ بپرس تا با کارت دانشجویی هماهنگ شود."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از ایروان", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در ایروان چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Yerevan (EN)"
en_sections = (
    section("city", head(
        "Yerevan · Armenia",
        "A Farsi-speaking therapist in Yerevan, for work that moved with you",
        "From Yerevan, NikMind offers 45-minute online sessions in Farsi or English at a time that suits you. "
        "The first 20-minute conversation is free and students get a discount.",
        eyebrow_icon="i-map-pin")
        + prose([
            "In March 2026 Agos, drawing on reporting by CivilNet, wrote about Iranian 'digital exiles' in Yerevan: developers, designers, freelancers and whole small companies "
            "that moved here to keep working for clients abroad. By then, NetBlocks said, Iran had spent nearly a third of 2026 without internet. "
            "For many, the report says, Yerevan is a waiting room before a European visa; for others, a place that feels close enough to stay.",
            "If you're Iranian-born but grew up elsewhere and came to Yerevan for work or with a partner, the mix can be odd: "
            "familiar food and music an hour's flight from Tehran, and a family that sometimes can't be reached at all.",
        ])
        + f'    {src([(AM_DIGITAL, "Agos via CivilNet, March 2026")])}\n'
        + clock_block("Asia/Yerevan", "Yerevan", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Yerevan",
        "Local lines are in Armenian",
        None)
        + topics([
            topic("i-briefcase", "tone-coral", "Burnout without walls",
                  "When the office is the flat and your clients are in another time zone, the working day never quite ends.",
                  f"{E} · work", "Individual Therapy", lang="en", read=blog("living-in-limbo-armenia", "en")),
            topic("i-graduation", "tone-mint", "Medical students",
                  "Yerevan State Medical University had 1,106 international students in 2024–25, with Iran among the main source countries. Six years of exams in another language is a lot.",
                  f"{E} · students", "Individual Therapy", lang="en"),
        ])
        + f'    {src([(AM_YSMU, "YSMU"), (AM_YSMU_IRAN, "Armenpress")])}\n'
        + cards([
            card("Emotional Support Hotline", [
                f"Free, run by an NGO with Yerevan Municipality: {num('0800 00 900')}, Monday to Friday, 9 am to 6 pm, in Armenian. It isn't an emergency line."],
                icon="i-phone", lang="en", sources=[(AM_HOTLINE, "Yerevan Municipality"), (AM_LINES, "TherapyRoute")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. "
                "Sessions are in Farsi or English, and if you move on from Yerevan you keep the same therapist."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. Call {num('112')}, Armenia's single emergency number since 15 February 2026, or go to a hospital emergency department; no appointment is needed.")
        + f'    {src([(AM_112, "Armenpress"), (AM_LINES, "TherapyRoute")])}\n'
        + reading("More to read", [blog("living-in-limbo-armenia", "en"), blog("news-anxiety-iran-abroad", "en")], lang="en")
        + near("yerevan", ["am", "tr", "ae"], "Armenia and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/yerevan/index.html",
    "description": "Farsi-speaking therapist in Yerevan: 45-minute online sessions in Farsi or English for remote workers and freelancers who moved their work to Yerevan, medical students and anyone waiting for the next step. 0800 00 900, 112, first conversation free.",
    "h1_sub": "Online sessions in Farsi, from Yerevan",
    "tagline": "An hour's flight from home, and sometimes a world away.",
    "subtitle": "Video sessions of 45 minutes. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for waiting, burnout and study pressure",
                   "p": "A psychotherapist, an EFT and ACT therapist, a clinical psychologist and a PhD clinical psychologist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [2, 3, 1],
    "faq_h2": "Common questions from Yerevan",
    "faqs": [
        {"q": "What times can I book from Yerevan?",
         "a": "Whenever suits you. When you book, we set the session in Yerevan time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "I'm only here for a few months. Is it worth starting?",
         "a": "Yes. Sessions are online, so if you move on you carry on with the same therapist."},
        {"q": "How does the student discount work?",
         "a": "Ask on WhatsApp and we'll confirm it with your student card."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Tell us and we'll switch you to someone else, free. A refund for a session you weren't happy with goes through within 72 hours."},
    ],
    "cta": {"eb": "From Yerevan", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Yerevan. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
