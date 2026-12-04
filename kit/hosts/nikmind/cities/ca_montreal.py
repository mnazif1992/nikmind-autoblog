from ca_common import *

S = "صفحه شهر مونترال"
fa_sections = (
    section("city", head(
        "مونترال · کبک",
        "روانشناس ایرانی در مونترال: وقتی روزت به فرانسه و انگلیسی می‌گذرد",
        "در کبک برای مشکلات رایج روانی برنامه‌ی رایگان PQPTM هست که از راه CLSC محله‌ات و با خط ۸۱۱ شروع می‌شود؛ زبانش بیشتر فرانسه است و برای انگلیسی هم راه دارد. "
        "اگر می‌خواهی دست‌کم یک ساعت در هفته به زبان خودت حرف بزنی، نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد، صبح‌ها و ظهرها به وقت مونترال.",
        eyebrow_icon="i-map-pin")
        + prose([
            "در مونترال خیلی از ایرانی‌ها روز را با سه زبان می‌گذرانند: فرانسه سر کار و اداره، انگلیسی با بعضی همکارها، و فارسی فقط در خانه. "
            "از نگاه یک روان‌درمانگر، این خستگی واقعی است. وقتی همیشه به زبان دوم یا سوم حرف می‌زنی، بخشی از ذهنت مدام مشغول ترجمه است و جای کمتری برای فهمیدن حال خودت می‌ماند. "
            "خیلی‌ها می‌گویند به فرانسه «آدم دیگری» هستند: مؤدب‌تر، ساکت‌تر، و کمتر خودشان.",
        ])
        + cards([
            card("قاعده‌ی شش ماه", [
                "طبق قانون ۹۶ کبک، اداره‌های دولتی بعد از <b>شش ماه</b> از ورود مهاجر فقط به فرانسه با او حرف می‌زنند. "
                "سلامت از این قاعده استثناست و دولت گفته دسترسی به درمان به انگلیسی نباید آسیب ببیند.",
                "پس در بیمارستان و CLSC می‌توانی انگلیسی بخواهی؛ ولی نامه‌ها، فرم‌ها و تماس‌های اداری کم‌کم فرانسه می‌شوند و این فشار ثابتی است، به‌خصوص برای کسی که هنوز کلاس زبان را تمام نکرده. "
                '<a href="/blog/french-language-stress-montreal/">بخوان: استرس زبان فرانسه در مونترال</a>'],
                n=1, sources=[(BILL96_CTV, "CTV Montreal، قانون ۹۶"), (BILL96, "CBC")]),
            card("سه ماه بدون RAMQ", [
                "بیشتر تازه‌واردها در کبک تا سه ماه بعد از ورود تحت پوشش بیمه‌ی درمانی استان نیستند و باید هزینه را خودشان بدهند یا بیمه‌ی خصوصی بگیرند.",
                "جلسه‌ی آنلاین به RAMQ وابسته نیست؛ از هفته‌ی اول می‌شود شروع کرد."],
                n=2, sources=[(RAMQ_WAIT, "RAMQ، délai de carence")]),
            card("انتظار پشت انتظار", [
                "مسیر اقامت در کبک دو مرحله دارد: اول انتخاب استان، بعد پرونده‌ی فدرال. برای خیلی‌ها این یعنی چند سال زندگی‌ای که «موقت» حساب می‌شود؛ "
                "خرید خانه، بچه‌دار شدن و حتی سفر به ایران عقب می‌افتد تا ایمیلی برسد.",
                "این انتظار طولانی معمولاً خودش را به شکل بی‌خوابی، چک کردن مدام ایمیل و دعوای بی‌دلیل در خانه نشان می‌دهد. "
                '<a href="/blog/waiting-for-canadian-pr-anxiety/">بخوان: استرس انتظار اقامت دائم کانادا</a>'],
                n=3),
        ])
        + f'    <div class="reveal" style="margin-top:1.25rem">{clock("America/Toronto", "الان در مونترال", "الان در تهران")}</div>\n'
        + prose(["مونترال در زمستان ۸ ساعت و نیم و در تابستان ۷ ساعت و نیم از تهران عقب‌تر است. ساعت کاری ما در زمستان مونترال از ۱ بامداد تا ۲ بعدازظهر است؛ "
                 "جلسه‌ی ۷ صبح، پیش از رفتن سر کار یا کلاس فرانسه، ۳:۳۰ بعدازظهر تهران است."]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-steps", head(
        "مسیر کمک در کبک",
        "از تلفن ۸۱۱ تا جلسه‌ی درمان",
        "در کبک خدمات عمومی سلامت روان پله‌پله است. این مسیر رایگان است؛ ما یک راه کنار آن هستیم، نه جایگزینش.")
        + cards([
            card("۸۱۱، گزینه‌ی ۲: Info-Social", [
                f"با {num('811')} و انتخاب گزینه‌ی ۲، شبانه‌روز به یک متخصص مداخله‌ی روانی-اجتماعی وصل می‌شوی؛ رایگان است و برای انگلیسی‌زبان‌ها هم خدمات دارد. "
                "فقط با خط تلفن کبکی کار می‌کند."],
                n=1, sources=[(INFOSOCIAL, "Québec.ca، Info-Social 811")]),
            card("CLSC و برنامه‌ی PQPTM", [
                "برنامه‌ی کبک برای اختلال‌های روانی رایج، از خودمراقبتی با راهنما شروع می‌کند و در صورت نیاز به روان‌درمانی می‌رسد. "
                "درِ ورودش CLSC محله‌ات یا پزشک خانواده است."],
                n=2, sources=[(PQPTM, "Québec.ca، PQPTM")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. RAMQ هزینه را نمی‌دهد، "
                "ولی هزینه‌ی جلسه معمولاً از جلسه‌ی خصوصی در کانادا کمتر است. نه ارجاع می‌خواهد نه صف. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                f"{S} · مسیر"),
        ])
        + topics([
            topic("i-users", "tone-mint", "کودکی که زودتر از تو فرانسه یاد گرفت",
                  "بچه‌ای که در مدرسه‌ی فرانسوی‌زبان درس می‌خواند، گاهی مترجم پدر و مادرش می‌شود. این جابه‌جایی نقش، برای هر دو طرف سنگین است.",
                  f"{S} · کودک و زبان", "کودک و نوجوان", read=("/blog/bilingual-children/", "بخوان: کودک دوزبانه در خانواده‌ی مهاجر")),
            topic("i-graduation", "tone-sand", "دانشجو در شهر دانشجوها",
                  "درس به انگلیسی، کار پاره‌وقت به فرانسه، و خانواده‌ای که از ایران نگران است. برای دانشجوها تخفیف داریم؛ جزئیاتش را در واتس‌اپ بپرس.",
                  f"{S} · دانشجو", "درمان فردی"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. "
                 f"خط پیشگیری از خودکشی کبک {num('1-866-277-3553')} (1-866-APPELLE) و خط ملی {num('988')} (تماس یا پیامک) شبانه‌روزی‌اند.")
        + f'    {src([(QC_MH, "Québec.ca"), (CRTC988, "CRTC، ۹۸۸")])}\n'
        + reading("برای خواندن", [
            ("/blog/french-language-stress-montreal/", "استرس زبان فرانسه در مونترال: وقتی انگلیسی‌ات کافی نیست"),
            ("/blog/waiting-for-canadian-pr-anxiety/", "استرس انتظار اقامت دائم کانادا"),
            ("/blog/culture-shock-canada/", "شوک فرهنگی در کانادا: از ادب و تعارف تا زمستان طولانی"),
        ])
        + ca_others("montreal"),
        cls="section bg-fade-down")
)

fa = {
    "path": "cities/montreal/index.html",
    "description": "روانشناس ایرانی در مونترال: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع و بدون RAMQ. خستگی زبان، قانون ۹۶ و انتظار اقامت از نگاه درمانگر. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از مونترال",
    "tagline": "سر کار فرانسه، با همکار انگلیسی، با درمانگرت فارسی.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و نه ارجاع می‌خواهد نه کارت RAMQ. اگر نمی‌دانی از کجا شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای این صفحه",
                   "p": "اضطراب انتظار، خستگی زبان، کودکان دوزبانه و دانشجوها. دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم برگزار می‌کنند.",
                   "pick": ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "negin-milani", "farimah-farhangi"]},
    "reviews": [0, 2, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از مونترال",
    "faqs": [
        {"q": "از مونترال چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران است؛ در زمستان مونترال یعنی ۱ بامداد تا ۲ بعدازظهر و در تابستان ۲ بامداد تا ۳ بعدازظهر. بیشتر مراجعان صبح زود جلسه می‌گیرند."},
        {"q": "هنوز RAMQ ندارم؛ می‌توانم شروع کنم؟",
         "a": "بله. جلسه‌ی آنلاین به RAMQ، ارجاع یا نوع اقامت بستگی ندارد."},
        {"q": "جلسه به فرانسه هم دارید؟",
         "a": "نه، جلسه‌ها فارسی است و چند درمانگر انگلیسی هم جلسه می‌گذارند. برای جلسه به فرانسه، CLSC و خدمات کبک راه بهتری است."},
        {"q": "بیمه‌ی کارفرما یا دانشگاه هزینه را برمی‌گرداند؟",
         "a": "به بیمه‌ات بستگی دارد. اگر نامه یا گواهی جلسه بخواهند برایت می‌نویسیم؛ قبول یا ردش با خود بیمه است. برای دانشجوها هم تخفیف داریم."},
        {"q": "اگر با درمانگرم راحت نبودم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر بازپرداخت بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از مونترال", "h2": "یک ساعت در هفته، به زبان خودت",
            "p": "در گفت‌وگوی رایگان ۲۰ دقیقه‌ای بگو چه چیزی سنگین است؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که با صبح مونترال جور است."},
}

# ---------------------------------------------------------------- English
E = "City page Montreal (EN)"
en_sections = (
    section("city", head(
        "Montreal · Quebec",
        "A Farsi-speaking therapist in Montreal, when your day runs in French and English",
        "Quebec's free stepped-care program for common mental health problems, PQPTM, starts through your local CLSC or a call to 811; it runs mostly in French, with options in English. "
        "If you or your parents want at least one hour a week in your own language, NikMind's 45-minute online sessions in Farsi run mornings and midday Montreal time.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Many Iranians in Montreal live in three languages: French at work and with the government, English with some colleagues, Farsi at home. "
            "That's real fatigue. When you are always speaking your second or third language, part of your mind is busy translating and there's less room left to notice how you are. "
            "People often say they are someone else in French: more polite, quieter, less themselves. Second-generation Montrealers who grew up switching between all three sometimes feel it in reverse."])
        + cards([
            card("The six-month rule", [
                "Under Bill 96, Quebec's public bodies switch to French-only communication with immigrants <b>six months</b> after arrival. Health care is an exception, and the government has said access to care in English is protected.",
                "So you can ask for English at the hospital or CLSC, but letters, forms and calls from the administration gradually turn French, a steady pressure for anyone still in language classes. "
                '<a href="/en/blog/french-language-stress-montreal/">Read: French language stress in Montreal</a>'],
                n=1, lang="en", sources=[(BILL96_CTV, "CTV Montreal: Bill 96"), (BILL96, "CBC")]),
            card("Up to three months without RAMQ", [
                "Most newcomers to Quebec aren't covered by the provincial health plan for up to three months and have to pay for care or buy private insurance. "
                "Online sessions don't depend on RAMQ, so you can start in week one."],
                n=2, lang="en", sources=[(RAMQ_WAIT, "RAMQ: waiting period")]),
            card("Waiting on top of waiting", [
                "Immigration to Quebec has two stages, provincial selection then the federal file. For many that means years of a life labelled temporary: buying a home, having a child, even visiting Iran wait for an email. "
                "Long waits tend to show up as insomnia, compulsive inbox checking and arguments that seem to come from nowhere. "
                '<a href="/en/blog/waiting-for-canadian-pr-anxiety/">Read: Waiting for Canadian PR</a>'],
                n=3, lang="en"),
        ])
        + f'    <div class="reveal" style="margin-top:1.25rem">{clock("America/Toronto", "Now in Montreal", "Now in Tehran", "en", "en-CA")}</div>\n'
        + prose(["Montreal is 8.5 hours behind Tehran in winter and 7.5 in summer. Our hours are 1 am to 2 pm in a Montreal winter; a 7 am session before work or French class is 3:30 pm in Tehran."]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-steps", head(
        "Getting help in Quebec",
        "From a call to 811 to a therapy session",
        "Public mental health care in Quebec is stepped. The route is free; we're one option alongside it, not a replacement.")
        + cards([
            card("811, option 2: Info-Social", [
                f"Call {num('811')} and choose option 2 to reach a psychosocial professional at any hour. It's free, offered in English as well as French, and works from a Quebec phone number."],
                n=1, lang="en", sources=[(INFOSOCIAL, "Québec.ca: Info-Social 811")]),
            card("Your CLSC and PQPTM", [
                "Quebec's program for common mental disorders starts with guided self-care and steps up to psychotherapy when needed. The way in is your local CLSC or family doctor."],
                n=2, lang="en", sources=[(PQPTM, "Québec.ca: PQPTM")]),
            ours_card("Online sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. RAMQ won't pay, but a session usually costs less than an uncovered private session in Canada. "
                "No referral, no waiting list. The first 20-minute conversation is free."],
                f"{E} · steps", lang="en"),
        ])
        + topics([
            topic("i-users", "tone-mint", "When your child learned French before you",
                  "A child at a French-language school sometimes becomes their parents' interpreter. That role reversal weighs on both sides.",
                  f"{E} · children and language", "Child & Adolescent", read=("/en/blog/bilingual-children/", "Read: Raising bilingual children"), lang="en"),
            topic("i-graduation", "tone-sand", "Studying in a student city",
                  "Classes in English, a part-time job in French and a family worrying from Iran. We offer a student discount; ask on WhatsApp.",
                  f"{E} · students", "Individual Therapy", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. "
                 f"Quebec's suicide prevention line {num('1-866-277-3553')} (1-866-APPELLE) and the national {num('988')} (call or text) are open 24/7.")
        + f'    {src([(QC_MH, "Québec.ca"), (CRTC988, "CRTC: 988")])}\n'
        + reading("Further reading", [
            ("/en/blog/french-language-stress-montreal/", "French Language Stress in Montreal: When Your English Isn't Enough"),
            ("/en/blog/waiting-for-canadian-pr-anxiety/", "Waiting for Canadian PR Anxiety"),
            ("/en/blog/culture-shock-canada/", "Culture Shock in Canada: Politeness, Long Winters and Work Culture"),
        ], lang="en")
        + ca_others("montreal", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/montreal/index.html",
    "description": "Farsi-speaking therapist for Iranians in Montreal: 45-minute online sessions, no referral and no RAMQ card needed. Language fatigue, Bill 96 and immigration waits, seen by a therapist. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Montreal",
    "tagline": "French at work, English with colleagues, Farsi with your therapist.",
    "subtitle": "Sessions are by video, last 45 minutes and need neither a referral nor a RAMQ card. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for this page",
                   "p": "Anxiety while you wait, language fatigue, bilingual children and students. Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "negin-milani", "farimah-farhangi"]},
    "reviews": [0, 2, 3],
    "faq_h2": "Common questions about therapy from Montreal",
    "faqs": [
        {"q": "What times can I book from Montreal?",
         "a": "Our hours are 9:30 am to 10:30 pm Tehran time: 1 am to 2 pm in a Montreal winter and 2 am to 3 pm in summer. Most clients book early mornings."},
        {"q": "I don't have RAMQ yet. Can I start?",
         "a": "Yes. Online sessions don't depend on RAMQ, a referral or your immigration status."},
        {"q": "Do you offer sessions in French?",
         "a": "No. Sessions are in Farsi, and a few therapists also work in English. For therapy in French, your CLSC and Quebec's services are the better route."},
        {"q": "Will my employer or university insurance reimburse it?",
         "a": "That depends on your plan. We can write a letter and session certificates if asked; acceptance is up to the insurer. Students also get a discount."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. Refunds, if you ask for one, are processed within 72 hours."},
    ],
    "cta": {"eb": "From Montreal", "h2": "One hour a week in your own language",
            "p": "Tell us what's weighing on you in a free 20-minute conversation. We'll suggest a therapist who has worked with the same thing, at a time that fits a Montreal morning."},
}

PAGES = [fa, en]
