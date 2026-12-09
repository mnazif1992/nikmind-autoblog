from ca_common import *

S = "صفحه شهر کلگری"
fa_sections = (
    section("city", head(
        "کلگری · آلبرتا",
        "روانشناس ایرانی در کلگری: برای کسی که دوباره مهاجرت کرده",
        "در کلگری مرکز بحران (Distress Centre) شبانه‌روز با تلفن، پیامک و چت جواب می‌دهد و خط سلامت روان آلبرتا هم رایگان است؛ هر دو انگلیسی. "
        "برای درمان ادامه‌دار به فارسی، نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای دارد، در ساعتی که برای خودت راحت است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("مهاجرت دوم", [
                "آلبرتا در سال ۲۰۲۳ رکورد مهاجرت داخلی کانادا را زد: <b>۵۵٬۱۰۷ نفر</b> بیشتر از آنچه رفتند، از استان‌های دیگر آمدند. "
                "فقط از انتاریو ۳۸٬۲۳۶ نفر آمدند و ۱۴٬۸۶۰ نفر رفتند.",
                "اگر تو هم اول تورنتو یا ونکوور بودی و بعد به خاطر خانه و هزینه به کلگری آمدی، این را بدان: از نگاه درمانگر، مهاجرت دوم اغلب سخت‌تر از اولی است، "
                "چون این بار با شوق شروع نمی‌شود، با خستگی شروع می‌شود. دوستانی که سال‌ها طول کشید پیدا کنی، جا ماندند و باید دوباره از صفر شروع کنی."],
                n=1, sources=[(AB_MIG, "CBC به نقل از Statistics Canada")]),
            card("وقتی یکی از شما نمی‌خواست بیاید", [
                "در خیلی از خانواده‌ها تصمیم کوچ را یک نفر گرفته و دیگری همراه شده. اگر کار تازه خوب پیش برود همه‌چیز آرام است؛ اگر نه، «تو گفتی بیاییم» وسط هر دعوایی برمی‌گردد.",
                "زوج‌درمانی جای امنی است که این حرف ناگفته گفته شود، پیش از آنکه به سرزنش همیشگی تبدیل شود."],
                n=2),
        ])
        + clock_block("Etc/GMT+6", "کلگری"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-family", head(
        "خانواده در جابه‌جایی",
        "موضوع‌هایی که در خانواده‌های تازه‌رسیده به کلگری زیاد است",
        None)
        + topics([
            topic("i-baby", "tone-peach", "بچه‌ای که دوباره مدرسه عوض کرد",
                  "برای بچه، کوچ دوم یعنی دوستانی که دوباره از دست رفتند و کلاسی که دوباره باید در آن جا باز کرد. درمانگرهای کودک ما با پدر و مادر هم کار می‌کنند.",
                  f"{S} · کودک", "کودک و نوجوان", read=("/blog/family-counseling-iranians-abroad/", "بخوان: مشاوره خانواده برای ایرانیان خارج از کشور")),
            topic("i-heart-handshake", "tone-coral", "تصمیمی که یک نفر گرفت",
                  "وقتی یکی از زوج‌ها هنوز دلش پیش شهر قبلی است، جلسه‌ی مشترک کمک می‌کند هر دو شنیده شوند. شکل جلسه‌ی اول را درمانگر با شما تعیین می‌کند.",
                  f"{S} · زوج‌ها", "زوج‌درمانی"),
            topic("i-briefcase", "tone-sand", "کار در صنعت انرژی",
                  "کار در شرکت‌های نفت و انرژی خوب پول می‌دهد ولی دوره‌های تعدیل نیرو هم دارد. نگرانی همیشگی از اخراج، حتی وقتی کار هست، آدم را خسته می‌کند.",
                  f"{S} · کار", "درمان فردی"),
        ])
        + inline_cta("از کلگری، به فارسی",
                     "جلسه‌ی ۴۵ دقیقه‌ای به فارسی، برای خودت یا با همسرت. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و درمانگر را اگر لازم شد بی‌هزینه عوض می‌کنیم.",
                     f"{S} · میانه", "سلام، از کلگری پیام می‌دهم و درباره‌ی جلسه سؤال دارم."),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در آلبرتا",
        "شماره‌هایی که در کلگری به کار می‌آید",
        "خدمات عمومی آلبرتا رایگان و بیشتر انگلیسی است. جلسه با ما راه دیگری کنار این‌هاست.")
        + cards([
            card("خط سلامت روان آلبرتا", [
                f"شبانه‌روزی و رایگان: {num('1-877-303-2642')}. برای اطلاعات منابع محلی هم می‌توانی به {num('211')} زنگ بزنی."],
                icon="i-phone", sources=[(AB_HELP, "دولت آلبرتا"), (CALGARY_MH, "شهر کلگری")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی درمانی آلبرتا هزینه را نمی‌دهد، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی در کانادا کمتر هزینه دارد. اگر بیمه‌ی کارفرما نامه یا گواهی جلسه بخواهد، می‌نویسیم."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. "
                 f"مرکز بحران کلگری شبانه‌روز با تلفن یا پیامک جواب می‌دهد: {num('403-266-4357')}. خط ملی {num('988')} هم هست.")
        + f'    {src([(CALGARY_MH, "شهر کلگری"), (CA988, "دولت کانادا، ۹۸۸")])}\n'
        + reading("برای خواندن", [
            ("/blog/regret-immigration-canada/", "پشیمانی از مهاجرت به کانادا: قبل از تصمیم به برگشت به این‌ها فکر کن"),
            ("/blog/family-counseling-iranians-abroad/", "مشاوره خانواده برای ایرانیان خارج از کشور"),
            ("/blog/mental-health-after-immigration/", "سلامت روان بعد از مهاجرت: راهنمای ایرانیان خارج از کشور"),
        ])
        + ca_others("calgary"))
)

fa = {
    "path": "cities/calgary/index.html",
    "description": "روانشناس ایرانی در کلگری: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، در هر ساعتی که راحتی، بدون ارجاع. برای خانواده‌هایی که از تورنتو و ونکوور آمده‌اند. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از کلگری",
    "tagline": "کوچ دوم را هم نباید تنها از سر گذراند.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع پزشک لازم ندارد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای خانواده‌های در حال جابه‌جایی",
                   "p": "زوج‌درمانی، کودک و نوجوان، و فشار کار. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": ["meysam-nikdanesh", "mohammadhossein-farvardin", "aliakbar-askari", "fatemeh-abazari", "mohammadreza-daroonparvar"]},
    "reviews": [2, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از کلگری",
    "faqs": [
        {"q": "از کلگری چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت کلگری هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "تازه از استان دیگری آمده‌ایم؛ می‌توانیم زوج‌درمانی را آنلاین شروع کنیم؟",
         "a": "بله. جلسه‌ی مشترک آنلاین است و شکل جلسه‌ی اول، مشترک یا جدا، را درمانگر با شما تعیین می‌کند."},
        {"q": "برای بچه‌ام که مدرسه‌اش عوض شده جلسه دارید؟",
         "a": "بله، درمانگرهای کودک و نوجوان داریم. سن ثابتی برای جلسه با خود کودک نداریم؛ درمانگر بسته به شرایط با بچه، پدر و مادر یا هر دو کار می‌کند."},
        {"q": "بیمه هزینه را برمی‌گرداند؟",
         "a": "بیمه‌ی درمانی آلبرتا نه. برای بیمه‌ی کارفرما اگر نامه یا گواهی جلسه بخواهند می‌نویسیم؛ قبول یا ردش با بیمه است."},
        {"q": "اگر با درمانگر جور نشدیم؟",
         "a": "درمانگر را بدون هزینه عوض می‌کنیم و اگر بازپرداخت بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از کلگری", "h2": "از گفت‌وگوی رایگان شروع کنید",
            "p": "۲۰ دقیقه، خودت یا با همسرت، تا ببینیم کدام درمانگر برای شروع بهتر است؛ در ساعتی که برایتان راحت است."},
}

# ---------------------------------------------------------------- English
E = "City page Calgary (EN)"
en_sections = (
    section("city", head(
        "Calgary · Alberta",
        "A Farsi-speaking therapist in Calgary, for people who moved twice",
        "In Calgary the Distress Centre answers by phone, text and chat around the clock, and Alberta's Mental Health Help Line is free; both are in English. "
        "For ongoing therapy in Farsi, NikMind offers 45-minute online sessions at a time that suits you.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("The second migration", [
                "Alberta set Canada's record for interprovincial migration in 2023: a net gain of <b>55,107 people</b>. From Ontario alone, 38,236 people arrived and 14,860 left.",
                "If you also started in Toronto or Vancouver and came to Calgary for housing and cost, know this: a second move is often harder than the first, "
                "because it starts with fatigue, not excitement. The friends it took years to find stayed behind."],
                n=1, lang="en", sources=[(AB_MIG, "CBC, from Statistics Canada")]),
            card("When one of you didn't want to come", [
                "In many families one person made the call and the other followed. If the new job goes well, all is calm; if not, \"you wanted this\" comes back in every argument. "
                "Couples therapy is a safe place to say what's gone unsaid, before it hardens into blame."],
                n=2, lang="en"),
        ])
        + clock_block("Etc/GMT+6", "Calgary", "en", "en-CA"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-family", head(
        "Families on the move",
        "What we often hear from families new to Calgary",
        None)
        + topics([
            topic("i-baby", "tone-peach", "A child changing schools again",
                  "For a child, a second move means losing friends again and finding a place in a new class. Our child therapists also work with parents.",
                  f"{E} · children", "Child & Adolescent", read=("/en/blog/family-counseling-iranians-abroad/", "Read: Family therapy in Farsi"), lang="en"),
            topic("i-heart-handshake", "tone-coral", "A decision one person made",
                  "When one partner's heart is still in the old city, joint sessions help both be heard. Your therapist will agree the format of the first session with you.",
                  f"{E} · couples", "Couples Therapy", lang="en"),
            topic("i-briefcase", "tone-sand", "Working in energy",
                  "Oil and energy jobs pay well but come with rounds of layoffs. Constant worry about the next cut wears you down even when the work is there.",
                  f"{E} · work", "Individual Therapy", lang="en"),
        ])
        + inline_cta("From Calgary, in Farsi",
                     "A 45-minute session in Farsi, on your own or with your partner. The first 20-minute conversation is free, and we'll change your therapist at no cost if needed.",
                     f"{E} · mid-page", "Hi, I'm in Calgary and have a question about sessions.", lang="en"),
        cls="section bg-fade-down")
    + section("city-help", head(
        "Help in Alberta",
        "Numbers worth having in Calgary",
        "Alberta's public services are free and mostly in English. Sessions with us are another route alongside them.")
        + cards([
            card("Alberta Mental Health Help Line", [
                f"Free and 24/7: {num('1-877-303-2642')}. For local community resources you can also call {num('211')}."],
                icon="i-phone", lang="en", sources=[(AB_HELP, "Government of Alberta"), (CALGARY_MH, "City of Calgary")]),
            ours_card("Online sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. Alberta Health won't pay, "
                "but a session usually costs less than an uncovered private session in Canada. If your workplace plan asks for a letter or session certificates, we'll write them."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. "
                 f"Distress Centre Calgary answers calls and texts 24/7 on {num('403-266-4357')}, and the national {num('988')} line is always open.")
        + f'    {src([(CALGARY_MH, "City of Calgary"), (CA988, "Government of Canada: 988")])}\n'
        + reading("Further reading", [
            ("/en/blog/regret-immigration-canada/", "Regret Moving to Canada? What to Think About Before You Go Back"),
            ("/en/blog/family-counseling-iranians-abroad/", "Family Therapy in Farsi"),
            ("/en/blog/mental-health-after-immigration/", "Mental Health After Immigration: A Guide for Iranians Abroad"),
        ], lang="en")
        + ca_others("calgary", "en"))
)

en = {
    "path": "en/cities/calgary/index.html",
    "description": "Farsi-speaking therapist for Iranians in Calgary: 45-minute online sessions at a time that suits you, no referral. For families who moved from Toronto or Vancouver. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Calgary",
    "tagline": "You shouldn't have to do the second move alone either.",
    "subtitle": "Sessions are by video, last 45 minutes and need no referral. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for families on the move",
                   "p": "Couples, children and teens, and work stress. The full list of 40+ therapists is on the therapists page.",
                   "pick": ["meysam-nikdanesh", "mohammadhossein-farvardin", "aliakbar-askari", "fatemeh-abazari", "mohammadreza-daroonparvar"]},
    "reviews": [2, 3, 4],
    "faq_h2": "Common questions about therapy from Calgary",
    "faqs": [
        {"q": "What times can I book from Calgary?",
         "a": "Whenever suits you. When you book, we set the session in Calgary time, so you don't have to work out the time difference yourself."},
        {"q": "We just moved from another province. Can we start couples therapy online?",
         "a": "Yes. Joint sessions are online, and your therapist will agree with you whether the first session is joint or separate."},
        {"q": "Do you see children who've had to change schools?",
         "a": "Yes, we have child and adolescent therapists. There's no fixed age for sessions with the child; the therapist works with the child, the parents or both, depending on the situation."},
        {"q": "Will insurance cover it?",
         "a": "Alberta Health won't. For workplace plans we can write a letter and session certificates if asked; acceptance is up to the insurer."},
        {"q": "What if the therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost, and refunds, if you ask for one, are processed within 72 hours."},
    ],
    "cta": {"eb": "From Calgary", "h2": "Start with a free conversation",
            "p": "Twenty minutes, on your own or with your partner, to work out which therapist to start with, at a time that suits you."},
}

PAGES = [fa, en]
