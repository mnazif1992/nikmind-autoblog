from eu_common import *

S = "صفحه شهر روتردام"
fa_sections = (
    section("city", head(
        "روتردام · هلند",
        "روانشناس ایرانی در روتردام، شهری که خودش از زیر آوار برخاست",
        "از روتردام و اطرافش می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع huisarts و صف ggz، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "روتردام هر سال ۱۴ مه بمباران ۱۹۴۰ را یاد می‌کند؛ روزی که مرکز شهر از بین رفت. در ۲۰۰۹ متن این مراسم را تینا رحیمی نوشت، فیلسوفی از دانشگاه اراسموس که "
            "سال ۱۹۷۵ در ارومیه به دنیا آمده بود. او از بمباران کرمانشاه و ارومیه در جنگ و پناه بردن به زیرزمین‌ها نوشت، از چهار سال زندگی بی‌مدرک در آنکارا، "
            "و از روزی در ۱۳۷۰ که خانواده‌اش به کولسینگل رسیدند و پرسیدند: مرکز این شهر کجاست؟",
            "برای او روتردام شهری بود که قلبش را از دست داده و با ساختن دوباره زنده مانده. این تصویر برای خیلی از ایرانی‌های این شهر آشناست. "
            "از نگاه یک درمانگر، نسلی که کودکی‌اش با آژیر و پناهگاه گذشت حالا چهل‌وچندساله است؛ و گاهی یک صدای بلند، یک خبر، یا سؤال ساده‌ی بچه‌ی خودش، آن ترس قدیمی را برمی‌گرداند.",
        ])
        + f'    {src([(RDAM_RAHIMY, "آرشیو شهر روتردام، «شهرهای ویران»، ۲۰۰۹")])}\n'
        + clock_block("Europe/Amsterdam", "روتردام"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-pressure", head(
        "روتردام امروز",
        "شهر کار، بندر و دانشگاه",
        f"طبق داده‌های CBS که allecijfers منتشر کرده، {fa_num('4,102').replace(',', '٬')} نفر با ریشه‌ی ایرانی در روتردام زندگی می‌کنند؛ بعد از آمستردام، بیشترین در هلند.")
        + cards([
            card("خاطره‌ای که دیر به حرف می‌آید", [
                "خیلی‌ها سال‌ها بعد از جنگ و فرار، تازه وقتی زندگی آرام شده، کابوس یا اضطراب بی‌دلیل را تجربه می‌کنند. این اتفاق عجیب نیست؛ ذهن وقتی خطر رفته، فرصت پیدا می‌کند عقب‌مانده‌ها را مرور کند. "
                "درمان کمک می‌کند این خاطره‌ها جای درست خود را پیدا کنند."],
                n=1),
            card("پدر و مادری که همه‌چیز را از نو ساختند", [
                "نسل اول با کار سخت زندگی را از صفر ساخت و کمتر فرصت حرف زدن داشت. بچه‌هایشان که در هلند بزرگ شده‌اند، گاهی سکوت خانه را بهتر از قصه‌ها می‌شناسند. "
                "جلسه‌ی خانوادگی جایی است که این دو نسل بتوانند به هم برسند. "
                '<a href="/blog/family-counseling-iranians-abroad/">بخوان: مشاوره خانواده برای ایرانیان خارج از کشور</a>'],
                n=2),
            card("دانشجو و پژوهشگر اراسموس", [
                "قرارداد کوتاه، مقاله‌ای که باید زود برسد و خانه‌ای که پیدا نمی‌شود. برای دانشجوی غیراروپایی، اقامت هم به ثبت‌نام بسته است؛ پس فشار درس فقط درسی نیست."],
                n=3),
        ])
        + f'    {src([(NL_POP, "allecijfers، به نقل از CBS، ۲۰۲۶"), (NL_TUE, "NOS، خرداد ۱۴۰۵")])}\n',
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در روتردام",
        "دو huisartsenpost، دو طرف رودخانه",
        None)
        + cards([
            card("Huisartsenpost روتردام", [
                f"وقتی مطب huisarts بسته است، جنوب شهر با {num('010 290 9888')} (Maasstadweg) تماس بگیر. شمال رودخانه، huisartsenpost کنار بیمارستان فرانسیسکوس در Kleiweg است. "
                "بحران روانی هم معمولاً از همین مسیر به تیم ggz می‌رسد."],
                icon="i-phone", sources=[(RDAM_HAP, "Rotterdam University of Applied Sciences")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای نیک‌مایند در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی هلند هزینه را نمی‌دهد، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در هلند کم‌هزینه‌تر است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('112')} را بگیر. 113 Zelfmoordpreventie با {num('113')} یا {num('0800-0113')} و چت 113.nl شبانه‌روز جواب می‌دهد. "
                 f"اگر فقط می‌خواهی با کسی حرف بزنی، De Luisterlijn با {num('088 0767 000')} هم شب و روز بیدار است (به هلندی).")
        + f'    {src([(NL_113, "Rijksoverheid، 113"), (NL_LUISTER, "GGZ Totaal، De Luisterlijn")])}\n'
        + reading("برای خواندن", [
            ("/blog/family-counseling-iranians-abroad/", "مشاوره خانواده برای ایرانیان خارج از کشور: وقتی نقش‌ها در خانه جابه‌جا می‌شوند"),
            ("/blog/news-anxiety-iran-abroad/", "اضطراب اخبار ایران از دور: باخبر بمان، غرق نشو"),
        ])
        + near("rotterdam", ["nl", "be"], "شهرهای دیگر هلند و نزدیک‌ها"))
)

