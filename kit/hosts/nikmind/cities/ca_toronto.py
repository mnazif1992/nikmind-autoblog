from ca_common import *

S = "صفحه شهر تورنتو"
fa_sections = (
    section("city", head(
        "تورنتو · انتاریو",
        "روانشناس ایرانی در تورنتو: پیش از شروع کار، به فارسی",
        "انتاریو برای اضطراب و افسردگی برنامه‌ی رایگانی به اسم OSP دارد که درمان شناختی-رفتاری می‌دهد و بیشتر شبکه‌هایش درخواست مستقیم خودت را هم می‌پذیرند؛ زبانش معمولاً انگلیسی است. "
        "اگر می‌خواهی به فارسی حرف بزنی، جلسه‌ی آنلاین ۴۵ دقیقه‌ای نیک‌مایند به وقت تورنتو از صبح زود تا اوایل بعدازظهر برگزار می‌شود.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("جلسه‌ات صبح تورنتوست، نه شب", [
                "تورنتو در زمستان <b>۸ ساعت و نیم</b> و در تابستان <b>۷ ساعت و نیم</b> از تهران عقب‌تر است. ساعت کاری ما، ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران، "
                "در زمستان تورنتو می‌شود ۱ بامداد تا ۲ بعدازظهر. پس جلسه‌ی شبِ بعد از کار نداریم؛ ولی جلسه‌ی ۷ صبح، پیش از رفتن سر کار، در زمستان ۳:۳۰ بعدازظهر تهران است و راحت جا می‌شود.",
                "خیلی‌ها هم وقت ناهار، از ماشین یا یک اتاق خالی در محل کار، وصل می‌شوند. فقط جایی را انتخاب کن که کسی صدایت را نشنود."],
                n=1, extra=clock("America/Toronto", "الان در تورنتو", "الان در تهران")),
            card("جمع بزرگ ایرانی، و هنوز تازه‌وارد", [
                "در سرشماری ۲۰۲۱، در منطقه‌ی یورک (ریچموندهیل، تورنهیل، مارکام و…) ایران بعد از چین <b>دومین کشور تولد مهاجران تازه</b> بوده است: "
                "۵٬۲۹۰ نفر که بین ۲۰۱۶ و ۲۰۲۱ اقامت گرفته‌اند.",
                "یعنی در تورنتو همه‌چیز فارسی پیدا می‌شود، از نانوایی تا دندانپزشک. ولی جمع بزرگ یک روی دیگر هم دارد: مقایسه. "
                "اینکه کی زودتر خانه خرید، کی کار تخصصی گرفت، بچه‌ی کی وارد کدام مدرسه شد. در جلسه‌ها این مقایسه‌ی بی‌صدا را زیاد می‌بینیم؛ آدمی که در مهمانی می‌خندد و در خانه حس عقب‌افتادن دارد."],
                n=2, sources=[(YORK, "York Region، سرشماری ۲۰۲۱")]),
            card("رزومه‌ای که جواب نمی‌گیرد", [
                "مهندس، پزشک یا مدیری که در ایران سال‌ها کار کرده، اینجا اول می‌شنود «تجربه‌ی کانادایی نداری». بعد کاری موقت می‌گیرد که قرار بود چند ماه باشد و گاهی سال‌ها طول می‌کشد.",
                "از نگاه یک روان‌درمانگر، سخت‌ترین بخش این دوره درآمد نیست؛ این است که آدم هویتش را با شغلش یکی کرده و حالا نمی‌داند «کی هستم اگر آن شغل نیستم». "
                '<a href="/blog/job-search-stress-toronto/">بخوان: استرس کاریابی در تورنتو</a>'],
                n=3),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-routes", head(
        "راه‌ها در تورنتو",
        "از کجا شروع کنی؟",
        "این‌ها راه‌هایی است که در تورنتو داری. بعضی رایگان‌اند و بیشترشان انگلیسی. ما یکی از این راه‌ها هستیم، نه جایگزین بقیه.")
        + cards([
            card("OSP انتاریو: درمان رایگان اضطراب و افسردگی", [
                "برنامه‌ی Ontario Structured Psychotherapy برای بزرگسالان رایگان است و بر پایه‌ی درمان شناختی-رفتاری کار می‌کند: از خودیاری با راهنما تا جلسه‌ی فردی یا گروهی. "
                "پزشک می‌تواند ارجاع بدهد، ولی بیشتر شبکه‌ها درخواست مستقیم خودت را هم قبول می‌کنند. برای مسئله‌های پیچیده‌تر مناسب نیست و زبانش به شبکه بستگی دارد."],
                icon="i-stethoscope", sources=[(OSP, "Ontario Health، OSP"), (OSP_SELF, "Ontario Health")]),
            card("کانکس‌انتاریو: نمی‌دانی کدام در را بزنی", [
                f"خط ConnexOntario شبانه‌روز و رایگان است و به خدمات سلامت روان نزدیک خانه‌ات وصلت می‌کند: {num('1-866-531-2600')}. "
                "می‌شود پیامک هم داد و برای تماس تلفنی مترجم می‌گیرند."],
                icon="i-phone", sources=[(CONNEX, "ConnexOntario"), (ON_MH, "Ontario.ca")]),
            card("دانشجوها", [
                f"دانشجوهای دانشگاه و کالج‌های انتاریو خط شبانه‌روزی و رایگان Good2Talk را دارند: {num('1-866-925-5454')}. "
                "مرکز مشاوره‌ی دانشگاه هم هست. در نیک‌مایند برای دانشجوها تخفیف داریم؛ جزئیاتش را در واتس‌اپ بپرس."],
                icon="i-graduation", sources=[(ON_FIND, "Ontario.ca، Good2Talk")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. ارجاع لازم نیست و OHIP هزینه را نمی‌دهد، "
                "ولی هزینه‌ی جلسه معمولاً از جلسه‌ی خصوصی در کانادا کمتر است. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و اگر با درمانگرت جور نشدی، عوضش می‌کنیم."],
                f"{S} · راه‌ها"),
        ]),
        cls="section bg-fade-down")
    + section("city-meds", head(
        "وقتی پای دارو هم وسط است",
        "روانپزشک فارسی‌زبان، کنار پزشک خانواده‌ات",
        "گاهی اضطراب یا بی‌خوابی دوره‌ی کاریابی آن‌قدر سنگین می‌شود که فقط حرف‌زدن کافی نیست. نسخه‌ای که در داروخانه‌ی کانادا پیچیده می‌شود باید از پزشک کانادایی باشد. "
        "روانپزشک‌های نیک‌مایند می‌توانند ارزیابی کنند و برای پزشک خانواده‌ات گزارش کتبی به انگلیسی بنویسند تا او تصمیم دارویی را راحت‌تر بگیرد.")
        + topics([
            topic("i-pill", "tone-peach", "ارزیابی با روانپزشک",
                  "اگر خودت یا پزشکت فکر می‌کنید دارو لازم است، یک جلسه با روانپزشک فارسی‌زبان شرح‌حال کامل را می‌گیرد. گزارش انگلیسی‌اش را به پزشک خانواده‌ات می‌دهی.",
                  f"{S} · روانپزشک", "روانپزشکی",
                  read=("/blog/iranian-psychiatrist-toronto/", "بخوان: روانپزشک ایرانی در تورنتو")),
            topic("i-briefcase", "tone-sand", "افت روحیه در کار موقت",
                  "کار در انبار یا رستوران برای کسی که در ایران مدیر بوده، فقط خستگی جسمی نیست. اگر ماه‌هاست انگیزه و خوابت رفته، زودتر حرفش را بزن.",
                  f"{S} · کار موقت", "درمان فردی",
                  read=("/blog/survival-job-canada-depression/", "بخوان: کار غیرتخصصی و افت روحی")),
            topic("i-heart-handshake", "tone-coral", "وقتی یکی زودتر جا افتاد",
                  "در خیلی از زوج‌ها یکی زودتر کار پیدا می‌کند و دیگری هنوز در صف است. زوج‌درمانی کمک می‌کند این فاصله به رقابت و دلخوری تبدیل نشود.",
                  f"{S} · زوج‌درمانی", "زوج‌درمانی"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. اگر خودت یا کسی در خطر فوری است با {num('911')} تماس بگیر. "
                 f"خط ملی بحران خودکشی کانادا شبانه‌روزی است؛ به {num('988')} زنگ بزن یا پیامک بده. ConnexOntario هم همیشه جواب می‌دهد: {num('1-866-531-2600')}.")
        + f'    {src([(CA988, "دولت کانادا، ۹۸۸"), (CONNEX, "ConnexOntario")])}\n'
        + reading("برای خواندن، از همین شهر", [
            ("/blog/job-search-stress-toronto/", "استرس کاریابی در تورنتو: وقتی رزومه‌ها بی‌جواب می‌ماند"),
            ("/blog/iranian-psychiatrist-toronto/", "روانپزشک ایرانی در تورنتو: کی لازم است و از کجا شروع کنی"),
            ("/blog/farsi-therapist-toronto-vancouver/", "روانشناس ایرانی در تورنتو و ونکوور: حضوری یا آنلاین؟"),
        ])
        + ca_others("toronto"))
)

fa = {
    "path": "cities/toronto/index.html",
    "description": "روانشناس ایرانی در تورنتو: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، صبح‌ها پیش از کار، بدون ارجاع. راه‌های رایگان انتاریو (OSP) و روانپزشک فارسی‌زبان. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، صبح‌ها به وقت تورنتو",
    "tagline": "قهوه‌ی صبحِ تورنتو، عصرِ تهران.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع پزشک خانواده لازم ندارد. اگر نمی‌دانی با کدام درمانگر شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "شش درمانگر برای موضوع‌های این صفحه",
                   "p": "روانپزشک برای ارزیابی دارویی، و درمانگرهایی که با فشار کاریابی، اضطراب و رابطه‌ی زوج‌ها کار می‌کنند. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": ["meysam-nikdanesh", "sareh-askari", "hani-rahimi", "farimah-zare", "fatemeh-shabani", "mohammadhossein-farvardin"]},
    "reviews": [0, 1, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از تورنتو",
    "faqs": [
        {"q": "از تورنتو چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب به وقت تهران است؛ در زمستان تورنتو یعنی ۱ بامداد تا ۲ بعدازظهر و در تابستان ۲ بامداد تا ۳ بعدازظهر. بیشتر مراجعان تورنتو صبح زود یا وقت ناهار جلسه می‌گیرند."},
        {"q": "OHIP یا بیمه‌ی محل کارم هزینه را می‌دهد؟",
         "a": "OHIP هزینه‌ی جلسه با درمانگر خصوصی را نمی‌دهد. درباره‌ی بیمه‌ی کارفرما، اگر بخواهند، برایت نامه و گواهی جلسه می‌نویسیم؛ قبول کردن یا نکردنش با خود بیمه است."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که در داروخانه‌ی کانادا پیچیده می‌شود باید از پزشک کانادایی باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خانواده‌ات گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "دانشجو هستم؛ تخفیف دارید؟",
         "a": "بله، برای دانشجوها تخفیف داریم. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "اگر با درمانگرم راحت نبودم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از تورنتو", "h2": "پیش از شروع روزت، ۲۰ دقیقه حرف بزن",
            "p": "در گفت‌وگوی رایگان اول بگو این روزها چه چیزی سنگین است. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که با صبح یا ظهرِ تورنتو جور است."},
}

# ---------------------------------------------------------------- English
E = "City page Toronto (EN)"
en_sections = (
    section("city", head(
        "Toronto · Ontario",
        "A Farsi-speaking therapist in Toronto, before your workday starts",
        "Ontario runs a free program for anxiety and depression, OSP, based on cognitive behavioural therapy, and most of its networks accept self-referrals. It is usually in English. "
        "If you, or the parent or partner you are booking for, would rather talk in Farsi, NikMind's 45-minute online sessions run from early morning to early afternoon Toronto time.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("Your session is a Toronto morning, not an evening", [
                "Toronto is <b>8.5 hours behind</b> Tehran in winter and <b>7.5 hours</b> in summer. Our hours, 9:30 am to 10:30 pm in Tehran, are 1 am to 2 pm in a Toronto winter, "
                "so there are no after-work evening slots. A 7 am session before you head out is 3:30 pm in Tehran and fits easily.",
                "Plenty of people join on a lunch break, from the car or an empty meeting room. Just pick somewhere nobody can overhear you."],
                n=1, lang="en", extra=clock("America/Toronto", "Now in Toronto", "Now in Tehran", "en", "en-CA")),
            card("A big community that keeps getting newer", [
                "In the 2021 Census, Iran was the <b>second most common birthplace of recent immigrants</b> to York Region (Richmond Hill, Thornhill, Markham and beyond), after China: "
                f"{num('5,290')} people who landed between 2016 and 2021.",
                "So almost everything comes in Farsi here, from the bakery to the dentist. The flip side of a big community is comparison: who bought first, who landed a job in their field, whose kid got into which school. "
                "We often meet people who laugh at the party and go home feeling behind."],
                n=2, lang="en", sources=[(YORK, "York Region, 2021 Census")]),
            card("For the second generation", [
                "If you grew up in the GTA, therapy in English is easy to find. Some people still want a therapist who knows what a Persian family dinner feels like, "
                "or one who can see their parents, who think in Farsi, in the same room."],
                n=3, lang="en"),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-routes", head(
        "Options in Toronto",
        "Where to start",
        "These are the routes open to you in Toronto. Some are free and most are in English. We are one of them, not a replacement for the others.")
        + cards([
            card("Ontario Structured Psychotherapy (OSP)", [
                "OSP is free for adults and built on CBT, from guided self-help to individual or group sessions. A doctor can refer you, but most networks also accept self-referrals. "
                "It isn't designed for more complex needs, and languages depend on the local network."],
                icon="i-stethoscope", lang="en", sources=[(OSP, "Ontario Health: OSP"), (OSP_SELF, "Ontario Health")]),
            card("ConnexOntario, when you don't know which door to knock on", [
                f"Free and open 24/7, ConnexOntario links you to mental health services near home: {num('1-866-531-2600')}. You can text too, and phone calls can use an interpreter."],
                icon="i-phone", lang="en", sources=[(CONNEX, "ConnexOntario"), (ON_MH, "Ontario.ca")]),
            card("Students", [
                f"College and university students in Ontario have Good2Talk, free and 24/7: {num('1-866-925-5454')}, alongside campus counselling. "
                "NikMind also offers a student discount; ask on WhatsApp."],
                icon="i-graduation", lang="en", sources=[(ON_FIND, "Ontario.ca: Good2Talk")]),
            ours_card("Online sessions in Farsi with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. No referral needed and OHIP won't pay, "
                "but a session usually costs less than an uncovered private session in Canada. The first 20-minute conversation is free, and if a therapist isn't the right fit, we'll change them."],
                f"{E} · options", lang="en"),
        ]),
        cls="section bg-fade-down")
    + section("city-meds", head(
        "When medication is on the table",
        "A Farsi-speaking psychiatrist alongside your family doctor",
        "Sometimes the anxiety or insomnia of a long job hunt gets heavy enough that talking alone isn't enough. A prescription filled at a Canadian pharmacy has to come from a Canadian prescriber, "
        "so our psychiatrists assess you and write an English report for your family doctor to work from.")
        + topics([
            topic("i-pill", "tone-peach", "An assessment with a psychiatrist",
                  "If you or your doctor think medication might help, one session with a Farsi-speaking psychiatrist covers your full history. You take the English report to your GP.",
                  f"{E} · psychiatrist", "Psychiatry", read=("/en/blog/iranian-psychiatrist-toronto/", "Read: Iranian psychiatrist in Toronto"), lang="en"),
            topic("i-briefcase", "tone-sand", "Low mood in a survival job",
                  "Warehouse or restaurant shifts after years as a manager aren't just physically tiring. If motivation and sleep have been gone for months, talk about it sooner.",
                  f"{E} · survival job", "Individual Therapy", read=("/en/blog/survival-job-canada-depression/", "Read: Survival jobs and depression"), lang="en"),
            topic("i-heart-handshake", "tone-coral", "When one of you settled first",
                  "In many couples one partner finds work first while the other is still waiting. Couples therapy keeps that gap from turning into competition and resentment.",
                  f"{E} · couples", "Couples Therapy", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. If you or someone else is in immediate danger, call {num('911')}. "
                 f"Canada's suicide crisis line answers 24/7: call or text {num('988')}. ConnexOntario is always there on {num('1-866-531-2600')}.")
        + f'    {src([(CA988, "Government of Canada: 988"), (CONNEX, "ConnexOntario")])}\n'
        + reading("More from Toronto", [
            ("/en/blog/job-search-stress-toronto/", "Job Search Stress Toronto Newcomers Know"),
            ("/en/blog/iranian-psychiatrist-toronto/", "Iranian Psychiatrist Toronto: When You Need One and Where to Start"),
            ("/en/blog/farsi-therapist-toronto-vancouver/", "Farsi Speaking Therapist in Toronto and Vancouver: In Person or Online?"),
        ], lang="en")
        + ca_others("toronto", "en"))
)

en = {
    "path": "en/cities/toronto/index.html",
    "description": "Farsi-speaking therapist for Iranians in Toronto: 45-minute online sessions in the morning before work, no referral needed. Ontario's free OSP and a Farsi-speaking psychiatrist. First conversation free.",
    "h1_sub": "Online sessions in Farsi, Toronto mornings",
    "tagline": "Morning coffee in Toronto, late afternoon in Tehran.",
    "subtitle": "Sessions are by video, last 45 minutes and need no referral. If you're not sure which therapist to start with, the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Six therapists for what this page covers",
                   "p": "A psychiatrist for medication questions, and therapists who work with job-hunt stress, anxiety and couples. The full list of 40+ therapists is on the therapists page.",
                   "pick": ["meysam-nikdanesh", "sareh-askari", "hani-rahimi", "farimah-zare", "fatemeh-shabani", "mohammadhossein-farvardin"]},
    "reviews": [0, 1, 3],
    "faq_h2": "Common questions about therapy from Toronto",
    "faqs": [
        {"q": "What times can I book from Toronto?",
         "a": "Our hours are 9:30 am to 10:30 pm Tehran time: 1 am to 2 pm in a Toronto winter and 2 am to 3 pm in summer. Most clients in Toronto book early mornings or lunch breaks."},
        {"q": "Will OHIP or my workplace benefits cover it?",
         "a": "OHIP doesn't cover private therapy. For workplace benefits, we can write a letter and session certificates if your insurer asks; whether they accept them is up to them."},
        {"q": "Can your psychiatrist prescribe for me?",
         "a": "A prescription filled in Canada has to come from a Canadian prescriber. Our psychiatrist assesses you and writes an English report for your family doctor."},
        {"q": "Can I book for my parents, who prefer Farsi?",
         "a": "Yes. Sessions are in Farsi by default, and you can help them set up the first video call. Your therapist will agree the format, individual or family, with you."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it is processed within 72 hours."},
    ],
    "cta": {"eb": "From Toronto", "h2": "Twenty minutes before your day starts",
            "p": "Tell us what has been weighing on you in the free first conversation. We suggest a therapist who has worked with the same issue, at a time that fits a Toronto morning or lunch break."},
}

PAGES = [fa, en]
