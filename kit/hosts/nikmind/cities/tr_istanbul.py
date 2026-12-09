from me_common import *

S = "صفحه شهر استانبول"
fa_sections = (
    section("city", head(
        "استانبول · ترکیه",
        "روانشناس ایرانی در استانبول، برای شهری که هم خانه است هم محل دیدار",
        "از استانبول، چه این‌طرف بسفر باشی چه آن‌طرف، می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون نوبت بیمارستان و بدون مترجم. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و بعد از آن درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "طبق آمار اداره‌ی مهاجرت ترکیه، تا ۲۱ آبان ۱۴۰۵ نزدیک به نیمی از خارجی‌هایی که با اجازه‌ی اقامت در ترکیه زندگی می‌کنند در استانبول بودند: ۶۳۱٬۰۰۲ نفر. "
            "ایرانی‌ها با ۷۶٬۸۷۶ اقامت در کل ترکیه پنجمین گروه‌اند. این عددها کسانی را که با ورود بدون ویزا آمده‌اند یا شهروند ترکیه شده‌اند نمی‌شمارند.",
        ])
        + f'    {src([(TR_PERMITS, "اداره‌ی مهاجرت ترکیه، ۲۱ آبان ۱۴۰۵")])}\n'
        + clock_block("Europe/Istanbul", "استانبول"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-quake", head(
        "۳ اردیبهشت ۱۴۰۴",
        "زلزله‌ای که خرابی زیادی به بار نیاورد، ولی خواب خیلی‌ها را برد",
        None)
        + cards([
            card("یک ظهر تعطیل، ۶٫۲ ریشتر", [
                "زمین‌لرزه‌ی ۶٫۲ ریشتری کنار سیلیوری تا شب ۱۸۴ پس‌لرزه داشت. وزیر کشور گفت بیش از ۱۰۰ هزار نفر شب را در مسجد، مدرسه و خوابگاه گذراندند. "
                "دست‌کم ۲۳۶ نفر درمان شدند؛ بیشترشان به خاطر پریدن از ساختمان یا حمله‌ی پانیک، نه به خاطر آوار."],
                icon="i-alert", sources=[(IST_QUAKE, "AP، ۴ اردیبهشت ۱۴۰۴")]),
        ])
        + prose([
            "در کار بالینی، این شکل ترس را «اضطراب انتظار» می‌نامیم: آنچه آدم را خسته می‌کند خود زلزله نیست، انتظارش است. "
            "چک کردن سال ساخت ساختمان پیش از امضای قرارداد اجاره، کیف آماده کنار در، از خواب پریدن با عبور هر کامیون. "
            "برای ایرانی‌ای که خاطره‌ی بم یا کرمانشاه را هم با خودش آورده، این صداها آشناتر است.",
            "مراقب بودن بخشی از زندگی در این شهر است. ولی وقتی فکر زلزله هر شب خواب را می‌برد یا بچه‌ها دیگر تنها نمی‌خوابند، "
            "ترس از حدی که به آدم کمک می‌کند گذشته و ارزش دارد درباره‌اش حرف بزنی.",
        ])
        + topics([
            topic("i-moon", "tone-powder", "خوابی که با هر لرزش می‌پرد",
                  "برای اضطراب، بی‌خوابی و حمله‌ی پانیک، روش‌هایی داریم که در همین چند جلسه‌ی اول یاد می‌گیری.",
                  f"{S} · زلزله", "درمان فردی", read=blog("earthquake-anxiety-istanbul")),
            topic("i-baby", "tone-sand", "بچه‌ای که دیگر نمی‌خواهد تنها بخوابد",
                  "درمانگرهای کودک ما به پدر و مادر کمک می‌کنند ترس بچه را جدی بگیرند، بدون اینکه بزرگ‌ترش کنند.",
                  f"{S} · کودک", "کودک و نوجوان"),
        ]),
        cls="section bg-fade-down")
    + section("city-family", head(
        "دیدار در استانبول",
        "شهری که خانواده‌ها در آن همدیگر را می‌بینند و دوباره خداحافظی می‌کنند",
        None)
        + prose([
            "ایرانی‌ها بدون ویزا به ترکیه سفر می‌کنند و طبق آمار وزارت فرهنگ و گردشگری ترکیه، در ۲۰۲۵ سه میلیون و ۵۰ هزار بار آمدند. "
            "برای خیلی از خانواده‌هایی که نیمی‌شان در ایران مانده‌اند و نیمی در اروپا یا آمریکا، ترکیه سال‌هاست جای دیدار است. "
            "اگر تو در استانبول زندگی می‌کنی، احتمالاً میزبان این دیدارها هم هستی.",
        ])
        + f'    {src([(TR_VISITORS, "وزارت فرهنگ و گردشگری ترکیه، ۲۰۲۵"), (TR_REUNION, "The New Arab")])}\n'
        + steps([
            ("دو هفته نقش بازی کردن",
             "پدر و مادر می‌آیند و تو دو هفته همان بچه‌ی همیشگی می‌شوی: خانه مرتب، از خستگی کار حرفی نمی‌زنی، از اختلاف‌ها هم نه. بعد که می‌روند، خستگی‌ای سراغت می‌آید که اسمی برایش نداری."),
            ("خداحافظی‌ای که تکرار می‌شود",
             "هر دیدار به یک خداحافظی ختم می‌شود. اگر هر بار بعد از رفتن آن‌ها چند روز حالت پایین است، این هم نوعی سوگ است که می‌شود درباره‌اش حرف زد."),
            ("میزبان بقیه",
             "برادری که از آلمان می‌آید، دوستی که منتظر ویزاست. استانبول خانه‌ی تو است، ولی برای بقیه ایستگاه. گاهی میزبان همه بودن جایی برای زندگی خودت نمی‌گذارد."),
        ])
        + topics([
            topic("i-heart-handshake", "tone-mint", "جلسه‌ی خانوادگی، وقتی همه کنار هم هستید",
                  "اگر پدر و مادرت چند هفته پیش تو هستند، می‌توانید با هم یک جلسه‌ی آنلاین خانوادگی داشته باشید.",
                  f"{S} · خانواده", "مشاوره خانواده", read=blog("homesickness-family-after-immigration")),
        ]))
    + section("city-help", head(
        "کمک در استانبول",
        "کجا می‌شود کمک گرفت",
        None)
        + cards([
            card("روانپزشک و روانشناس محلی", [
                f"روانپزشکی بیمارستان‌های دولتی را از سامانه‌ی نوبت‌دهی وزارت بهداشت ({num('182')}) می‌شود گرفت. روانشناس‌ها بیشتر خصوصی کار می‌کنند و به ترکی یا انگلیسی. "
                f"برای سؤال‌های اقامت و ویزا، YİMER با شماره‌ی {num('157')} همکار فارسی‌زبان دارد؛ این خط برای کارهای اداری است، نه مشاوره‌ی روانی."],
                icon="i-stethoscope", sources=[(TR_LINES, "TherapyRoute، خط‌های ترکیه"), (TR_YIMER, "NTV، مرداد ۱۴۰۵")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند؛ بیمه‌ی ترکیه هزینه را نمی‌دهد. "
                "ولی نوبت لازم نیست، از همان جلسه‌ی اول به فارسی حرف می‌زنی و لازم نیست مسئله‌ات را برای مترجم توضیح بدهی."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. ترکیه خط ملی پیشگیری از خودکشی ندارد؛ در خطر فوری {num('112')} را بگیر یا به اورژانس نزدیک‌ترین بیمارستان برو. "
                 f"ALO {num('183')} وزارت خانواده شبانه‌روز جواب می‌دهد، به ترکی و با همکارانی که کردی و عربی می‌دانند.")
        + f'    {src([(TR_ALO183, "وزارت خانواده‌ی ترکیه"), (TR_LINES, "TherapyRoute")])}\n'
        + reading("برای خواندن", [
            blog("earthquake-anxiety-istanbul"),
            blog("turkey-residence-permit-stress"),
            blog("homesickness-family-after-immigration"),
        ])
        + near("istanbul", ["tr", "am", "ae"], "شهرهای دیگر ترکیه و کشورهای نزدیک"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "fatemeh-abazari", "farimah-zare", "azin-fathi", "mohammadhossein-farvardin"]

fa = {
    "path": "cities/istanbul/index.html",
    "description": "روانشناس ایرانی در استانبول: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون نوبت بیمارستان. برای اضطراب بعد از زلزله، دیدارها و خداحافظی‌های خانوادگی و فشار زندگی در شهر بزرگ. خط 112 و ALO 183، گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از استانبول",
    "tagline": "شهری که هم خانه است هم ایستگاه؛ حرفش را به فارسی بزن.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند و نوبت بیمارستان لازم ندارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای اضطراب، خانواده و ترس بچه‌ها",
                   "p": "روان‌درمانگر EFT و ACT، روانشناس بالینی، مشاور خانواده و درمانگر کودک. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 2, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از استانبول",
    "faqs": [
        {"q": "از استانبول چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت استانبول هماهنگ می‌کنیم."},
        {"q": "از زلزله‌ی پارسال هنوز شب‌ها می‌ترسم. این طبیعی است یا باید کمک بگیرم؟",
         "a": "مقداری ترس در شهری که زلزله‌خیز است طبیعی است. اگر خواب، کار یا رابطه‌ات را گرفته، یا با هر لرزش کوچک قلبت تند می‌زند، چند جلسه کمک می‌کند ترس به اندازه‌ی واقعی‌اش برگردد."},
        {"q": "پدر و مادرم چند هفته پیش من هستند؛ می‌شود با هم جلسه داشته باشیم؟",
         "a": "بله. جلسه‌ی خانوادگی آنلاین است و می‌توانید کنار هم جلوی یک صفحه بنشینید. وقتش را موقع رزرو هماهنگ کن تا با سفرشان جور شود."},
        {"q": "بیمه‌ی ترکیه هزینه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر برای بیمه یا کارفرما نامه یا گواهی جلسه لازم داشتی، می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از استانبول", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در استانبول چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Istanbul (EN)"
en_sections = (
    section("city", head(
        "Istanbul · Türkiye",
        "A Farsi-speaking therapist in Istanbul, for a city that is both home and a meeting point",
        "Wherever you are in Istanbul, NikMind offers 45-minute online sessions in Farsi or English, with no hospital appointment and no interpreter. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Turkey's migration authority counted 631,002 foreign residence permit holders in Istanbul in November 2026, close to half of the national total. "
            "Iranians hold 76,876 permits across Turkey, the fifth-largest group, and Iranian visitors made just over three million trips to Turkey in 2025, visa-free.",
            "That second number matters if you grew up in an Iranian family abroad. For relatives who can't easily get a European or American visa, "
            "Turkey has long been the place to meet. If you live in Istanbul, you're often the one hosting.",
        ])
        + f'    {src([(TR_PERMITS, "Turkish migration authority, Nov 2026"), (TR_VISITORS, "Culture and Tourism Ministry, 2025"), (TR_REUNION, "The New Arab")])}\n'
        + clock_block("Europe/Istanbul", "Istanbul", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "What comes up in Istanbul",
        "Two things we hear about",
        None)
        + topics([
            topic("i-alert", "tone-coral", "Waiting for the next quake",
                  "The 6.2 quake of 23 April 2025 caused little damage, but more than 100,000 people spent that night in mosques, schools and dorms. "
                  "If the fear hasn't settled since, it's worth talking about.",
                  f"{E} · earthquake", "Individual Therapy", lang="en", read=blog("earthquake-anxiety-istanbul", "en")),
            topic("i-heart-handshake", "tone-mint", "Visits and goodbyes",
                  "Two weeks of being the perfect host, then the airport again. Family sessions work online, with everyone on the same screen.",
                  f"{E} · family", "Family Counseling", lang="en", read=blog("homesickness-family-after-immigration", "en")),
        ])
        + f'    {src([(IST_QUAKE, "AP, 24 April 2025")])}\n'
        + cards([
            card("Local options", [
                f"State hospital psychiatry is booked through the Health Ministry's appointment line ({num('182')}). Most psychologists work privately, in Turkish or English. "
                f"For residence and visa questions, YİMER ({num('157')}) has Farsi-speaking staff; it's an admin line, not counselling."],
                icon="i-stethoscope", lang="en", sources=[(TR_LINES, "TherapyRoute"), (TR_YIMER, "NTV, Aug 2026")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so Turkish insurance won't pay. "
                "But there's no waiting list, and you can switch between Farsi and English in the same session."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. Turkey has no national suicide line: in immediate danger call {num('112')} or go to the nearest hospital emergency department. "
                 f"ALO {num('183')}, run by the Family Ministry, answers 24/7 in Turkish, with Kurdish- and Arabic-speaking staff.")
        + f'    {src([(TR_ALO183, "Turkish Family Ministry"), (TR_LINES, "TherapyRoute")])}\n'
        + reading("More to read", [blog("earthquake-anxiety-istanbul", "en"), blog("turkey-residence-permit-stress", "en")], lang="en")
        + near("istanbul", ["tr", "am", "ae"], "Türkiye and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/istanbul/index.html",
    "description": "Farsi-speaking therapist in Istanbul: 45-minute online sessions in Farsi or English, no hospital appointment. For earthquake anxiety, family visits and goodbyes, and big-city pressure. 112, ALO 183, first conversation free.",
    "h1_sub": "Online sessions in Farsi, from Istanbul",
    "tagline": "Home for you, a meeting point for everyone else.",
    "subtitle": "Video sessions of 45 minutes, no appointment system to wait for. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for anxiety, families and children's fears",
                   "p": "An EFT and ACT therapist, a clinical psychologist, a family counsellor and a child therapist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 2, 3],
    "faq_h2": "Common questions from Istanbul",
    "faqs": [
        {"q": "What times can I book from Istanbul?",
         "a": "Whenever suits you. When you book, we set the session in Istanbul time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "My parents are visiting for a few weeks. Can we have a session together?",
         "a": "Yes. Family sessions are online, so you can sit in front of the same screen. Book a time that fits around their trip."},
        {"q": "I'm still jumpy after the last quake. Is that normal?",
         "a": "Some caution is normal in a city like Istanbul. If it's costing you sleep or your days, a few sessions can bring the fear back to its real size."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "Tell us and we'll switch you to someone else, free. A refund for a session you weren't happy with goes through within 72 hours."},
    ],
    "cta": {"eb": "From Istanbul", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Istanbul. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