PICK = ["meysam-nikdanesh", "farimah-farhangi", "mina-ansari", "sadaf-mafhoom", "fatemeh-abazari"]

fa = {
    "path": "cities/rotterdam/index.html",
    "description": "روانشناس ایرانی در روتردام: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع huisarts و صف ggz. برای خاطره‌های جنگ و مهاجرت که دیر به حرف می‌آیند، خانواده‌ی دونسلی و فشار دانشگاه. خط 113 و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از روتردام",
    "tagline": "شهری که از نو ساخته شد، جای خوبی برای از نو ساختن است.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند. ارجاع لازم نیست، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و برای دانشجوها تخفیف داریم.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای خاطره‌های قدیمی و خانواده",
                   "p": "درمانگر تحلیلی، روان‌درمانگرها و مشاور خانواده. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [2, 3, 4],
    "faq_h2": "پرسش‌های رایج از روتردام",
    "faqs": [
        {"q": "از روتردام چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت روتردام هماهنگ می‌کنیم."},
        {"q": "سال‌ها از جنگ و مهاجرت گذشته؛ چرا حالا اذیتم می‌کند؟",
         "a": "خیلی وقت‌ها ذهن تا وقتی درگیر بقاست، فرصت پردازش ندارد. وقتی زندگی آرام‌تر می‌شود، خاطره‌ها برمی‌گردند. این نشانه‌ی ضعف نیست و می‌شود رویش کار کرد."},
        {"q": "می‌خواهم با پدر یا مادرم جلسه‌ی مشترک داشته باشیم؛ ممکن است؟",
         "a": "بله. جلسه‌ی خانوادگی آنلاین داریم، حتی اگر هر کدام در شهر یا کشور دیگری باشید. فارسی یا انگلیسی، هر کدام برای همه راحت‌تر است."},
        {"q": "بیمه‌ی هلند هزینه را برمی‌گرداند؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه یا کارفرما مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از روتردام", "h2": "از یک گفت‌وگوی ۲۰ دقیقه‌ای شروع کن",
            "p": "بگو چه چیزی برگشته یا سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Rotterdam (EN)"
en_sections = (
    section("city", head(
        "Rotterdam · Netherlands",
        "A Farsi-speaking therapist in Rotterdam, the city that rebuilt itself",
        "In Rotterdam and around, NikMind offers 45-minute online sessions in Farsi or English, with no huisarts referral and no ggz waiting list, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("\"Where is the centre of this city?\"", [
                "In 2009 Rotterdam's 14 May essay, remembering the 1940 bombing, was written by Tina Rahimy, an Erasmus University philosopher born in Urmia in 1975. "
                "She wrote about shelters during the bombing of Iranian cities, four undocumented years in Ankara, and arriving on the Coolsingel in 1991 asking where the centre was.",
                "For her, Rotterdam was a city that lost its heart and kept living by rebuilding. Many children of that generation are now raising teenagers of their own, and sometimes a loud noise or the news brings old fear back."],
                n=1, lang="en", sources=[(RDAM_RAHIMY, "Rotterdam City Archives, 2009")]),
            card("A working city", [
                "About 4,100 people of Iranian origin live in Rotterdam, second only to Amsterdam (CBS via allecijfers). Port jobs, Erasmus MC, Erasmus University: a lot of people here are too busy rebuilding to talk about how they feel."],
                n=2, lang="en", sources=[(NL_POP, "allecijfers, from CBS, 2026")]),
        ])
        + clock_block("Europe/Amsterdam", "Rotterdam", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Rotterdam",
        "Two out-of-hours GP posts, either side of the river",
        None)
        + topics([
            topic("i-users", "tone-mint", "Second generation and parents",
                  "You grew up Dutch; your parents grew up through a war. Family sessions, in English or Farsi, can help both sides hear each other.",
                  f"{E} · family", "Family Therapy",
                  read=("/en/blog/family-counseling-iranians-abroad/", "Read: Family Therapy in Farsi"), lang="en"),
            topic("i-heart", "tone-powder", "When old memories return",
                  "Nightmares, startle, a sudden anxiety years after you thought you'd moved on. It's common, and it can be worked with.",
                  f"{E} · memories", "Individual Therapy", lang="en"),
        ])
        + cards([
            card("Huisartsenpost Rotterdam", [
                f"South of the river call {num('010 290 9888')} (Maasstadweg); north, the post is at the Franciscus hospital on Kleiweg. A mental health crisis usually reaches the ggz team this way."],
                icon="i-phone", lang="en", sources=[(RDAM_HAP, "Rotterdam University of Applied Sciences")]),
            ours_card("Sessions with NikMind", [
                "Our therapists are based in Tehran and licensed by Iran's Psychology and Counselling Organization or Medical Council. Dutch insurance won't cover them, but a session generally costs less than an uncovered private one in the Netherlands."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"We don't run an emergency service. If you're in danger now, dial {num('112')}. For suicidal thoughts, 113 is free day and night ({num('113')}, {num('0800-0113')} or chat at 113.nl), and De Luisterlijn listens on {num('088 0767 000')} in Dutch.")
        + f'    {src([(NL_113, "Rijksoverheid: 113"), (NL_113_EN, "TherapyRoute")])}\n'
        + reading("More to read", [
            ("/en/blog/family-counseling-iranians-abroad/", "Family Therapy in Farsi: Help for Iranian Families Adjusting to Life Abroad"),
            ("/en/blog/news-anxiety-iran-abroad/", "News Anxiety in the Iranian Diaspora: Staying Informed Without Drowning"),
        ], lang="en")
        + near("rotterdam", ["nl", "be"], "More in the Netherlands and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/rotterdam/index.html",
    "description": "Farsi-speaking therapist in Rotterdam: 45-minute online sessions in Farsi or English, no huisarts referral or ggz wait. For old war and migration memories, two-generation families and university pressure. 113 and first conversation free.",
    "h1_sub": "Online sessions in Farsi, from Rotterdam",
    "tagline": "A rebuilt city is a good place to rebuild.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for old memories and family",
                   "p": "An analytic therapist, psychotherapists and a family counsellor. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [2, 3, 4],
    "faq_h2": "Common questions from Rotterdam",
    "faqs": [
        {"q": "What times can I book from Rotterdam?",
         "a": "Whenever suits you. When you book, we set the session in Rotterdam time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can my parent and I have a session together?",
         "a": "Yes. We run family sessions online, even if you're in different cities or countries, in Farsi or English."},
        {"q": "It's been decades since the war. Why is it bothering me now?",
         "a": "While you're busy surviving, the mind often has no room to process. When life gets calmer, memories can surface. It isn't weakness, and it can be worked through."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it's processed within 72 hours."},
    ],
    "cta": {"eb": "From Rotterdam", "h2": "Start with a free 20-minute conversation",
            "p": "Tell us what has come back or become heavy. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
