from de_common import *

S = "صفحه کشور آلمان"

REG_FA = [
    ("شمال و پایتخت", [("/cities/hamburg/", "هامبورگ"), ("/cities/berlin/", "برلین")]),
    ("غرب: راین و ماین", [("/cities/cologne/", "کلن"), ("/cities/dusseldorf/", "دوسلدورف"), ("/cities/frankfurt/", "فرانکفورت")]),
    ("جنوب", [("/cities/munich/", "مونیخ"), ("/cities/stuttgart/", "اشتوتگارت")]),
]
REG_EN = [
    ("North and the capital", [("/en/cities/hamburg/", "Hamburg"), ("/en/cities/berlin/", "Berlin")]),
    ("West: Rhine and Main", [("/en/cities/cologne/", "Cologne"), ("/en/cities/dusseldorf/", "Düsseldorf"), ("/en/cities/frankfurt/", "Frankfurt")]),
    ("South", [("/en/cities/munich/", "Munich"), ("/en/cities/stuttgart/", "Stuttgart")]),
]


def reg_links(lang):
    out = ""
    for label, items in (REG_FA if lang == "fa" else REG_EN):
        a = "".join(f'<a href="{u}"><b>{t}</b></a>' for u, t in items)
        out += (f'    <p class="reveal" style="margin-top:1.25rem;font-size:.9rem;font-weight:700;color:var(--foreground)">{label}</p>\n'
                f'    <div class="city-others reveal" style="margin-top:.5rem">{a}</div>\n')
    return out


