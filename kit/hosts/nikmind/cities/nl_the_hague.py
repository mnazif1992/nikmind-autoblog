from eu_common import *

S = "صفحه شهر لاهه"
fa_sections = (
    section("city", head(
        "لاهه · هلند",
        "روانشناس ایرانی در لاهه، شهری که نیمی از آن از جای دیگری آمده",
        "از لاهه، دلفت و ریسویک می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع huisarts و صف ggz، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "شهرداری لاهه می‌گوید در ۲۰۲۵ در منطقه‌ی لاهه ۵۲۰ سازمان بین‌المللی فعال بوده؛ ۲۱۱ درصد بیشتر از ۲۰۰۵. بیش از نیمی از ساکنان شهر هم ریشه‌ی مهاجر دارند "
            "و بیشترین تراکم مدرسه‌های بین‌المللی هلند در همین منطقه است.",
            "۳٬۴۵۸ نفر با ریشه‌ی ایرانی در لاهه زندگی می‌کنند و ۱٬۲۶۳ نفر دیگر در دلفت، پانزده دقیقه آن‌طرف‌تر؛ جایی که دانشگاه صنعتی‌اش دانشجوهای ایرانی زیادی دارد. "
            "یعنی ایرانی لاهه گاهی کارمند یک دادگاه بین‌المللی است، گاهی دانشجوی دکتری دلفت، و گاهی کسی که سی سال پیش آمده و خانه و مغازه دارد.",
        ])
        + f'    {src([(DH_IO, "شهرداری لاهه، ۲۰۲۵"), (DH_NUMBERS, "The Hague in numbers"), (NL_POP, "allecijfers، به نقل از CBS، ۲۰۲۶")])}\n'
        + clock_block("Europe/Amsterdam", "لاهه"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-family", head(
        "از نگاه یک درمانگر",
        "شهر بین‌المللی، خانواده‌ای که بین چند زبان است",
        None)
        + topics([
            topic("i-users", "tone-mint", "همسری که همراه آمد",
                  "یکی قرارداد سازمان بین‌المللی را گرفت و دیگری کار و دوست‌ها و هویت حرفه‌ای‌اش را جا گذاشت. بعد از چند ماه، تشکر و دلخوری با هم در خانه می‌چرخد.",
                  f"{S} · همسر", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-iranians-abroad/", "بخوان: مشاوره ازدواج برای ایرانیان خارج")),
            topic("i-heart", "tone-powder", "بچه‌ی مدرسه‌ی بین‌المللی",
                  "در مدرسه انگلیسی، در خیابان هلندی، در خانه فارسی. بعضی بچه‌ها راحت بین این‌ها جابه‌جا می‌شوند و بعضی حس می‌کنند در هیچ‌کدام کامل نیستند.",
                  f"{S} · کودک", "کودک و نوجوان",
                  read=("/blog/bilingual-children/", "بخوان: کودک دوزبانه در خانواده‌ی ایرانی")),
            topic("i-briefcase", "tone-sand", "قراردادی که تمام می‌شود",
                  "در شهر سازمان‌ها، کار اغلب پروژه‌ای و چندساله است. پایان قرارداد فقط پایان کار نیست؛ سؤال ماندن یا رفتن، مدرسه‌ی بچه‌ها و اقامت را هم با خودش می‌آورد.",
                  f"{S} · کار", "درمان فردی"),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در لاهه",
        "Hadoks، و خطی که همیشه بیدار است",
        None)
        + cards([
            card("Hadoks: huisartsenpost لاهه", [
                f"وقتی مطب huisarts بسته است، با Hadoks تماس بگیر: {num('070 346 96 69')} (HMC Westeinde) یا {num('070 210 20 60')} (بیمارستان Haga). "
                "بحران روانی هم معمولاً از همین مسیر به تیم ggz می‌رسد."],
                icon="i-phone", sources=[(DH_HAP, "The Hague International Centre")]),
            card("صف ggz", [
                "طبق تحلیل MIND و Radar از داشبورد NZa، میانگین انتظار تا شروع درمان در ggz به ۲۴ هفته رسیده است. "
                "اگر قرار است این ماه‌ها را صبر کنی، لازم نیست تنها صبر کنی."],
                icon="i-clock", sources=[(GGZ_WAIT, "Hart van Nederland، بهمن ۱۴۰۴")]),
            ours_card("جلسه‌ی فارسی یا انگلیسی با نیک‌مایند", [
                "درمانگرهای نیک‌مایند در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. "
                "بیمه‌ی هلند یا بیمه‌ی سازمان‌های بین‌المللی معمولاً هزینه را نمی‌دهد، ولی اگر مدرکی بخواهند نامه و گواهی جلسه می‌نویسیم."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"ما خدمات اورژانسی نداریم. اگر جانت در خطر است، همین حالا {num('112')}. اگر فکر خودکشی داری، 113 شب و روز رایگان جواب می‌دهد ({num('113')} یا {num('0800-0113')})؛ چتش هم باز است و معمولاً انگلیسی هم بلدند.")
        + f'    {src([(NL_113, "Rijksoverheid، 113"), (NL_113_EN, "TherapyRoute")])}\n'
        + reading("برای خواندن", [
            ("/blog/bilingual-children/", "کودک دوزبانه در خانواده‌ی ایرانی مهاجر: زبان، هویت و نگرانی‌های پدر و مادر"),
            ("/blog/long-distance-relationship-immigration/", "رابطه از راه دور بعد از مهاجرت: چطور نگهش داری و کی نگران شوی"),
        ])
        + near("the-hague", ["nl", "be"], "شهرهای دیگر هلند و نزدیک‌ها"))
)

PICK = ["meysam-nikdanesh", "zahra-rezazadeh", "atefeh-mohammadi", "aliakbar-askari", "hadis-negahdari"]

fa = {
    "path": "cities/the-hague/index.html",
    "description": "روانشناس ایرانی در لاهه و دلفت: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی یا انگلیسی، بدون ارجاع huisarts و صف ggz. برای همسر همراه، بچه‌های مدرسه‌ی بین‌المللی و پایان قراردادها. Hadoks، خط 113 و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از لاهه",
    "tagline": "در شهر چندزبانه، یک جلسه به زبان خودت.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند و ارجاع لازم ندارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و برای دانشجوها تخفیف داریم.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای خانواده‌های بین چند فرهنگ",
                   "p": "درمانگر کودک، زوج‌درمانگر و روان‌درمانگرهایی که جلسه به انگلیسی هم دارند.",
                   "pick": PICK},
    "reviews": [0, 3, 4],
    "faq_h2": "پرسش‌های رایج از لاهه",
    "faqs": [
        {"q": "از لاهه چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت لاهه هماهنگ می‌کنیم."},
        {"q": "همسرم فارسی نمی‌داند؛ زوج‌درمانی ممکن است؟",
         "a": "بله. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند. موقع رزرو بگو تا هماهنگ شود."},
        {"q": "برای فرزندم که در مدرسه‌ی بین‌المللی است هم جلسه دارید؟",
         "a": "بله، درمانگر کودک و نوجوان داریم. معمولاً اول با پدر و مادر صحبت می‌شود و بعد بسته به سن و شرایط بچه تصمیم می‌گیریم."},
        {"q": "بیمه‌ی سازمانم هزینه را برمی‌گرداند؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از لاهه", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در خانه یا کار چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page The Hague (EN)"
en_sections = (
    section("city", head(
        "The Hague · Netherlands",
        "A Farsi- and English-speaking therapist in The Hague, the international city",
        "In The Hague, Delft or Rijswijk, NikMind offers 45-minute online sessions in Farsi or English, with no huisarts referral and no ggz waiting list, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("520 international organisations", [
                "The city counted 520 international organisations in The Hague region in 2025, up 211% since 2005, and the region has the country's highest concentration of international schools.",
                "Behind those numbers are families: one partner on a contract with a court or agency, the other rebuilding a career, children moving between English at school, Dutch outside and Farsi at home."],
                n=1, lang="en", sources=[(DH_IO, "City of The Hague, 2025"), (DH_NUMBERS, "The Hague in numbers")]),
            card("The Hague and Delft", [
                "About 3,460 people of Iranian origin live in The Hague and almost 1,300 in Delft next door, many linked to its technical university (CBS via allecijfers)."],
                n=2, lang="en", sources=[(NL_POP, "allecijfers, from CBS, 2026")]),
        ])
        + clock_block("Europe/Amsterdam", "The Hague", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in The Hague",
        "Hadoks out of hours, and a long ggz queue",
        None)
        + topics([
            topic("i-users", "tone-mint", "The accompanying partner",
                  "Gratitude and resentment can share a home when one career moved and the other paused. Couples sessions in English or Farsi.",
                  f"{E} · couples", "Couples Therapy",
                  read=("/en/blog/marriage-counseling-iranians-abroad/", "Read: Online Couples Therapy for Iranians Abroad"), lang="en"),
            topic("i-heart", "tone-powder", "Third-culture kids",
                  "Some children glide between languages; others feel they don't fully belong to any. Our child therapists start with the parents.",
                  f"{E} · children", "Child & Adolescent",
                  read=("/en/blog/bilingual-children/", "Read: Raising Bilingual Children"), lang="en"),
        ])
        + cards([
            card("Hadoks (out-of-hours GP)", [
                f"When your GP is closed, call Hadoks on {num('070 346 96 69')} (HMC Westeinde) or {num('070 210 20 60')} (Haga hospital)."],
                icon="i-phone", lang="en", sources=[(DH_HAP, "The Hague International Centre")]),
            card("The ggz wait", [
                "An analysis of NZa data by MIND and Radar put the average wait to start ggz treatment at 24 weeks."],
                icon="i-clock", lang="en", sources=[(GGZ_WAIT, "Hart van Nederland, Feb 2026")]),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind can't respond to emergencies. Call {num('112')} if there's immediate danger. The 113 suicide prevention line ({num('113')} or {num('0800-0113')}) and its chat run around the clock, and English is usually possible.")
        + f'    {src([(NL_113, "Rijksoverheid: 113"), (NL_113_EN, "TherapyRoute")])}\n'
        + reading("More to read", [
            ("/en/blog/bilingual-children/", "Raising Bilingual Children in an Iranian Family Abroad"),
            ("/en/blog/long-distance-relationship-immigration/", "Long Distance Relationship After Moving Abroad"),
        ], lang="en")
        + near("the-hague", ["nl", "be"], "More in the Netherlands and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/the-hague/index.html",
    "description": "Farsi- and English-speaking therapist in The Hague and Delft: 45-minute online sessions, no huisarts referral or ggz wait. For accompanying partners, third-culture kids and contracts that end. Hadoks, 113 and first conversation free.",
    "h1_sub": "Online sessions in Farsi or English, from The Hague",
    "tagline": "In a city of many languages, a session in yours.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for families between cultures",
                   "p": "A child therapist, a couples therapist and psychotherapists who also work in English.",
                   "pick": PICK},
    "reviews": [0, 3, 4],
    "faq_h2": "Common questions from The Hague",
    "faqs": [
        {"q": "What times can I book from The Hague?",
         "a": "Whenever suits you. When you book, we set the session in Dutch time."},
        {"q": "My partner doesn't speak Farsi. Can we do couples therapy in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Do you see children from international schools?",
         "a": "Yes. Our child and adolescent therapists usually start with the parents, then decide on next steps depending on the child's age."},
        {"q": "Will my organisation's insurance reimburse sessions?",
         "a": "Usually not, because our therapists are licensed in Iran. If your insurer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it's processed within 72 hours."},
    ],
    "cta": {"eb": "From The Hague", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy at home or at work. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
