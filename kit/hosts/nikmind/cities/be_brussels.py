from eu_common import *

S = "صفحه شهر بروکسل"
fa_sections = (
    section("city", head(
        "بروکسل · بلژیک",
        "روانشناس ایرانی در بروکسل، شهری که همه از جای دیگری آمده‌اند و خیلی‌ها می‌روند",
        "از بروکسل می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون معطلی برای نوبت، در هر ساعتی که برایت راحت است. "
        "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("جامعه‌ای کوچک و پراکنده", [
                "طبق آمار Statbel که Bruzz منتشر کرده، در منطقه‌ی بروکسل ۱٬۲۵۰ نفر با تابعیت ایرانی و ۴٬۱۶۰ بلژیکی با ریشه‌ی ایرانی زندگی می‌کنند؛ کمی بیشتر در اوکل، ژت و ایکسل. "
                "یکی از ایرانی‌های شهر در همان گزارش گفته «جامعه‌ی ایرانی یکدستی در بروکسل وجود ندارد».",
                "از نگاه یک درمانگر، این یعنی آدم می‌تواند سال‌ها در بروکسل باشد و حلقه‌ی فارسی‌زبانی پیدا نکند؛ یا حلقه‌ای که پیدا کرده، با سلیقه و باورهایش جور نباشد. "
                "تنهایی اینجا بیشتر از جنس «کسی را ندارم که بفهمد» است تا «کسی دور و برم نیست»."],
                icon="i-users", sources=[(BXL_IRAN, "Bruzz، به نقل از Statbel")]),
            card("دوستی‌هایی که با پایان قرارداد تمام می‌شوند", [
                "در منطقه‌ی بروکسل ۳۷٫۲ درصد ساکنان تابعیت بلژیکی ندارند. کمیسیون اروپا به‌تنهایی بیش از ۳۳ هزار کارمند دارد که بیشترشان در بروکسل و لوکزامبورگ کار می‌کنند. "
                "خیلی از دوستی‌ها در این شهر از همان اول تاریخ انقضا دارند: یک ماموریت، یک پروژه، یک قرارداد سه‌ساله.",
                "هر خداحافظی کوچک‌تر از قبلی به نظر می‌رسد، ولی روی هم جمع می‌شوند. بعضی‌ها کم‌کم دیگر سرمایه‌گذاری روی رابطه‌ی تازه را بی‌فایده می‌دانند؛ این همان جایی است که تنهایی ریشه می‌دواند."],
                icon="i-heart", sources=[(BXL_FOREIGN, "VRT، به نقل از Statbel، ۲۰۲۵"), (EC_STAFF, "EU Employment، تیر ۱۴۰۵")]),
        ])
        + clock_block("Europe/Brussels", "بروکسل"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "کمک در بروکسل",
        "خط کمک به سه زبان؛ فارسی‌اش با ما",
        "بروکسل برای هر زبان یک خط دارد. این‌ها را در گوشی‌ات ذخیره کن.")
        + cards([
            card("Community Help Service (انگلیسی)", [
                f"خط ۲۴ ساعته‌ی محرمانه به انگلیسی برای کسانی که فرانسوی یا هلندی نمی‌دانند: {num('02 648 40 14')}."],
                icon="i-phone", sources=[(BXL_HELP, "be.brussels")]),
            card("فرانسوی و هلندی", [
                f"پیشگیری از خودکشی به فرانسوی {num('0800 32 123')} (رایگان، شبانه‌روزی) و به هلندی {num('1813')}. "
                f"برای حرف زدن درباره‌ی هر چیزی، Télé-Accueil با {num('107')} به فرانسوی."],
                icon="i-phone", sources=[(BXL_HELP, "be.brussels")]),
            card("روانشناس با بازپرداخت بیمه", [
                "بلژیک جلسه‌های روانشناس «خط اول» را از طریق شبکه‌های سلامت روان بازپرداخت می‌کند و سهم خودت کم است. "
                "اگر به فرانسوی یا هلندی راحتی، این مسیر را جدی بگیر؛ اگر نه، یا تا آن موقع، جلسه‌ی فارسی کنارت است."],
                icon="i-shield-check", sources=[(BE_PSY, "INAMI")]),
        ])
        + topics([
            topic("i-briefcase", "tone-sand", "کار در «حباب» اروپایی",
                  "قرارداد کوتاه، جلسه‌های پشت‌سرهم، ایمیل‌هایی که شب هم می‌رسند. و این سؤال که بعد از این ماموریت کجا می‌روی.",
                  f"{S} · کار", "درمان فردی"),
            topic("i-users", "tone-mint", "زوجی که از دو کشور آمده‌اند",
                  "یکی ایرانی، دیگری ایتالیایی یا لهستانی یا بلژیکی؛ و خانواده‌هایی که هر کدام انتظار خودشان را دارند. جلسه به فارسی یا انگلیسی.",
                  f"{S} · زوج", "زوج‌درمانی",
                  read=("/blog/marriage-counseling-iranians-abroad/", "بخوان: مشاوره ازدواج برای ایرانیان خارج")),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری {num('112')} را بگیر. Community Help Service با {num('02 648 40 14')} شبانه‌روز به انگلیسی جواب می‌دهد.")
        + reading("برای خواندن", [
            ("/blog/loneliness-after-immigration/", "تنهایی بعد از مهاجرت: چرا سراغت می‌آید و چه کمکی می‌کند"),
            ("/blog/moving-abroad-alone/", "مهاجرت به تنهایی: بین آزادی و تنهایی، چطور آدم‌هایت را پیدا کنی"),
        ])
        + near("brussels", ["be", "nl", "fr"], "بلژیک و کشورهای نزدیک"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "mohammad-ghazanfari", "nima-khazri", "ali-nazemzadeh", "zahra-asl-soleimani"]

fa = {
    "path": "cities/brussels/index.html",
    "description": "روانشناس ایرانی در بروکسل: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی یا انگلیسی برای تنهایی در جامعه‌ای پراکنده، کار در نهادهای اروپایی و زوج‌های دوفرهنگی. خط‌های کمک بروکسل و گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از بروکسل",
    "tagline": "در شهری که همه می‌آیند و می‌روند، یک جای ثابت برای حرف زدن.",
    "subtitle": "جلسه‌ها تصویری و ۴۵ دقیقه‌ای‌اند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و برای دانشجوها تخفیف داریم.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای تنهایی، کار و رابطه",
                   "p": "روان‌درمانگرها و روانشناس‌های بالینی، از جمله درمانگری که جلسه به انگلیسی هم دارد.",
                   "pick": PICK},
    "reviews": [1, 2, 4],
    "faq_h2": "پرسش‌های رایج از بروکسل",
    "faqs": [
        {"q": "از بروکسل چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت بروکسل هماهنگ می‌کنیم."},
        {"q": "بیمه‌ی بلژیک یا بیمه‌ی نهادهای اروپایی هزینه را برمی‌گرداند؟",
         "a": "معمولاً نه، چون درمانگرهای ما پروانه‌ی ایران را دارند. اگر بیمه مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "همسرم ایرانی نیست؛ زوج‌درمانی به انگلیسی دارید؟",
         "a": "بله. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی دارند. موقع رزرو بگو."},
        {"q": "چند سال است اینجا هستم و هنوز دوست نزدیکی ندارم؛ این هم موضوع جلسه است؟",
         "a": "بله. تنهایی طولانی روی خواب، انرژی و اعتمادبه‌نفس اثر می‌گذارد. در جلسه می‌شود هم با حسش کار کرد و هم دید چه چیزی جلوی نزدیک شدن به آدم‌ها را می‌گیرد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از بروکسل", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو در بروکسل چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "City page Brussels (EN)"
en_sections = (
    section("city", head(
        "Brussels · Belgium",
        "A Farsi- and English-speaking therapist in Brussels, a city of arrivals and departures",
        "Anywhere in Brussels, NikMind offers 45-minute online sessions in Farsi or English, without a waiting list, at a time that suits you. The first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Statbel figures reported by Bruzz count 1,250 Iranian nationals and 4,160 Belgians of Iranian origin in the Brussels region, a little more often in Uccle, Jette and Ixelles. "
            "One Iranian Brusselaar put it simply: there is no single Iranian community here.",
            "Add the city around them, where 37.2% of residents aren't Belgian and the European Commission alone has more than 33,000 staff, mostly in Brussels and Luxembourg, "
            "and you get a particular kind of loneliness: friendships that come with an end date, and a community too scattered to lean on.",
        ])
        + f'    {src([(BXL_IRAN, "Bruzz, from Statbel"), (BXL_FOREIGN, "VRT, from Statbel, 2025"), (EC_STAFF, "EU Employment, July 2026")])}\n'
        + clock_block("Europe/Brussels", "Brussels", "en", "en-GB"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Brussels",
        "A line for every language",
        None)
        + cards([
            card("Community Help Service", [
                f"A confidential 24-hour helpline in English for people who don't speak French or Dutch: {num('02 648 40 14')}."],
                icon="i-phone", lang="en", sources=[(BXL_HELP, "be.brussels")]),
            card("French and Dutch lines", [
                f"Suicide prevention: {num('0800 32 123')} (French, free, 24/7) and {num('1813')} (Dutch). Télé-Accueil on {num('107')} for anything at all, in French."],
                icon="i-phone", lang="en", sources=[(BXL_HELP, "be.brussels")]),
            card("Reimbursed psychologists", [
                "Belgium reimburses \"first-line\" psychological sessions through its mental health networks, with a small personal contribution. Worth using if you're comfortable in French or Dutch."],
                icon="i-shield-check", lang="en", sources=[(BE_PSY, "INAMI")]),
            ours_card("Sessions with NikMind", [
                "A steady weekly hour in Farsi or English, wherever your next posting takes you. The therapists hold Iranian licences (Psychology and Counselling Organization or Medical Council), "
                "so Belgian and EU-institution insurers rarely reimburse, but we'll write letters and certificates if asked."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('112')}. Community Help Service answers in English, 24/7, on {num('02 648 40 14')}.")
        + reading("More to read", [
            ("/en/blog/loneliness-after-immigration/", "Loneliness After Moving Abroad: Why It Happens and What Helps"),
            ("/en/blog/moving-abroad-alone/", "Moving Abroad Alone: Freedom, Loneliness and Finding Your People"),
        ], lang="en")
        + near("brussels", ["be", "nl", "fr"], "Belgium and nearby", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/brussels/index.html",
    "description": "Farsi- and English-speaking therapist in Brussels: 45-minute online sessions for loneliness in a scattered community, work in the EU bubble and mixed couples. Brussels helplines in every language. First conversation free.",
    "h1_sub": "Online sessions in Farsi or English, from Brussels",
    "tagline": "In a city where everyone comes and goes, one steady place to talk.",
    "subtitle": "Video sessions of 45 minutes. The first 20-minute conversation is free and students get a discount.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for loneliness, work and relationships",
                   "p": "Psychotherapists and clinical psychologists, including one who also works in English.",
                   "pick": PICK},
    "reviews": [1, 2, 4],
    "faq_h2": "Common questions from Brussels",
    "faqs": [
        {"q": "What times can I book from Brussels?",
         "a": "Whenever suits you. When you book, we set the session in Brussels time."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "If I'm posted to another country, can I keep the same therapist?",
         "a": "Yes. Sessions are online, so moving from Brussels to Luxembourg, Strasbourg or anywhere else doesn't change anything except the time zone we book in."},
        {"q": "I've been here for years and still don't have close friends. Is that something to work on?",
         "a": "Yes. Long loneliness affects sleep, energy and confidence. Therapy can help with how it feels and with what gets in the way of getting close to people."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it's processed within 72 hours."},
    ],
    "cta": {"eb": "From Brussels", "h2": "A free 20-minute conversation",
            "p": "Tell us what has become heavy in Brussels. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