fa_sections = (
    section("city", head(
        "آلمان",
        "روانشناس ایرانی در آلمان: جامعه‌ای که بیشترش تازه رسیده",
        "از هر جای آلمان می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع Hausarzt و بدون صف Krankenkasse، در هر ساعتی که برایت راحت است. "
        "برای هفت شهر صفحه‌ی جدا نوشته‌ایم، با خط‌های کمک همان شهر و چیزهایی که زندگی آنجا را سخت یا آسان می‌کند.",
        eyebrow_icon="i-globe")
        + prose([
            "طبق گزارش اسفند ۱۴۰۴ مؤسسه‌ی اقتصاد آلمان (IW)، آخر ۲۰۲۴ حدود <b>۱۶۲ هزار</b> نفر فقط با تابعیت ایرانی در آلمان زندگی می‌کردند. "
            "اگر کسانی را که از ایران آمده‌اند و تابعیت آلمان گرفته‌اند هم حساب کنیم، عدد به حدود ۲۵۶ هزار می‌رسد که ۹۹ هزار نفرشان شهروند آلمان شده‌اند.",
            "عددی که برای یک روان‌درمانگر مهم‌تر است این است: ۴۰٫۳ درصد ایرانی‌هایی که تابعیت آلمان ندارند، سه سال یا کمتر است که در آلمان‌اند. "
            "یعنی بخش بزرگی از جامعه هنوز در سال‌های اول است؛ سال‌های زبان، اداره، تأیید مدرک و پیدا کردن آدم‌ها. "
            "در همین حال ۴۳٫۳ درصد شاغلان ایرانی مدرک دانشگاهی دارند و بهداشت و درمان بزرگ‌ترین حوزه‌ی کارشان است. "
            '<a href="/blog/culture-shock-germany/">بخوان: شوک فرهنگی در آلمان</a>',
        ])
        + f'    {src([(IW, "IW، اسفند ۱۴۰۴"), (IW_PDF, "IW-Kurzbericht ۱۹/۲۰۲۶")])}\n'
        + reg_links("fa"),
        comment="COUNTRY: GERMANY")
    + section("country-rules", head(
        "چیزهایی که در همه‌ی آلمان یکی است",
        "صف درمان، اداره‌ها، و کارهای ایران",
        "قانون‌ها و خدمات محلی را در صفحه‌ی هر شهر آورده‌ایم. این‌ها برای ایرانی‌های همه‌ی ایالت‌ها یکسان است.")
        + cards([
            card("Sprechstunde زود، درمان دیر", [
                "با بیمه‌ی دولتی می‌شود بدون ارجاع وقت Sprechstunde گرفت، و شماره‌ی {116117} در پیدا کردن وقت کمک می‌کند. ولی طبق برآورد اتاق روان‌درمانگران آلمان (BPtK)، "
                "از گفت‌وگوی اول تا شروع درمان به‌طور متوسط حدود ۱۴۲ روز، یعنی نزدیک پنج ماه، می‌گذرد.".replace("{116117}", num("116117")),
                "این ماه‌ها برای کسی که حالش خوب نیست طولانی است. جلسه‌ی فارسی می‌تواند تا آن موقع کنارت باشد. "
                '<a href="/blog/iranian-psychiatrist-germany/">بخوان: روانپزشک ایرانی در آلمان</a>'],
                n=1, sources=[(BMG_SPRECH, "وزارت بهداشت آلمان"), (BPTK_WAIT, "Apotheken Umschau، به نقل از BPtK")]),
            card("فقط یک نمایندگی ایران مانده", [
                "از آبان ۱۴۰۳ آلمان هر سه سرکنسولگری ایران در فرانکفورت، هامبورگ و مونیخ را بست و فقط سفارت برلین باز ماند. "
                "کارهای اداری مربوط به ایران، از گذرنامه تا وکالت‌نامه برای کارهای پدر و مادر، برای خیلی‌ها حالا سفر و هماهنگی بیشتری می‌خواهد."],
                n=2, sources=[(CONSULATES, "AP، آبان ۱۴۰۳")]),
            card("اداره‌ها و زبان", [
                "نوبت Ausländerbehörde، نامه‌هایی که باید سر وقت جوابشان را داد، و زبانی که در آن هنوز آن آدم بااعتمادبه‌نفس همیشگی نیستی. "
                '<a href="/blog/auslanderbehorde-stress-germany/">بخوان: استرس اداره اتباع آلمان</a>'],
                n=3),
        ])
        + cards([ours_card("جلسه با نیک‌مایند از آلمان", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. Krankenkasse معمولاً هزینه را نمی‌دهد، "
            "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آلمان کم‌هزینه‌تر است. روانپزشک‌های ما برای پزشک خودت گزارش کتبی انگلیسی می‌نویسند.",
            'برای پرداخت از آلمان چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · قواعد")])
        + crisis("اگر در خطری",
                 f"در همه‌ی آلمان {num('112')} شماره‌ی اورژانس است. Telefonseelsorge با {num('0800 111 0 111')}، {num('0800 111 0 222')} یا {num('116 123')} شبانه‌روز و رایگان جواب می‌دهد. "
                 "خط‌های محلی هر شهر را در صفحه‌ی همان شهر آورده‌ایم.")
        + f'    {src([(TS_DE, "Hamburg.de، خطوط سراسری")])}\n'
        + reading("درباره‌ی آلمان", [
            ("/blog/regret-immigration-germany/", "پشیمانی از مهاجرت به آلمان: از کجا می‌آید و با آن چه کنی"),
            ("/blog/culture-shock-germany/", "شوک فرهنگی در آلمان: چیزهایی که ایرانی‌ها را غافلگیر می‌کند و اثرش روی روان"),
            ("/blog/iranian-psychiatrist-germany/", "روانپزشک ایرانی در آلمان: کی لازم است و چه راه‌هایی داری"),
            ("/blog/marriage-counseling-germany/", "مشاوره ازدواج در آلمان: وقتی مهاجرت تعادل رابطه را به هم می‌زند"),
        ])
        + others("کشورهای نزدیک", [("/countries/austria/", "اتریش"), ("/countries/switzerland/", "سوئیس"), ("/countries/netherlands/", "هلند"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "mohammadreza-mohseni", "atefeh-mohammadi", "sareh-askari"]

fa = {
    "path": "countries/germany/index.html",
    "description": "روانشناس ایرانی در آلمان: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع Hausarzt و صف Krankenkasse، از هر شهر. صف درمان، اداره‌ها و کارهای ایران بعد از بسته شدن کنسولگری‌ها، و صفحه‌ی هفت شهر از هامبورگ تا مونیخ. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای آلمان",
    "tagline": "هفت شهر، یک زبان.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و نه ارجاع لازم دارد نه بیمه. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، روانشناس بالینی، زوج‌درمانگر، درمانگر کودک و روانپزشک. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [0, 1, 2],
    "faq_h2": "پرسش‌های ایرانی‌های آلمان",
    "faqs": [
        {"q": "Krankenkasse هزینه‌ی جلسه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای نیک‌مایند پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. اگر بیمه یا کارفرما بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "از آلمان چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "هزینه را چطور از آلمان پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت یورویی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که در داروخانه‌ی آلمان پیچیده شود باید از پزشک دارای مجوز در آلمان یا اتحادیه‌ی اروپا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "وقتی در صف Krankenkasse هستم، می‌توانم با شما جلسه داشته باشم؟",
         "a": "بله. وقتی درمان در آلمان شروع شد، بهتر است هر دو درمانگر در جریان باشند."},
    ],
    "cta": {"eb": "از آلمان", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و از کدام شهری. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "Country page Germany (EN)"
en_sections = (
    section("city", head(
        "Germany",
        "Farsi-speaking therapists across Germany, for a community that's mostly new",
        "Wherever you live in Germany, you can book 45-minute online sessions with NikMind, in Farsi or English, with no Hausarzt referral or Krankenkasse queue, at a time that suits you. "
        "We've written a page for seven cities, with local help lines and what makes life there easier or harder.",
        eyebrow_icon="i-globe")
        + prose([
            "The German Economic Institute (IW) counted about <b>162,000</b> people with only Iranian citizenship in Germany at the end of 2024. Counting everyone who came from Iran, the figure is about 256,000, of whom 99,000 have become German citizens.",
            "Two numbers say a lot about everyday life: 40.3% of Iranians without German citizenship have been here three years or less, and 43.3% of Iranian employees have a university degree, "
            "with health care as their largest sector. A lot of the community is highly qualified and still in its first, hardest years.",
        ])
        + f'    {src([(IW, "IW, March 2026"), (IW_PDF, "IW-Kurzbericht 19/2026")])}\n'
        + reg_links("en"),
        comment="COUNTRY: GERMANY")
    + section("country-rules", head(
        "The same in every state",
        "Waiting lists, paperwork, and family matters in Iran",
        None)
        + cards([
            card("Sprechstunde soon, therapy later", [
                f"With statutory insurance you can book a Sprechstunde without a referral, and {num('116117')} helps find appointments, but the German Chamber of Psychotherapists puts the average wait from first conversation to therapy at about 142 days."],
                n=1, lang="en", sources=[(BMG_SPRECH, "Federal Ministry of Health"), (BPTK_WAIT, "Apotheken Umschau, citing BPtK")]),
            card("One Iranian mission left", [
                "Since November 2024 Germany has closed all three Iranian consulates, in Frankfurt, Hamburg and Munich, leaving only the embassy in Berlin. Paperwork for family in Iran now takes more travel and coordination."],
                n=2, lang="en", sources=[(CONSULATES, "AP, Oct 2024")]),
            ours_card("Therapy with NikMind from Germany", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Krankenkassen usually won't pay; "
                "a session usually costs less than an uncovered private session in Germany, though, and we can write letters and session certificates if asked.",
                'There are several ways to pay from Germany; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"Across Germany, {num('112')} is the emergency number. Telefonseelsorge answers free, 24/7, on {num('0800 111 0 111')}, {num('0800 111 0 222')} or {num('116 123')}. Each city page lists its local services.")
        + f'    {src([(TS_DE, "Hamburg.de: national crisis lines")])}\n'
        + reading("About Germany", [
            ("/en/blog/regret-immigration-germany/", "Regret Moving to Germany? Where It Comes From and What Helps"),
            ("/en/blog/culture-shock-germany/", "Culture Shock in Germany: What Surprises Iranians and How It Affects You"),
            ("/en/blog/iranian-psychiatrist-germany/", "Iranian Psychiatrist in Germany: When You Need One and How to Find Care"),
        ], lang="en")
        + others("Nearby countries", [("/en/countries/austria/", "Austria"), ("/en/countries/switzerland/", "Switzerland"), ("/en/countries/netherlands/", "Netherlands"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/germany/index.html",
    "description": "Farsi-speaking therapists for Iranians across Germany: 45-minute online sessions in Farsi or English, no Hausarzt referral or Krankenkasse queue. Waiting lists, paperwork after the consulate closures, and pages for seven cities from Hamburg to Munich. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from anywhere in Germany",
    "tagline": "Seven cities, one language.",
    "subtitle": "Video sessions of 45 minutes, no referral or insurance needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "A psychotherapist, clinical psychologists, a couples therapist, a child therapist and a psychiatrist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [0, 1, 2],
    "faq_h2": "Questions from Iranians in Germany",
    "faqs": [
        {"q": "Will my Krankenkasse pay for sessions?",
         "a": "Usually not, because NikMind's therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What time are sessions from Germany?",
         "a": "Whenever suits you. When you book, we set the session in your local time."},
        {"q": "How do I pay from Germany?",
         "a": "There are several ways: euros, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can your psychiatrist prescribe medication?",
         "a": "A prescription filled at a German pharmacy has to come from a doctor licensed in Germany or the EU. Our psychiatrist can assess you and write an English report for your own doctor."},
    ],
    "cta": {"eb": "From Germany", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and which city you're in. We'll suggest a therapist who has worked with the same thing, at a time that suits you."},
}

PAGES = [fa, en]
