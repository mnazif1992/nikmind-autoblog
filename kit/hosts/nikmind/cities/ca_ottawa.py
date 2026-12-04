from ca_common import *

S = "صفحه شهر اتاوا"
fa_sections = (
    section("city", head(
        "اتاوا · انتاریو",
        "روانشناس ایرانی در اتاوا: شهر آرام، و گاهی زیادی آرام",
        "در اتاوا Counselling Connect جلسه‌ی مشاوره‌ی رایگانِ تلفنی یا تصویری را همان روز یا روز بعد می‌دهد، بدون لیست انتظار، به انگلیسی یا فرانسه. "
        "برای درمانِ ادامه‌دار به فارسی، نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای دارد، صبح‌ها و ظهرها به وقت اتاوا.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("رودخانه‌ای که دو استان را جدا می‌کند", [
                "خیلی‌ها در اتاوا کار می‌کنند و آن طرف رودخانه، در گاتینو، زندگی می‌کنند. یعنی محل کارشان در انتاریوست و بیمه و خدمات عمومی‌شان در کبک: "
                "RAMQ به جای OHIP، خط ۸۱۱ کبک، و قاعده‌های زبانی کبک.",
                "اگر در گاتینو هستی، صفحه‌ی <a href=\"/cities/montreal/\">مونترال</a> مسیر خدمات کبک را توضیح داده. جلسه‌ی آنلاین ما به هیچ‌کدام از این دو بیمه وابسته نیست."],
                n=1),
            card("پایتختی که سفارت ایران ندارد", [
                "کانادا از ۲۰۱۲ رابطه‌ی دیپلماتیکش را با ایران قطع کرده و دیپلمات‌های ایران از اتاوا رفته‌اند. "
                "برای خیلی از خانواده‌ها این یعنی کارهای ناتمام در ایران، از وکالت‌نامه تا ارث و مدرک، پیچیده‌تر و طولانی‌تر شده است.",
                "این‌جور کارهای معلق، نگرانی پنهانی می‌سازد که آدم حتی اسمش را نمی‌گذارد. وقتی پدر و مادر پیرتر می‌شوند، سنگین‌تر هم می‌شود."],
                n=2, sources=[(CANENC, "The Canadian Encyclopedia")]),
            card("تازه‌واردهای بیشتر، در شهری که دیر گرم می‌شود", [
                "سهم مهاجران تازه از جمعیت اتاوا-گاتینو بین سرشماری ۲۰۱۶ و ۲۰۲۱ از <b>۳٫۱٪ به ۴٫۴٪</b> رسید.",
                "اتاوا شهر کارمندی است: ساعت پنج عصر خیابان‌ها خالی می‌شود و زمستان‌ها طولانی است. جمع ایرانی‌اش از تورنتو و ونکوور خیلی کوچک‌تر است. "
                "برای تازه‌وارد، به‌خصوص کسی که تنها آمده، این آرامی می‌تواند زود به تنهایی تبدیل شود."],
                n=3, sources=[(CBC_OTT, "CBC به نقل از Statistics Canada")]),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-time", head(
        "ساعت جلسه",
        "صبح اتاوا، عصر تهران",
        "اتاوا در زمستان ۸ ساعت و نیم و در تابستان ۷ ساعت و نیم از تهران عقب‌تر است. ساعت کاری ما در زمستان اتاوا از ۱ بامداد تا ۲ بعدازظهر است. "
        "اگر کارمند دولتی هستی، جلسه‌ی ۷ صبح (۳:۳۰ بعدازظهر تهران) یا وقت ناهار معمولاً بهترین زمان است.", small=True)
        + f'    <div class="reveal">{clock("America/Toronto", "الان در اتاوا", "الان در تهران")}</div>\n'
        + topics([
            topic("i-user", "tone-mint", "تنها آمده‌ای",
                  "شهر امن و تمیز است ولی کسی در نمی‌زند. اگر هفته‌ها گذشته و جز همکار با کسی حرف نزده‌ای، این را جدی بگیر.",
                  f"{S} · تنهایی", "درمان فردی", read=("/blog/moving-abroad-alone/", "بخوان: مهاجرت به تنهایی")),
            topic("i-graduation", "tone-sand", "دانشجوی کارلتون یا دانشگاه اتاوا",
                  f"خط Good2Talk برای دانشجوهای انتاریو شبانه‌روزی است: {num('1-866-925-5454')}. در نیک‌مایند هم برای دانشجوها تخفیف داریم.",
                  f"{S} · دانشجو", "درمان فردی"),
            topic("i-heart", "tone-powder", "پدر و مادری که دورند",
                  "نگرانی برای پدر و مادرِ پیر در ایران، وقتی سفر کردن هم ساده نیست، گاهی به شکل بی‌خوابی و زودرنجی درمی‌آید.",
                  f"{S} · خانواده در ایران", "روان‌شناسی مهاجرت", read=("/blog/homesickness-family-after-immigration/", "بخوان: دلتنگی خانواده")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در اتاوا",
        "راه‌های محلی، کنار جلسه‌ی فارسی",
        None)
        + cards([
            card("Counselling Connect", [
                "یک جلسه‌ی مشاوره‌ی رایگانِ تلفنی یا تصویری، معمولاً ۴۵ تا ۹۰ دقیقه، همان روز یا روز بعد و بدون لیست انتظار. به انگلیسی و فرانسه است و برای ساکنان اتاوا و اطرافش."],
                icon="i-phone", sources=[(CC_UOTTAWA, "دانشگاه اتاوا"), (CC_CARLETON, "دانشگاه کارلتون")]),
            card("OSP در اتاوا", [
                "درمان شناختی-رفتاری رایگانِ انتاریو برای اضطراب و افسردگی در شرق استان از طریق بیمارستان The Royal اجرا می‌شود؛ بیشتر از خودیاری با راهنما شروع می‌شود."],
                icon="i-stethoscope", sources=[(ROYAL_OSP, "The Royal، OSP")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. OHIP و RAMQ هزینه را نمی‌دهند، ولی جلسه معمولاً از جلسه‌ی خصوصی در کانادا کمتر هزینه دارد. "
                "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. "
                 f"مرکز بحران اتاوا (Distress Centre Ottawa) شبانه‌روزی و دوزبانه است: {num('613-238-3311')}. خط ملی {num('988')} هم با تماس یا پیامک جواب می‌دهد.")
        + f'    {src([(OTT_GUIDE, "Ottawa Police، راهنمای منابع"), (CA988, "دولت کانادا، ۹۸۸")])}\n'
        + reading("برای خواندن", [
            ("/blog/moving-abroad-alone/", "مهاجرت به تنهایی: بین آزادی و تنهایی، چطور آدم‌هایت را پیدا کنی"),
            ("/blog/culture-shock-canada/", "شوک فرهنگی در کانادا"),
            ("/blog/news-anxiety-iran-abroad/", "اضطراب اخبار ایران از دور: باخبر بمان، غرق نشو"),
        ])
        + ca_others("ottawa"))
)

fa = {
    "path": "cities/ottawa/index.html",
    "description": "روانشناس ایرانی در اتاوا و گاتینو: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، صبح‌ها به وقت اتاوا، بدون ارجاع. Counselling Connect و OSP، و تنهایی در شهر آرام. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از اتاوا و گاتینو",
    "tagline": "این طرف رودخانه انتاریو، آن طرف کبک؛ جلسه‌ات به هیچ‌کدام وابسته نیست.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع پزشک خانواده لازم ندارد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای این صفحه",
                   "p": "تنهایی، نگرانی برای خانواده‌ی دور، دانشجوها و فشار کار. همه‌ی بیش از ۴۰ درمانگر در صفحه‌ی درمانگرها هستند.",
                   "pick": ["meysam-nikdanesh", "zeinab-nikdanesh", "hadis-negahdari", "ali-nazemzadeh", "mahsa-naseri"]},
    "reviews": [0, 1, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از اتاوا",
    "faqs": [
        {"q": "از اتاوا چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران است؛ در زمستان اتاوا ۱ بامداد تا ۲ بعدازظهر و در تابستان ۲ بامداد تا ۳ بعدازظهر. صبح زود و وقت ناهار پرطرفدارترند."},
        {"q": "در گاتینو زندگی می‌کنم؛ فرقی دارد؟",
         "a": "برای جلسه با ما نه. بیمه و خدمات عمومی‌ات طبق قواعد کبک است، ولی جلسه‌ی آنلاین به RAMQ یا OHIP وابسته نیست."},
        {"q": "بیمه‌ی کارمندی (مثلاً بیمه‌ی دولت فدرال) هزینه را برمی‌گرداند؟",
         "a": "به شرایط بیمه‌ات بستگی دارد. اگر نامه یا گواهی جلسه بخواهند برایت می‌نویسیم؛ قبول یا ردش با بیمه است."},
        {"q": "برای دانشجوها تخفیف دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "اگر با درمانگرم جور نشدم؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی، بازپرداخت ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از اتاوا", "h2": "پیش از شروع روز کاری، یک گفت‌وگوی رایگان",
            "p": "۲۰ دقیقه حرف بزن تا ببینیم با کدام درمانگر شروع کنی، در ساعتی که با صبح یا ظهرِ اتاوا جور است."},
}

# ---------------------------------------------------------------- English
E = "City page Ottawa (EN)"
en_sections = (
    section("city", head(
        "Ottawa · Ontario",
        "A Farsi-speaking therapist in Ottawa: a quiet city, sometimes too quiet",
        "In Ottawa, Counselling Connect offers a free phone or video counselling session the same or next day, with no waiting list, in English or French. "
        "For ongoing therapy in Farsi, NikMind runs 45-minute online sessions in the morning and around midday, Ottawa time.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("One river, two provinces", [
                "Plenty of people work in Ottawa and live across the river in Gatineau, which puts their job in Ontario and their health coverage in Quebec: RAMQ instead of OHIP, Quebec's 811 line and Quebec's language rules.",
                "If you live in Gatineau, our <a href=\"/en/cities/montreal/\">Montreal page</a> walks through Quebec's services. Our online sessions don't depend on either plan."],
                n=1, lang="en"),
            card("A capital with no Iranian embassy", [
                "Canada cut diplomatic ties with Iran in 2012 and Iran's diplomats left Ottawa. For many families that has made unfinished business back home, from powers of attorney to inheritance and documents, slower and more complicated.",
                "That kind of open loop creates a background worry people rarely name, and it grows heavier as parents get older."],
                n=2, lang="en", sources=[(CANENC, "The Canadian Encyclopedia")]),
            card("More newcomers, in a city that's slow to warm up", [
                "Recent immigrants rose from <b>3.1% to 4.4%</b> of Ottawa-Gatineau's population between the 2016 and 2021 censuses.",
                "Ottawa is a government town: streets empty out at five and winters are long. Its Iranian community is far smaller than Toronto's or Vancouver's. "
                "For someone new, especially someone who came alone, the calm can turn into isolation quickly."],
                n=3, lang="en", sources=[(CBC_OTT, "CBC, from Statistics Canada")]),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-time", head(
        "Session times",
        "An Ottawa morning is a Tehran afternoon",
        "Ottawa is 8.5 hours behind Tehran in winter and 7.5 in summer. Our hours run from 1 am to 2 pm in an Ottawa winter. "
        "If you work for the government, a 7 am session (3:30 pm in Tehran) or a lunch break usually works best.", small=True)
        + f'    <div class="reveal">{clock("America/Toronto", "Now in Ottawa", "Now in Tehran", "en", "en-CA")}</div>\n'
        + topics([
            topic("i-user", "tone-mint", "You came on your own",
                  "The city is safe and tidy, but nobody knocks on your door. If weeks have passed and you've only spoken to colleagues, take it seriously.",
                  f"{E} · loneliness", "Individual Therapy", read=("/en/blog/moving-abroad-alone/", "Read: Moving abroad alone"), lang="en"),
            topic("i-graduation", "tone-sand", "Students at Carleton or uOttawa",
                  f"Good2Talk is open 24/7 for Ontario students: {num('1-866-925-5454')}. NikMind also has a student discount.",
                  f"{E} · students", "Individual Therapy", lang="en"),
            topic("i-heart", "tone-powder", "Parents far away",
                  "Worry about ageing parents in Iran, when visiting isn't simple, often surfaces as poor sleep and a short fuse.",
                  f"{E} · family in Iran", "Migration Psychology", read=("/en/blog/homesickness-family-after-immigration/", "Read: Missing your family"), lang="en"),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "Help in Ottawa",
        "Local routes, alongside therapy in Farsi",
        None)
        + cards([
            card("Counselling Connect", [
                "One free phone or video counselling session, usually 45 to 90 minutes, the same or next day with no waiting list. In English and French, for Ottawa and the surrounding area."],
                icon="i-phone", lang="en", sources=[(CC_UOTTAWA, "University of Ottawa"), (CC_CARLETON, "Carleton University")]),
            card("OSP in Ottawa", [
                "Ontario's free CBT program for anxiety and depression is delivered in the east of the province through The Royal, usually starting with guided self-help."],
                icon="i-stethoscope", lang="en", sources=[(ROYAL_OSP, "The Royal: OSP")]),
            ours_card("Online sessions with NikMind", [
                "Our therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council. OHIP and RAMQ won't pay, but a session usually costs less than an uncovered private session in Canada. "
                "The first 20-minute conversation is free."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. "
                 f"Distress Centre Ottawa is bilingual and open 24/7: {num('613-238-3311')}. The national {num('988')} line answers calls and texts.")
        + f'    {src([(OTT_GUIDE, "Ottawa Police resource guide"), (CA988, "Government of Canada: 988")])}\n'
        + reading("Further reading", [
            ("/en/blog/moving-abroad-alone/", "Moving Abroad Alone: Freedom, Loneliness and Finding Your People"),
            ("/en/blog/culture-shock-canada/", "Culture Shock in Canada"),
            ("/en/blog/news-anxiety-iran-abroad/", "News Anxiety in the Iranian Diaspora"),
        ], lang="en")
        + ca_others("ottawa", "en"))
)

en = {
    "path": "en/cities/ottawa/index.html",
    "description": "Farsi-speaking therapist for Iranians in Ottawa and Gatineau: 45-minute online sessions in the morning, no referral. Counselling Connect, OSP and loneliness in a quiet city. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Ottawa and Gatineau",
    "tagline": "Ontario on one bank, Quebec on the other. Your session depends on neither.",
    "subtitle": "Sessions are by video, last 45 minutes and need no referral. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for this page",
                   "p": "Loneliness, worry for family far away, students and work pressure. The full list of 40+ therapists is on the therapists page.",
                   "pick": ["meysam-nikdanesh", "zeinab-nikdanesh", "hadis-negahdari", "ali-nazemzadeh", "mahsa-naseri"]},
    "reviews": [0, 1, 4],
    "faq_h2": "Common questions about therapy from Ottawa",
    "faqs": [
        {"q": "What times can I book from Ottawa?",
         "a": "Our hours are 9:30 am to 10:30 pm Tehran time: 1 am to 2 pm in an Ottawa winter and 2 am to 3 pm in summer. Early mornings and lunch breaks are the most popular."},
        {"q": "I live in Gatineau. Does that change anything?",
         "a": "Not for sessions with us. Your public coverage follows Quebec's rules, but online sessions don't depend on RAMQ or OHIP."},
        {"q": "Will my federal public service benefits reimburse it?",
         "a": "That depends on your plan. We can write a letter and session certificates if they ask; acceptance is up to the insurer."},
        {"q": "Do you have a student discount?",
         "a": "Yes. Ask on WhatsApp for details."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session, refunds are processed within 72 hours."},
    ],
    "cta": {"eb": "From Ottawa", "h2": "A free conversation before your workday",
            "p": "Twenty minutes to work out which therapist to start with, at a time that fits an Ottawa morning or lunch break."},
}

PAGES = [fa, en]
