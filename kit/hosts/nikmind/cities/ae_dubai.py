from me_common import *

S = "صفحه شهر دبی"
fa_sections = (
    section("city", head(
        "دبی · امارات",
        "روانشناس ایرانی در دبی، بیرون از حلقه‌ای که همه همدیگر را می‌شناسند",
        "از دبی می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ با درمانگری که در تهران کار می‌کند و در جمع ایرانی دبی نیست. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("از بستکیه تا امروز", [
                "محله‌ی قدیمی بستکیه (الفهیدی امروز) را اوایل قرن بیستم تاجرهایی از بستک ساختند. "
                "پژوهشی در International Migration Review جمعیت ایرانی‌های امارات را حدود ۵۰۰ هزار نفر برآورد کرده، پنجمین گروه بزرگ خارجی‌ها، که بیشترشان در دبی‌اند. "
                "آمار رسمی تازه‌ای به تفکیک ملیت منتشر نمی‌شود."],
                icon="i-users", sources=[(DXB_BASTAKIYA, "Lonely Planet"), (AE_IMR, "Worrall و Saleh، International Migration Review")]),
        ])
        + clock_block("Asia/Dubai", "دبی"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-privacy", head(
        "جامعه‌ی نزدیک",
        "وقتی حسابدارت، مدرسه‌ی بچه‌ها و صاحبخانه همه خانواده‌ات را می‌شناسند",
        None)
        + prose([
            "جمع ایرانی دبی قدیمی و به هم پیوسته است. همین نزدیکی کمک می‌کند کار پیدا کنی و بچه‌ها دوست داشته باشند، "
            "ولی وقتی پای اختلاف زناشویی، افسردگی یا مشکل یکی از بچه‌ها وسط باشد، همین نزدیکی سنگین می‌شود. "
            "خیلی‌ها کمک نمی‌گیرند چون نمی‌خواهند در جمع کسی بپرسد «تو را آنجا دیدم».",
            "جلسه‌ی آنلاین با درمانگری که بیرون از این حلقه است این نگرانی را کم می‌کند. پرونده و یادداشت‌ها فقط پیش درمانگر است و جلسه‌ها ضبط نمی‌شوند.",
        ])
        + topics([
            topic("i-users", "tone-mint", "اختلافی که نمی‌خواهی کسی بفهمد",
                  "زوج‌درمانی آنلاین، بدون اینکه کسی از جمع دوستان در جریان باشد.",
                  f"{S} · زوج", "زوج‌درمانی", read=blog("marriage-counseling-iranians-abroad")),
            topic("i-baby", "tone-sand", "بچه‌ای که میان دو فرهنگ بزرگ می‌شود",
                  "مدرسه‌ی بین‌المللی، خانه‌ی ایرانی و شهری که هیچ‌کدام را کامل نمی‌پذیرد. درمانگرهای کودک ما با پدر و مادر هم کار می‌کنند.",
                  f"{S} · کودک", "کودک و نوجوان", read=blog("bilingual-children")),
        ]),
        cls="section bg-fade-down")
    + section("city-work", head(
        "اقامتی که به کار بسته است",
        "اگر کار برود، اقامت هم می‌رود",
        None)
        + steps([
            ("مهلت بعد از لغو ویزا",
             "وقتی ویزای کاری لغو می‌شود، بسته به نوع اقامت بین ۳۰ روز تا شش ماه فرصت داری کار تازه پیدا کنی یا از امارات بروی. "
             "بیمه‌ای که کارفرما داده در دبی فقط تا ۳۰ روز بعد از لغو یا تا وقت خروجت فعال می‌ماند."),
            ("کاری که نمی‌شود ولش کرد",
             "برای خیلی‌ها همین قاعده یعنی ساعت‌های طولانی، تعطیلات نرفته و کوتاه نیامدن در برابر مدیری که آزارت می‌دهد. خستگی‌ای که سال‌ها جمع شده گاهی خودش را با بی‌خوابی و زودرنجی نشان می‌دهد."),
            ("خبری که به خانواده نمی‌دهی",
             "از دست دادن کار در دبی فقط یک مسئله‌ی مالی نیست؛ پای اقامت بچه‌ها و قسط خانه هم وسط است. خیلی‌ها هفته‌ها به کسی نمی‌گویند. لازم نیست این را هم تنها نگه داری."),
        ])
        + f'    {src([(AE_GRACE, "Gulf News، مهلت بعد از لغو اقامت"), (AE_GRACE_INS, "Gulf News، بیمه در مهلت")])}\n'
        + topics([
            topic("i-briefcase", "tone-coral", "فرسودگی کاری",
                  "وقتی کار، اقامت و زندگی به هم گره خورده‌اند و استراحت حس عقب افتادن می‌دهد.",
                  f"{S} · کار", "درمان فردی", read=blog("work-stress-in-dubai")),
        ]))
    + section("city-help", head(
        "کمک در دبی",
        "راه‌های محلی و جلسه‌ی فارسی",
        None)
        + cards([
            card("بیمه و خط اطمینان", [
                "از ۱۴۰۰ بیمه‌ی پایه‌ی دبی هم روانپزشکی و سلامت روان را تا سقف مشخصی پوشش می‌دهد. "
                f"خط رایگان اطمئن ({num('800506')}) که از اسفند ۱۴۰۴ راه افتاده، هر روز از ۹ صبح تا نیمه‌شب به عربی و انگلیسی جواب می‌دهد."],
                icon="i-stethoscope", sources=[(DXB_EBP, "Khaleej Times، ۱۴۰۰"), (DXB_ITMAEN, "دفتر رسانه‌ای دبی، اسفند ۱۴۰۴"), (DXB_ITMAEN_HOURS, "GOV.UK")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ بیمه‌ی امارات هزینه را نمی‌دهد. "
                "ولی به فارسی حرف می‌زنی، کسی از جمع ایرانی دبی درمانگرت نیست و جلسه معمولاً از جلسه‌ی خصوصی بی‌پوشش در دبی ارزان‌تر است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با آمبولانس ({num('998')}) یا پلیس ({num('999')}) تماس بگیر یا به اورژانس بیمارستان برو. "
                 f"خط ملی ({num('800 4673')}) را هم می‌شود تماس گرفت یا در واتس‌اپ پیام داد.")
        + f'    {src([(AE_EMERGENCY, "TherapyRoute، شماره‌های امارات"), (AE_HOPE, "Emirates 24|7، مهر ۱۴۰۵")])}\n'
        + reading("برای خواندن", [
            blog("work-stress-in-dubai"),
            blog("marriage-counseling-iranians-abroad"),
            blog("family-counseling-iranians-abroad"),
        ])
        + near("dubai", ["ae", "tr", "am"], "شهرهای دیگر امارات و کشورهای نزدیک"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "mohammadreza-mohseni", "fariba-kamali", "elham-shariati", "hani-rahimi"]

fa = {
    "path": "cities/dubai/index.html",
    "description": "روانشناس ایرانی در دبی: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی با درمانگری بیرون از جمع ایرانی دبی. برای اختلاف زوج‌ها، بچه‌های میان دو فرهنگ و فرسودگی کاری وقتی اقامت به کار بسته است. خط 800506، گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از دبی",
    "tagline": "در شهری که همه همدیگر را می‌شناسند، جایی برای حرف زدن بیرون از جمع.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند و ضبط نمی‌شوند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای رابطه، فرسودگی و بچه‌ها",
                   "p": "زوج‌درمانگر، درمانگر تحلیلی، روان‌درمانگر کودک و دکترای روانشناسی بالینی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 1, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از دبی",
    "faqs": [
        {"q": "از دبی چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت دبی هماهنگ می‌کنیم."},
        {"q": "کسی از جلسه‌ی من باخبر می‌شود؟",
         "a": "نه. جلسه‌ها ضبط نمی‌شوند و پرونده و یادداشت‌ها فقط پیش درمانگر است. درمانگر در دبی زندگی نمی‌کند و از جمع ایرانی آنجا نیست."},
        {"q": "بیمه‌ی من در دبی هزینه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه یا کارفرما نامه یا گواهی جلسه خواست، می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "من و همسرم ساعت کاری متفاوتی داریم؛ زوج‌درمانی چطور برگزار می‌شود؟",
         "a": "آنلاین. می‌توانید کنار هم بنشینید یا هر کدام از جای خودتان وصل شوید؛ وقت جلسه را با برنامه‌ی هر دو هماهنگ می‌کنیم."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از دبی", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در دبی چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Dubai (EN)"
en_sections = (
    section("city", head(
        "Dubai · UAE",
        "A Farsi-speaking therapist in Dubai, outside the circle",
        "From anywhere in Dubai, NikMind offers 45-minute online sessions in Farsi or English with a therapist who lives in Tehran, not in your community. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Iranian merchants from Bastak built the old Bastakiya quarter in the early 1900s, and a study in the International Migration Review put the Iranian community "
            "in the UAE at around 500,000, most of them in Dubai. Plenty of people reading this were born here, went to international schools here, and still hold a residence visa rather than a passport.",
            "Growing up Iranian in Dubai can mean speaking English at work, Farsi at home and Arabic at the bank, and not being fully 'from' anywhere. "
            "It can also mean a community where everyone knows your parents. That's often exactly why people look for a therapist outside it.",
        ])
        + f'    {src([(DXB_BASTAKIYA, "Lonely Planet"), (AE_IMR, "Worrall and Saleh, International Migration Review")])}\n'
        + clock_block("Asia/Dubai", "Dubai", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "What comes up in Dubai",
        "Work, visas and family",
        None)
        + topics([
            topic("i-briefcase", "tone-coral", "When the job holds the visa",
                  "If a work visa is cancelled you have between 30 days and six months, depending on the visa type, to find new work or leave. That rule shapes how hard people push themselves.",
                  f"{E} · work", "Individual Therapy", lang="en", read=blog("work-stress-in-dubai", "en")),
            topic("i-users", "tone-mint", "Couples and two cultures",
                  "Mixed couples, or two Iranians raised in different places. Online couples sessions in Farsi or English.",
                  f"{E} · couples", "Couples Therapy", lang="en", read=blog("marriage-counseling-iranians-abroad", "en")),
        ])
        + f'    {src([(AE_GRACE, "Gulf News")])}\n'
        + cards([
            card("Local options", [
                f"Dubai's basic insurance plan has included mental health and psychiatry, up to a set limit, since 2021. "
                f"Itma'en ({num('800506')}), launched in March 2026, is free and answers daily from 9 am to midnight in Arabic and English."],
                icon="i-stethoscope", lang="en", sources=[(DXB_EBP, "Khaleej Times"), (DXB_ITMAEN, "Dubai Media Office"), (DXB_ITMAEN_HOURS, "GOV.UK")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so UAE insurance won't pay. "
                "Sessions aren't recorded, notes stay with your therapist, and nobody in your Dubai circle is on the other end."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger call {num('998')} (ambulance) or {num('999')} (police), or go to a hospital emergency department. "
                 f"The national line {num('800 4673')} takes calls and WhatsApp messages.")
        + f'    {src([(AE_EMERGENCY, "TherapyRoute"), (AE_HOPE, "Emirates 24|7")])}\n'
        + reading("More to read", [blog("work-stress-in-dubai", "en"), blog("bilingual-children", "en")], lang="en")
        + near("dubai", ["ae", "tr", "am"], "UAE and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/dubai/index.html",
    "description": "Farsi-speaking therapist in Dubai: 45-minute online sessions in Farsi or English with a therapist outside your community. For burnout when the job holds the visa, couples and growing up Iranian in Dubai. Itma'en 800506, first conversation free.",
    "h1_sub": "Online sessions in Farsi, from Dubai",
    "tagline": "In a city where everyone knows your family, a place to talk outside it.",
    "subtitle": "Video sessions of 45 minutes, never recorded. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for couples, burnout and families",
                   "p": "A couples therapist, an analytic therapist, a child therapist and a PhD clinical psychologist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 1, 3],
    "faq_h2": "Common questions from Dubai",
    "faqs": [
        {"q": "What times can I book from Dubai?",
         "a": "Whenever suits you. When you book, we set the session in Dubai time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Will anyone find out I'm in therapy?",
         "a": "No. Sessions aren't recorded and your file and notes stay with your therapist, who doesn't live in Dubai."},
        {"q": "Will my insurance pay?",
         "a": "Usually not, because NikMind's therapists are licensed in Iran. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Tell us and we'll switch you to someone else, free. A refund for a session you weren't happy with goes through within 72 hours."},
    ],
    "cta": {"eb": "From Dubai", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Dubai. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
