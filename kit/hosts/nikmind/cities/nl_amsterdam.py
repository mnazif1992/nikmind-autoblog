from eu_common import *

S = "صفحه شهر آمستردام"
fa_sections = (
    section("city", head(
        "آمستردام · هلند",
        "روانشناس ایرانی در آمستردام، وقتی خانه هنوز «موقت» است",
        "از آمستردام و آمستلفین می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع huisarts و صف ggz، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("۱۰ سال برای یک خانه", [
                "شهرداری آمستردام می‌گوید میانگین انتظار برای خانه‌ی اجتماعی (sociale huur) در ۲۰۲۴ به ۹٫۸ سال رسید؛ کمتر از قبل، ولی هنوز نزدیک ده سال. "
                "نتیجه را خیلی از ایرانی‌های شهر می‌شناسند: اتاق اجاره‌ای دست‌دوم، قرارداد یک‌ساله، و جابه‌جایی پشت جابه‌جایی.",
                "از نگاه یک درمانگر، نداشتن خانه‌ی ثابت فقط مشکل مالی نیست. وقتی هر سال باید وسایلت را جمع کنی، ذهن هم یاد نمی‌گیرد آرام بگیرد؛ "
                "برنامه‌ی بچه‌دار شدن، خرید یک مبل یا حتی دعوت دوست‌ها به تعویق می‌افتد. "
                '<a href="/blog/housing-stress-netherlands/">بخوان: استرس پیدا کردن خانه در هلند</a>'],
                icon="i-map-pin", sources=[(AMS_WAIT, "گزارش شهرداری آمستردام، اردیبهشت ۱۴۰۵")]),
            card("بزرگ‌ترین جمع ایرانی هلند", [
                "طبق داده‌های CBS که allecijfers منتشر کرده، ۵٬۸۳۹ نفر با ریشه‌ی ایرانی در شهر آمستردام زندگی می‌کنند و ۱٬۰۳۲ نفر دیگر در آمستلفین کنارش. "
                "بیشتر از هر شهر دیگر هلند، ولی پراکنده در محله‌ها؛ دیدن هم‌زبان‌ها اغلب برنامه‌ریزی می‌خواهد."],
                icon="i-users", sources=[(NL_POP, "allecijfers، به نقل از CBS، ۲۰۲۶")]),
        ])
        + clock_block("Europe/Amsterdam", "آمستردام"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-life", head(
        "سه موقعیت آشنا",
        "آمستردام شهر کار است؛ گاهی بیش از حد",
        None)
        + topics([
            topic("i-briefcase", "tone-sand", "کارمند kennismigrant",
                  "اقامتت به سقف حقوق بسته است و از دی ۱۴۰۵ معافیت مالیاتی ۳۰ درصد برای تازه‌واردها ۲۷ درصد می‌شود و سقف درآمد لازم بالاتر می‌رود. حساب‌کتاب‌های آخر ماه دوباره عوض می‌شود.",
                  f"{S} · کار", "درمان فردی"),
            topic("i-users", "tone-mint", "دو نفر در یک استودیو",
                  "کار از خانه، یک اتاق، دو لپ‌تاپ. دعواها دیگر جای فرار ندارند. زوج‌درمانی کمک می‌کند حرف‌ها پیش از انفجار گفته شوند.",
                  f"{S} · زوج", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-iranians-abroad/", "بخوان: مشاوره ازدواج برای ایرانیان خارج")),
            topic("i-heart", "tone-powder", "رک‌گویی هلندی",
                  "همکار می‌گوید ایده‌ات «بد» است و فردا با تو قهوه می‌خورد. برای کسی که با تعارف بزرگ شده، این صراحت اول زخم می‌زند و بعد شاید آزاد کند.",
                  f"{S} · فرهنگ", "درمان فردی",
                  read=("/blog/culture-shock-after-immigration/", "بخوان: شوک فرهنگی بعد از مهاجرت")),
        ])
        + f'    {src([(NL_27, "Business.gov.nl، قاعده‌ی ۲۷ درصد")])}\n',
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در آمستردام",
        "شب و آخر هفته، اول huisartsenpost",
        None)
        + cards([
            card("Huisartsenpost آمستردام", [
                f"وقتی مطب huisarts بسته است، با {num('088 003 0600')} تماس بگیر. برای بحران روانی هم مسیر معمول همین است: اول پزشک کشیک، بعد اگر لازم بود تیم بحران ggz."],
                icon="i-phone", sources=[(AMS_HAP, "I amsterdam")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "جلسه با درمانگری است که در تهران کار می‌کند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارد. zorgverzekering این را بازپرداخت نمی‌کند؛ "
                "با این حال یک جلسه معمولاً از جلسه‌ی خصوصی بی‌بیمه در آمستردام ارزان‌تر درمی‌آید و صف هم ندارد."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('112')} را بگیر. خط پیشگیری از خودکشی {num('113')} (یا {num('0800-0113')}) و چت 113.nl رایگان و شبانه‌روزی‌اند و اغلب به انگلیسی هم جواب می‌دهند.")
        + f'    {src([(NL_113, "Rijksoverheid، 113"), (NL_113_EN, "TherapyRoute، خطوط بحران هلند")])}\n'
        + reading("برای خواندن", [
            ("/blog/housing-stress-netherlands/", "استرس پیدا کردن خانه در هلند: وقتی اتاق‌های موقت زندگی‌ات را معلق نگه می‌دارند"),
            ("/blog/culture-shock-after-immigration/", "شوک فرهنگی بعد از مهاجرت: مراحلش، غافلگیری‌ها و راه سازگاری"),
        ])
        + near("amsterdam", ["nl", "be"], "شهرهای دیگر هلند و نزدیک‌ها"))
)

PICK = ["meysam-nikdanesh", "mohammadhossein-farvardin", "farimah-zare", "aliakbar-askari", "elham-shariati"]

fa = {
    "path": "cities/amsterdam/index.html",
    "description": "روانشناس ایرانی در آمستردام: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع huisarts و صف ggz. برای خانه‌های موقت، فشار کار kennismigrant و رابطه در فضای کوچک. خط 113 و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از آمستردام",
    "tagline": "خانه موقت است؛ حال خوبت نباید موقت باشد.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند، ارجاع لازم نیست و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است. دانشجوها تخفیف دارند.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای فشار کار، رابطه و بی‌ثباتی",
                   "p": "روان‌درمانگرهای EFT و ACT، درمان تحلیلی و زوج‌درمانی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 1, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از آمستردام",
    "faqs": [
        {"q": "از آمستردام چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت آمستردام هماهنگ می‌کنیم."},
        {"q": "در صف ggz هستم؛ می‌توانم تا آن موقع با شما جلسه داشته باشم؟",
         "a": "بله. خیلی‌ها ماه‌های انتظار را با جلسه‌ی فارسی می‌گذرانند. وقتی درمان در هلند شروع شد، بهتر است هر دو درمانگر در جریان باشند."},
        {"q": "همسرم هلندی است و فارسی نمی‌داند؛ زوج‌درمانی ممکن است؟",
         "a": "بله. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی دارند. موقع رزرو بگو تا هماهنگ شود."},
        {"q": "هر سال خانه عوض می‌کنیم و حالم با هر جابه‌جایی بدتر می‌شود؛ طبیعی است؟",
         "a": "خیلی‌ها همین را تجربه می‌کنند. بی‌ثباتی خانه روی خواب، تمرکز و رابطه اثر می‌گذارد. در جلسه می‌شود دید چه چیزی را، حتی در خانه‌ی موقت، می‌شود ثابت نگه داشت."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از آمستردام", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در آمستردام چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Amsterdam (EN)"
en_sections = (
    section("city", head(
        "Amsterdam · Netherlands",
        "A Farsi-speaking therapist in Amsterdam, for lives lived in temporary rooms",
        "In Amsterdam or Amstelveen, NikMind offers 45-minute online sessions in Farsi or English with no huisarts referral and no ggz waiting list, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + prose([
            "The city says the average wait for social housing fell to 9.8 years in 2024. Most newcomers never get near that list, so life happens in sublets and one-year contracts. "
            "Moving every year has a cost that doesn't show up in the rent: plans get postponed, and part of you never quite unpacks.",
            "Amsterdam also has the country's largest Iranian-origin community, 5,839 people according to CBS figures, with another 1,032 in Amstelveen. "
            "Many second-generation Dutch-Iranians grew up here and now navigate between a Dutch directness at work and a Persian politeness at home.",
        ])
        + f'    {src([(AMS_WAIT, "City of Amsterdam, May 2026"), (NL_POP, "allecijfers, from CBS, 2026")])}\n'
        + clock_block("Europe/Amsterdam", "Amsterdam", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Amsterdam",
        "Out of hours, start with the huisartsenpost",
        None)
        + topics([
            topic("i-briefcase", "tone-sand", "Knowledge migrants and the 27% rule",
                  "From January 2027 the tax-free expat allowance drops from 30% to 27% for most newcomers, and the salary threshold rises. Money worries and a permit tied to your job make it hard to switch off.",
                  f"{E} · work", "Individual Therapy", lang="en"),
            topic("i-users", "tone-mint", "Mixed couples in small flats",
                  "Two cultures, one studio, both working from home. Couples sessions in English or Farsi, whichever works for you both.",
                  f"{E} · couples", "Couples Therapy",
                  read=("/en/blog/marriage-counseling-iranians-abroad/", "Read: Online Couples Therapy for Iranians Abroad"), lang="en"),
        ])
        + f'    {src([(NL_27, "Business.gov.nl")])}\n'
        + cards([
            card("Huisartsenpost Amsterdam", [
                f"When your GP practice is closed, call {num('088 003 0600')}. In a mental health crisis, the out-of-hours GP is usually the way into the ggz crisis team."],
                icon="i-phone", lang="en", sources=[(AMS_HAP, "I amsterdam")]),
            ours_card("Sessions with NikMind", [
                "Sessions are with therapists in Tehran who hold licences from Iran's Psychology and Counselling Organization or Medical Council. Your zorgverzekering won't reimburse them, "
                "though one session usually comes in under the price of a private, uncovered one in Amsterdam."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. 113 Suicide Prevention answers free, 24/7, on {num('113')} or {num('0800-0113')} and by chat at 113.nl, often in English.")
        + f'    {src([(NL_113, "Rijksoverheid: 113"), (NL_113_EN, "TherapyRoute")])}\n'
        + reading("More to read", [
            ("/en/blog/housing-stress-netherlands/", "Housing Stress Netherlands: When Temporary Rooms Keep Your Life on Hold"),
            ("/en/blog/culture-shock-after-immigration/", "Culture Shock After Moving Abroad: Stages, Surprises and How to Adjust"),
        ], lang="en")
        + near("amsterdam", ["nl", "be"], "More in the Netherlands and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/amsterdam/index.html",
    "description": "Farsi-speaking therapist in Amsterdam: 45-minute online sessions in Farsi or English, no huisarts referral or ggz wait. For housing instability, knowledge-migrant work pressure and couples in small flats. 113 and first conversation free.",
    "h1_sub": "Online sessions in Farsi, from Amsterdam",
    "tagline": "The flat is temporary. Feeling better shouldn't be.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for work pressure, relationships and instability",
                   "p": "EFT and ACT, analytic therapy and couples work. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 1, 3],
    "faq_h2": "Common questions from Amsterdam",
    "faqs": [
        {"q": "What times can I book from Amsterdam?",
         "a": "Whenever suits you. When you book, we set the session in Amsterdam time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "I'm on a ggz waiting list. Can I see you in the meantime?",
         "a": "Yes. Many people use the waiting months this way. Once Dutch treatment starts, it helps if both therapists know."},
        {"q": "We move every year and I feel worse with each move. Is that normal?",
         "a": "Very common. Housing instability affects sleep, focus and relationships. Sessions can help you find what can stay steady even in a temporary flat."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Tell us and we'll switch you to someone else, free. A refund for a session you weren't happy with goes through within 72 hours."},
    ],
    "cta": {"eb": "From Amsterdam", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Amsterdam. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
