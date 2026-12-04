from eu_common import *

S = "صفحه شهر پاریس"
fa_sections = (
    section("city", head(
        "پاریس · فرانسه",
        "روانشناس ایرانی در پاریس، بین کوچه‌ی آنتروپرنور و صف پرفکتور",
        "از پاریس و حومه‌اش می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون صف médecin traitant، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "در منطقه‌ی ۱۵ پاریس، کوچه‌ی آنتروپرنور (Rue des Entrepreneurs) و خیابان‌های کنارش از اواخر دهه‌ی ۵۰ خورشیدی به «تهران کوچک» معروف شده‌اند. "
            "پیش از انقلاب، طبق پژوهشی در مجله‌ی Migrations Société، فقط ۵٬۹۴۴ ایرانی در کل فرانسه بودند؛ بعد از ۱۳۵۷ این عدد چند برابر شد و پاریس مرکز تبعیدی‌ها و خانواده‌هایشان شد.",
            "آن نسل حالا هفتاد و هشتادساله است. از نگاه یک درمانگر، جاهایی که در جلسه به آن برمی‌گردیم زیاد آشناست: پدر و مادری که «موقت» آمدند و چهل سال ماندند، "
            "بچه‌هایی که فرانسوی بزرگ شدند و حالا مراقب همان پدر و مادرند، و فاصله‌ی نسلی که ویدا ناصحی‌بهنام، جامعه‌شناس، درباره‌ی خانواده‌های ایرانی در تبعید فرانسه نوشته است.",
        ])
        + f'    {src([(PAR_15, "Sortiraparis، مهر ۱۴۰۴"), (FR_1978, "Migrations Société، ۲۰۱۵"), (PAR_FAMILY, "CEMOTI، ناصحی‌بهنام")])}\n'
        + clock_block("Europe/Paris", "پاریس"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-wait", head(
        "نسل تازه‌تر",
        "سالی یک بار، دوباره ثابت کن که حق ماندن داری",
        None)
        + cards([
            card("نوبتی که بعد از انقضا می‌رسد", [
                "در گزارش تیر ۱۴۰۵ نهاد مدافع حقوق (Défenseur des droits) نمونه‌ای از پرفکتور پلیس پاریس آمده: کسی که دسامبر ۲۰۲۵ برای تمدید اقامت وقت گرفت و نوبتش به سپتامبر ۲۰۲۶ افتاد؛ "
                "سه ماه بعد از تمام شدن کارت اقامتش. پاریس پرحجم‌ترین پرفکتور کشور است با میانگین حدود ۱۱۹ هزار درخواست در سال.",
                "در این فاصله، کار، اجاره و بیمه همه به یک کاغذ موقت بسته است. بی‌خوابی، چک کردن مدام ایمیل و حس اینکه زندگی‌ات در دست یک سامانه است، از رایج‌ترین چیزهایی است که می‌شنویم. "
                '<a href="/blog/titre-de-sejour-renewal-stress/">بخوان: استرس تمدید اقامت فرانسه</a>'],
                icon="i-clock", sources=[(FR_DDD, "Défenseur des droits، تیر ۱۴۰۵")]),
        ])
        + topics([
            topic("i-users", "tone-mint", "مراقبت از پدر و مادر",
                  "نسل اول پیر می‌شود؛ بیماری، تنهایی یا داغ همسر. فرزندی که خودش کار و بچه دارد، وسط ایستاده و احساس گناه رهایش نمی‌کند.",
                  f"{S} · خانواده", "درمان فردی",
                  read=("/blog/family-counseling-iranians-abroad/", "بخوان: مشاوره خانواده برای ایرانیان خارج")),
            topic("i-heart", "tone-powder", "نوجوان پاریسی، خانه‌ی ایرانی",
                  "در مدرسه فرانسوی است و در خانه انتظار دیگری از او هست. گفت‌وگو جواب بهتری از کنترل می‌دهد، و گاهی به یک نفر سوم نیاز دارد.",
                  f"{S} · نوجوان", "کودک و نوجوان"),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در پاریس",
        "۳۱۱۴، و خطی که انگلیسی جواب می‌دهد",
        None)
        + cards([
            card("3114 و SOS Amitié", [
                f"{num('3114')} خط ملی پیشگیری از خودکشی است: رایگان، شبانه‌روزی، با متخصص سلامت روان پشت خط. "
                f"SOS Amitié با {num('09 72 39 40 50')} برای حرف زدن، شب و روز. اگر انگلیسی راحت‌تری، SOS Help با {num('01 46 21 46 46')}."],
                icon="i-phone", sources=[(FR_3114, "sante.fr، ۳۱۱۴"), (FR_LINES, "sante.fr، خطوط کمک")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای نیک‌مایند در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. Assurance Maladie هزینه را نمی‌دهد، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بازپرداخت در پاریس کم‌هزینه‌تر است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('15')} (SAMU) یا {num('112')} را بگیر. {num('3114')} شبانه‌روز جواب می‌دهد.")
        + reading("برای خواندن", [
            ("/blog/titre-de-sejour-renewal-stress/", "استرس تمدید اقامت فرانسه: وقتی هر سال پرونده‌ات را از نو می‌سازی"),
            ("/blog/family-counseling-iranians-abroad/", "مشاوره خانواده برای ایرانیان خارج از کشور: وقتی نقش‌ها در خانه جابه‌جا می‌شوند"),
            ("/blog/returning-to-iran-after-immigration/", "بازگشت به ایران بعد از مهاجرت: وقتی برگشتن هم سخت است"),
        ])
        + near("paris", ["fr", "be", "uk"], "فرانسه و کشورهای نزدیک"))
)

PICK = ["meysam-nikdanesh", "saeedeh-izadi", "fatemeh-shabani", "mohammadreza-daroonparvar", "mahsa-naseri"]

fa = {
    "path": "cities/paris/index.html",
    "description": "روانشناس ایرانی در پاریس: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی برای انتظار تمدید اقامت در پرفکتور، مراقبت از پدر و مادر سالمند و نوجوان دوفرهنگی. خط ۳۱۱۴، SOS Help و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از پاریس",
    "tagline": "دو نسل ایرانی در یک شهر؛ هر کدام با بار خودش.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند و ارجاع لازم ندارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و برای دانشجوها تخفیف داریم.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای اضطراب، خانواده و نوجوان",
                   "p": "روان‌درمانگر، روانشناس بالینی، درمانگر نوجوان و روانپزشک. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 1, 2],
    "faq_h2": "پرسش‌های رایج از پاریس",
    "faqs": [
        {"q": "از پاریس چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت پاریس هماهنگ می‌کنیم."},
        {"q": "Assurance Maladie یا mutuelle هزینه را برمی‌گرداند؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "برای پدر یا مادرم که فقط فارسی صحبت می‌کند هم جلسه دارید؟",
         "a": "بله. جلسه‌ی آنلاین برای سالمندها هم ساده است؛ اگر کمک لازم باشد، یکی از اعضای خانواده می‌تواند اول جلسه وصلش کند و بعد بیرون برود."},
        {"q": "در انتظار تمدید اقامتم و اضطراب رهایم نمی‌کند؛ کار درمانگر چیست؟",
         "a": "نمی‌توانیم سرعت پرفکتور را عوض کنیم، ولی می‌شود روی خواب، فکرهای چرخشی و تصمیم‌گیری در این مدت کار کرد تا انتظار کل زندگی‌ات را نگیرد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از پاریس", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در پاریس چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Paris (EN)"
en_sections = (
    section("city", head(
        "Paris · France",
        "A Farsi-speaking therapist in Paris, for exile families and their French-raised children",
        "Anywhere in Paris and the suburbs, NikMind offers 45-minute online sessions in Farsi or English, without waiting for a médecin traitant, at a time that suits you. "
        "The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("Little Tehran, 15th arrondissement", [
                "Rue des Entrepreneurs and the streets around it have been a small Iranian neighbourhood since the late 1970s. Before the revolution, France had only 5,944 Iranians; after 1979 Paris became the centre of exile.",
                "That generation is now in its seventies and eighties. Their children grew up French, and many are now caring for parents who came \"for a while\" and stayed forty years. "
                "Sociologist Vida Nassehi-Behnam wrote about how exile reshaped roles and widened the generation gap in these families."],
                n=1, lang="en", sources=[(PAR_15, "Sortiraparis, Oct 2025"), (FR_1978, "Migrations Société, 2015"), (PAR_FAMILY, "CEMOTI, Nassehi-Behnam")]),
            card("The renewal that arrives after the card expires", [
                "A 2026 report by France's rights ombudsman describes a Paris police prefecture case: a renewal appointment booked in December 2025 was set for September 2026, three months after the residence card expired. "
                "Paris handles about 119,000 applications a year, more than any other prefecture."],
                n=2, lang="en", sources=[(FR_DDD, "Défenseur des droits, 2026")]),
        ])
        + clock_block("Europe/Paris", "Paris", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Paris",
        "3114, and a line that answers in English",
        None)
        + topics([
            topic("i-users", "tone-mint", "Caring for ageing parents",
                  "You have your own job and children, and a parent who is getting frail and lonely. Guilt and exhaustion often arrive together.",
                  f"{E} · family", "Individual Therapy",
                  read=("/en/blog/family-counseling-iranians-abroad/", "Read: Family Therapy in Farsi"), lang="en"),
            topic("i-briefcase", "tone-sand", "Living by titre de séjour",
                  "Work, rent and insurance hang on a temporary receipt while the prefecture catches up.",
                  f"{E} · permits", "Individual Therapy",
                  read=("/en/blog/titre-de-sejour-renewal-stress/", "Read: Titre de Séjour Renewal Stress"), lang="en"),
        ])
        + cards([
            card("3114, SOS Amitié, SOS Help", [
                f"{num('3114')} is the national suicide prevention line, free and 24/7. SOS Amitié listens on {num('09 72 39 40 50')}, and SOS Help answers in English on {num('01 46 21 46 46')}."],
                icon="i-phone", lang="en", sources=[(FR_3114, "sante.fr: 3114"), (FR_LINES, "sante.fr: helplines")]),
            ours_card("Sessions with NikMind", [
                "Your therapist works from Tehran under a licence from Iran's Psychology and Counselling Organization or Medical Council. There's no Assurance Maladie refund, yet a session is usually cheaper than paying a Paris psychologist privately."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('15')} (SAMU) or {num('112')}. {num('3114')} answers 24/7.")
        + reading("More to read", [
            ("/en/blog/titre-de-sejour-renewal-stress/", "Titre de Séjour Renewal Stress: Rebuilding Your File Every Year"),
            ("/en/blog/returning-to-iran-after-immigration/", "Reverse Culture Shock Returning Home to Iran"),
        ], lang="en")
        + near("paris", ["fr", "be", "uk"], "France and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/paris/index.html",
    "description": "Farsi-speaking therapist in Paris: 45-minute online sessions in Farsi or English for prefecture renewal limbo, caring for ageing exile parents and bicultural teenagers. 3114, SOS Help and a free first conversation.",
    "h1_sub": "Online sessions in Farsi, from Paris",
    "tagline": "Two Iranian generations in one city, each with its own weight.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for anxiety, family and teenagers",
                   "p": "A psychotherapist, a clinical psychologist, an adolescent therapist and a psychiatrist. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 1, 2],
    "faq_h2": "Common questions from Paris",
    "faqs": [
        {"q": "What times can I book from Paris?",
         "a": "Whenever suits you. When you book, we set the session in Paris time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can my parent, who only speaks Farsi, have sessions?",
         "a": "Yes. Online sessions are simple for older clients too; a family member can help connect at the start and then leave."},
        {"q": "I'm waiting on my titre de séjour and can't switch off. What can a therapist do?",
         "a": "We can't speed up the prefecture, but we can work on sleep, looping thoughts and decisions in the meantime, so the wait doesn't take over your whole life."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it's processed within 72 hours."},
    ],
    "cta": {"eb": "From Paris", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Paris. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
