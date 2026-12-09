from de_common import *

S = "صفحه شهر دوسلدورف"
fa_sections = (
    section("city", head(
        "دوسلدورف · نوردراین‑وستفالن",
        "روانشناس ایرانی در دوسلدورف: برای تازه‌واردهایی که با تخصصشان آمده‌اند",
        "از دوسلدورف می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع و صف بیمه، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "دوسلدورف و کلن نیم ساعت از هم فاصله دارند، ولی جمع ایرانی‌شان یک‌جور نیست. در ۲۰۲۴ تعداد ساکنان با تابعیت ایرانی در کلن تقریباً ثابت ماند (۶٬۰۴۵ به ۶٬۰۸۵)، "
            "ولی در دوسلدورف از ۴٬۷۶۵ به ۵٬۱۱۰ رسید؛ حدود هفت درصد رشد در یک سال. یعنی در دوسلدورف سهم تازه‌واردها بیشتر است.",
            "مؤسسه‌ی اقتصاد آلمان (IW) هم دوسلدورف را از جاهایی می‌داند که شاغلان ایرانی در آن بیشتر از بقیه‌ی آلمان دیده می‌شوند. "
            "طبق همین گزارش، ۴۳٫۳ درصد شاغلان ایرانی آلمان مدرک دانشگاهی دارند؛ بیش از دو برابر میانگین شاغلان خارجی. خیلی‌ها با تخصصی آمده‌اند که هنوز باید اینجا ثابتش کنند.",
        ])
        + f'    {src([(NRW_POP, "IT.NRW، جمعیت خارجی ۲۰۲۳ و ۲۰۲۴"), (IW_PDF, "IW، اسفند ۱۴۰۴")])}\n'
        + clock_block("Europe/Berlin", "دوسلدورف"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-pro", head(
        "تخصص در صف",
        "وقتی شغلت در ایران اینجا هنوز شغل نیست",
        None)
        + cards([
            card("پزشک و پرستار، منتظر تأیید", [
                "طبق گزارش IW، حوزه‌ی بهداشت و درمان بیشترین سهم را در اشتغال ایرانی‌های آلمان دارد: ۱۱٫۲ درصد، تقریباً دو برابر سهم کل شاغلان خارجی. "
                "ولی راه رسیدن به مجوز طبابت (Approbation) طولانی است. گزارش دولت نوردراین‑وستفالن به پارلمان ایالتی می‌گوید رسیدن به سطح زبان لازم گاهی ماه‌ها یا سال‌ها طول می‌کشد و همین روند را کند می‌کند.",
                "کسی که در ایران سال‌ها طبابت کرده، در این فاصله کارآموز یا دستیار است. خستگی‌اش فقط از کار نیست؛ از این است که دیگر آن آدمی نیست که بود."],
                n=1, sources=[(IW_PDF, "IW-Kurzbericht ۱۹/۲۰۲۶"), (NRW_DOCTORS, "وزارت کار و بهداشت NRW، گزارش به پارلمان")]),
            card("مهندسی که از صفر شروع کرده", [
                "سابقه‌ی ده‌ساله در ایران، و حالا جلسه‌هایی که نیمی از آن‌ها را به خاطر سرعت آلمانی همکارها از دست می‌دهی. "
                "برای خیلی‌ها این اولین بار است که خودشان را «کم» حس می‌کنند و نمی‌دانند با این حس چه کنند. "
                '<a href="/blog/stress-learning-german/">بخوان: فشار یادگیری زبان آلمانی</a>'],
                n=2),
            card("همسری که با برنامه‌ی دیگری آمده بود", [
                "یکی برای کار آمده و هر روز در محیط آلمانی است؛ دیگری در خانه منتظر کلاس زبان یا تأیید مدرکش. این عدم تقارن، اگر درباره‌اش حرف زده نشود، رابطه را فرسوده می‌کند. "
                '<a href="/blog/marriage-counseling-iranians-abroad/">بخوان: زوج‌درمانی آنلاین به فارسی</a>'],
                n=3),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در دوسلدورف",
        "اورژانس شبانه‌روزی و خطی که از ۱۳۳۸ جواب می‌دهد",
        None)
        + cards([
            card("اورژانس LVR-Klinikum Düsseldorf", [
                f"اورژانس روان‌پزشکی شبانه‌روزی است: {num('0211 922-0')}. در ساعت اداری، خدمات روان‌پزشکی‑اجتماعی اداره‌ی بهداشت شهر هم رایگان و محرمانه مشاوره و ارجاع می‌دهد: {num('0211 89-95391')}."],
                icon="i-stethoscope", sources=[(DUS_HELP, "دانشگاه هاینریش هاینه، کمک شبانه‌روزی")]),
            card("Telefonseelsorge Düsseldorf", [
                f"از ۱۹۵۹ کار می‌کند و سالی حدود ۱۵ هزار تماس و گفت‌وگو دارد. شبانه‌روزی و رایگان: {num('0800 111 0 111')}."],
                icon="i-phone", sources=[(DUS_TS, "ddorf-aktuell"), (TS_DE, "Hamburg.de")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "اینجا لازم نیست مدرکت را ثابت کنی. درمانگرهای ما با پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران از تهران جلسه می‌گیرند؛ "
                "Krankenkasse این جلسه‌ها را نمی‌پردازد، ولی هزینه‌شان معمولاً زیر نرخ درمانگر خصوصی در دوسلدورف است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('112')} تماس بگیر یا به اورژانس LVR-Klinikum برو.")
        + reading("برای خواندن", [
            ("/blog/stress-learning-german/", "فشار یادگیری زبان آلمانی: وقتی در زبان تازه حس می‌کنی دوباره بچه شده‌ای"),
            ("/blog/marriage-counseling-iranians-abroad/", "مشاوره ازدواج برای ایرانیان خارج از کشور: زوج‌درمانی آنلاین به فارسی"),
            ("/blog/culture-shock-germany/", "شوک فرهنگی در آلمان: چیزهایی که ایرانی‌ها را غافلگیر می‌کند و اثرش روی روان"),
        ])
        + de_others("dusseldorf"))
)

PICK = ["meysam-nikdanesh", "mohammad-ghazanfari", "fatemeh-shabani", "hadis-negahdari", "mohammadreza-mohseni"]

fa = {
    "path": "cities/dusseldorf/index.html",
    "description": "روانشناس ایرانی در دوسلدورف: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و صف بیمه. برای پزشک و متخصص تازه‌وارد در صف تأیید مدرک، فشار زبان و رابطه. اورژانس LVR و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از دوسلدورف",
    "tagline": "تخصصت سر جایش است، حتی وقتی هنوز تأیید نشده.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع نمی‌خواهد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای شروع دوباره",
                   "p": "روانشناس‌های بالینی، روانشناس سلامت و زوج‌درمانگر. دکتر غضنفری جلسه‌ی انگلیسی هم دارد.",
                   "pick": PICK},
    "reviews": [0, 1, 2],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از دوسلدورف",
    "faqs": [
        {"q": "از دوسلدورف چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد، حتی بعد از شیفت بیمارستان. موقع رزرو، وقت جلسه را با ساعت دوسلدورف هماهنگ می‌کنیم."},
        {"q": "من خودم پزشکم. درمانگر چه چیزی می‌تواند به من بگوید که نمی‌دانم؟",
         "a": "درمان قرار نیست اطلاعات تازه بدهد؛ جایی است که لازم نیست قوی و مسلط باشی و می‌توانی خستگی‌ات را بی‌سانسور بگویی."},
        {"q": "جلسه محرمانه است؟",
         "a": "بله. جلسه‌ها ضبط نمی‌شوند و پرونده فقط در اختیار درمانگر است. ما با کارفرما، بیمه یا هیچ اداره‌ای تماس نمی‌گیریم، مگر اینکه خودت نامه یا گواهی بخواهی."},
        {"q": "شیفت‌هایم هر هفته عوض می‌شود. وقت ثابت لازم است؟",
         "a": "نه. می‌شود هر هفته وقت را با برنامه‌ی شیفتت تنظیم کرد؛ در واتس‌اپ هماهنگ می‌کنیم."},
    ],
    "cta": {"eb": "از دوسلدورف", "h2": "از یک گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو کجای شروع دوباره سخت شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع آشناست."},
}

# ---------------------------------------------------------------- English
E = "City page Düsseldorf (EN)"
en_sections = (
    section("city", head(
        "Düsseldorf · North Rhine-Westphalia",
        "A Farsi-speaking therapist in Düsseldorf, for professionals starting over",
        "Online sessions of 45 minutes in Farsi or English, no referral or insurance queue, at a time that suits you.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("A growing community", [
                "Residents with Iranian citizenship rose from 4,765 to 5,110 in Düsseldorf during 2024, about 7% in one year, while Cologne's number barely moved. "
                "The German Economic Institute (IW) names Düsseldorf among the places where Iranian employees are most common."],
                n=1, lang="en", sources=[(NRW_POP, "IT.NRW, 2025"), (IW, "IW, March 2026")]),
            card("Qualified, but not yet recognised", [
                "Health care is the biggest sector for Iranians working in Germany (11.2%, about twice the share of all foreign workers). "
                "North Rhine-Westphalia's own report to the state parliament says reaching the required language level can take months or years and slows down a doctor's Approbation. "
                "Years of practice, then working as an assistant: the tiredness is about identity as much as hours."],
                n=2, lang="en", sources=[(IW_PDF, "IW-Kurzbericht 19/2026"), (NRW_DOCTORS, "NRW health ministry report")]),
        ])
        + clock_block("Europe/Berlin", "Düsseldorf", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Düsseldorf",
        "A 24-hour psychiatric emergency department",
        None)
        + cards([
            card("LVR-Klinikum Düsseldorf", [
                f"Psychiatric emergency department, open 24/7: {num('0211 922-0')}. In office hours the city's Sozialpsychiatrischer Dienst offers free, confidential advice and referral: {num('0211 89-95391')}."],
                icon="i-stethoscope", lang="en", sources=[(DUS_HELP, "Heinrich Heine University")]),
            ours_card("Sessions with NikMind", [
                "Nobody asks for your certificates here. Our therapists see clients from Tehran under licences from Iran's Psychology and Counselling Organization or Medical Council; "
                "Krankenkassen don't reimburse it, but it's usually less than a private session in Düsseldorf. Nothing is recorded."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-heart-handshake", "tone-coral", "The partner who came along",
                  "One of you works in German every day; the other is at home waiting for a language course or a recognised degree. Unspoken, that imbalance wears a relationship down.",
                  f"{E} · couples", "Couples Therapy",
                  read=("/en/blog/marriage-counseling-iranians-abroad/", "Read: online couples therapy in Farsi"), lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. Telefonseelsorge answers 24/7 on {num('0800 111 0 111')}.")
        + f'    {src([(TS_DE, "Hamburg.de: national crisis lines")])}\n'
        + reading("More to read", [
            ("/en/blog/stress-learning-german/", "Stress Learning German? Why It Wears You Out and How to Keep Going"),
            ("/en/blog/marriage-counseling-iranians-abroad/", "Farsi Speaking Marriage Counselor: Online Couples Therapy for Iranians Abroad"),
        ], lang="en")
        + de_others("dusseldorf", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/dusseldorf/index.html",
    "description": "Farsi-speaking therapist for Iranians in Düsseldorf: 45-minute online sessions in Farsi or English, no referral or insurance queue. For doctors and professionals waiting for recognition, language pressure and couples. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Düsseldorf",
    "tagline": "Your expertise is still yours, even before it's recognised.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for starting over",
                   "p": "Clinical psychologists, a health psychologist and a couples therapist. Dr. Ghazanfari also holds sessions in English.",
                   "pick": PICK},
    "reviews": [0, 1, 2],
    "faq_h2": "Common questions from Düsseldorf",
    "faqs": [
        {"q": "What times can I book from Düsseldorf?",
         "a": "Whenever suits you, including after a hospital shift. When you book, we set the session in Düsseldorf time."},
        {"q": "I'm a doctor myself. What can a therapist tell me that I don't know?",
         "a": "Therapy isn't about new information. It's a place where you don't have to be the competent one."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Is it confidential?",
         "a": "Yes. Sessions are never recorded and your file stays with your therapist. We don't contact employers, insurers or authorities unless you ask us for a letter."},
    ],
    "cta": {"eb": "From Düsseldorf", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes where starting over has got hard. We'll suggest a therapist who knows it."},
}

PAGES = [fa, en]
