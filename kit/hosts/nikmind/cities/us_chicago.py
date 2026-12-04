from us_common import *

S = "صفحه شهر شیکاگو"
fa_sections = (
    section("city", head(
        "شیکاگو · ایلینوی",
        "روانشناس ایرانی در شیکاگو: برای جامعه‌ای کوچک که هر کس زبان و باور خودش را دارد",
        "از شیکاگو و حومه‌اش می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع و در هر ساعتی که برایت راحت است. "
        "لازم نیست اول توضیح بدهی کجای ایران به دنیا آمده‌ای یا خانه‌تان به چه زبانی حرف می‌زند.",
        eyebrow_icon="i-map-pin")
        + prose([
            "دانشنامه‌ی تاریخ شیکاگو جامعه‌ی ایرانی این شهر را «بزرگ نیست» توصیف می‌کند: در پایان قرن بیستم بین ۶ تا ۱۰ هزار نفر در خود شهر و تا ۳۰ هزار نفر در کل منطقه. "
            "ولی همین جمع کوچک تقریباً همه‌ی ایران را در خودش دارد: ترک‌های آذری، کردها، بهایی‌ها و یهودیان ایرانی، کنار اکثریتی که فارسی‌زبان و شیعه‌اند.",
            "ریشه‌ی بعضی از این پیوندها از انقلاب هم قدیمی‌تر است. نخستین آشوری‌های شیکاگو در دهه‌ی ۱۸۹۰ جوان‌هایی از ارومیه بودند، "
            "و معبد بهایی ویلمت، در شمال شهر، تنها معبد بهایی آمریکای شمالی است.",
        ])
        + f'    {src([(CHI_ENC, "Encyclopedia of Chicago، ایرانی‌ها"), (CHI_ASSYR, "Encyclopedia of Chicago، آشوری‌ها"), (WILMETTE, "The Cultural Landscape Foundation")])}\n'
        + cards([
            card("ایرانی، ولی نه فقط با یک روایت", [
                "در جمعی که کوچک است، هر کس زود برچسب می‌خورد: «این‌ها آذری‌اند»، «آن‌ها بهایی‌اند»، «این خانواده مذهبی است». "
                "برای کسی که خودش را بین چند هویت می‌بیند، مثلاً خانه به ترکی حرف می‌زند و با دوستانش فارسی، یا در خانواده‌ای با دو دین بزرگ شده، "
                "گاهی سخت‌ترین سؤال همین است که «من کجای این جمع جا می‌شوم؟»."],
                n=1),
            card("ازدواجی که دو خانواده را به هم می‌رساند", [
                "زوج‌هایی که از دو قوم یا دو باور می‌آیند، معمولاً سر خودِ رابطه کمتر گیر می‌کنند تا سر خانواده‌ها: اسم بچه، مراسم، تعطیلات، اینکه بچه به چه زبانی حرف بزند. "
                "این‌ها اختلاف سلیقه نیستند؛ هر کدام به وفاداری آدم به خانواده‌ی خودش گره خورده‌اند. "
                '<a href="/blog/marriage-counseling-iranians-abroad/">بخوان: زوج‌درمانی برای ایرانیان خارج از کشور</a>'],
                n=2),
        ])
        + clock_block("America/Chicago", "شیکاگو"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-free", head(
        "رایگان در شیکاگو",
        "شهری که برای سلامت روان، بیمه و وضعیت اقامت نمی‌پرسد",
        None)
        + prose([
            "مراکز سلامت روان اداره‌ی بهداشت شیکاگو (CDPH) درمان سرپایی رایگان می‌دهند، بدون توجه به بیمه، وضعیت اقامت یا توان پرداخت. "
            "شبکه‌ی همکارانشان در همه‌ی محله‌های شهر هست. اگر بیمه نداری یا وضعیت اقامتت مشخص نیست، این راه را جدی بگیر.",
        ])
        + cards([
            card("مراکز سلامت روان CDPH", [
                f"برای پیدا کردن نزدیک‌ترین مرکز، از مرکز سلامت Greater Lawn کمک بگیر: {num('312-747-1020')}. برای پیدا کردن خدمات محله‌ات هم می‌توانی با {num('211')} تماس بگیری."],
                icon="i-map-pin", sources=[(CDPH_MHC, "City of Chicago، مراکز سلامت روان"), (CDPH_FREE, "CDPH، معرفی کلینیک‌ها")]),
            card("۹۸۸ با مترجم فارسی", [
                f"خط ملی بحران و خودکشی شبانه‌روزی است؛ به {num('988')} زنگ بزن یا پیامک بده. در تماس تلفنی می‌توانی مترجم فارسی بخواهی."],
                icon="i-globe", sources=[(L988, "988 Lifeline، زبان‌ها")]),
            ours_card("جلسه‌ی فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. "
                "اگر دلت می‌خواهد کسی بیرون از جمع کوچک شیکاگو، به زبان خودت، حرفت را بشنود، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. خط {num('988')} همیشه جواب می‌دهد.")
        + topics([
            topic("i-users", "tone-mint", "هویتی که در یک کلمه جا نمی‌شود",
                  "اگر بین زبان خانه، زبان کوچه و زبان کار جابه‌جا می‌شوی و گاهی هیچ‌کدام کاملاً مال تو نیست، این موضوع خوبی برای جلسه است.",
                  f"{S} · هویت", "درمان فردی"),
            topic("i-heart-handshake", "tone-coral", "زوجی از دو خانواده‌ی متفاوت",
                  "برای اینکه اختلاف خانواده‌ها به اختلاف شما تبدیل نشود. زوج‌درمانگر ما با هر دو نفر کار می‌کند.",
                  f"{S} · زوج", "زوج‌درمانی"),
        ])
        + reading("برای خواندن", [
            ("/blog/marriage-counseling-iranians-abroad/", "مشاوره ازدواج برای ایرانیان خارج از کشور: زوج‌درمانی آنلاین به فارسی"),
            ("/blog/culture-shock-usa/", "شوک فرهنگی در آمریکا: چیزهایی که ایرانی‌ها را غافلگیر می‌کند و راه کنار آمدن"),
            ("/blog/iranian-american-parents-and-kids/", "شکاف نسلی والدین ایرانی و فرزندان آمریکایی: پلی بین دو دنیا"),
        ])
        + us_others("chicago"),
        cls="section bg-fade-down")
)

PICK = ["meysam-nikdanesh", "elham-shariati", "farimah-farhangi", "nima-khazri", "mohammadreza-mohseni"]

fa = {
    "path": "cities/chicago/index.html",
    "description": "روانشناس ایرانی در شیکاگو: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع، در هر ساعتی که راحتی. برای هویت چندلایه، زوج‌های دو فرهنگی و خانواده. مراکز رایگان سلامت روان شیکاگو و ۹۸۸ با مترجم فارسی. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از شیکاگو",
    "tagline": "جامعه‌ی کوچک، آدم‌های گوناگون.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع پزشک لازم ندارد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و وقتش را با ساعت شیکاگو هماهنگ می‌کنیم.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "درمانگرهایی برای هویت، رابطه و خودشناسی",
                   "p": "دو درمانگر تحلیلی برای کسی که می‌خواهد ریشه‌ی حالش را بفهمد، روان‌درمانگر برای رابطه و زوج‌درمانگر برای زوج‌هایی که از دو خانواده‌ی متفاوت آمده‌اند. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 2, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از شیکاگو",
    "faqs": [
        {"q": "از شیکاگو چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت شیکاگو هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "خانواده‌ی ما آذری‌زبان است و فارسی‌ام کامل نیست؛ مشکلی پیش می‌آید؟",
         "a": "نه. جلسه به فارسی است و درمانگر صبر می‌کند تا حرفت را به زبان خودت پیدا کنی. اگر کلمه‌ای پیدا نشد، با هم پیدایش می‌کنیم."},
        {"q": "باید درباره‌ی دین یا قومیتم توضیح بدهم؟",
         "a": "فقط اگر خودت بخواهی و به موضوع جلسه ربط داشته باشد. درمانگرهای ما با مراجعان از قومیت‌ها و باورهای مختلف کار می‌کنند و قضاوت جای جلسه نیست."},
        {"q": "در جمع کوچک ایرانی‌های شیکاگو، کسی می‌فهمد که پیش روانشناس می‌روم؟",
         "a": "نه، مگر خودت بگویی. جلسه ضبط نمی‌شود، پرونده فقط دست درمانگر خودت است و ما سراغ هیچ‌کس از اطرافیانت نمی‌رویم؛ تنها استثنا وقتی است که جان کسی در خطر جدی باشد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از شیکاگو", "h2": "گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است",
            "p": "بگو چه چیزی ذهنت را مشغول کرده. درمانگری پیشنهاد می‌شود که با همین موضوع کار کرده، در ساعتی که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "City page Chicago (EN)"
en_sections = (
    section("city", head(
        "Chicago · Illinois",
        "A Farsi-speaking therapist in Chicago, whatever your family's story",
        "You can see a Farsi-speaking therapist from Chicago online: 45-minute sessions, no referral, at a time that suits you. "
        "Some of our therapists also work in English, which matters if you grew up here and think in English, or your partner does.",
        eyebrow_icon="i-map-pin")
        + prose([
            "The Encyclopedia of Chicago calls the city's Iranian community \"not large\" (6,000 to 10,000 in the city and up to 30,000 in the metro area at the end of the twentieth century) "
            "but notes that it reflects Iran's diversity: Azeri Turks, Kurds, Baháʼís and Iranian Jews alongside a Persian-speaking Shia majority. "
            "If your family is Assyrian from Urmia, Armenian or Baháʼí, or your grandparents spoke Azeri at home, \"Iranian\" was never a single story for you.",
        ])
        + f'    {src([(CHI_ENC, "Encyclopedia of Chicago")])}\n'
        + topics([
            topic("i-users", "tone-mint", "Between several identities",
                  "Raised in one language, schooled in another, answering to a third at work. Therapy is a place to work out which parts are yours.",
                  f"{E} · identity", "Individual Therapy", lang="en"),
            topic("i-heart-handshake", "tone-coral", "Two families, one couple",
                  "Mixed couples usually struggle less with each other than with the families: names, holidays, which language the kids speak. We work with both partners, in English if you prefer.",
                  f"{E} · couples", "Couples Therapy", lang="en"),
        ])
        + clock_block("America/Chicago", "Chicago", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-free", head(
        "Free in Chicago",
        "Mental health care that doesn't ask about insurance or status",
        "Chicago Department of Public Health mental health centers offer free outpatient care regardless of insurance, immigration status or ability to pay.")
        + cards([
            card("CDPH mental health centers", [
                f"To find the nearest center, the Greater Lawn health hub can direct you: {num('312-747-1020')}. You can also call {num('211')} for services in your neighbourhood."],
                icon="i-map-pin", lang="en", sources=[(CDPH_MHC, "City of Chicago"), (CDPH_FREE, "CDPH clinics")]),
            ours_card("Sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. If you'd rather talk to someone outside Chicago's small community, "
                "the first 20-minute conversation is free."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. Call or text {num('988')} any time; phone callers can ask for a Farsi interpreter.")
        + f'    {src([(L988, "988 Lifeline: languages")])}\n'
        + reading("More to read", [
            ("/en/blog/marriage-counseling-iranians-abroad/", "Farsi Speaking Marriage Counselor: Online Couples Therapy for Iranians Abroad"),
            ("/en/blog/iranian-american-parents-and-kids/", "Iranian American Parents and Kids: Building a Bridge Between Two Worlds"),
        ], lang="en")
        + us_others("chicago", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/chicago/index.html",
    "description": "Farsi-speaking therapist for Iranians in Chicago: 45-minute online sessions, no referral, at a time that suits you. For layered identities, mixed couples and families. Free CDPH mental health centers and 988 with a Farsi interpreter. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Chicago",
    "tagline": "A small community with many stories.",
    "subtitle": "Video sessions of 45 minutes, no referral needed. The first 20-minute conversation is free, and we set the time in Chicago time.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Therapists for identity, relationships and self-understanding",
                   "p": "Two analytic therapists, a psychotherapist for relationships and a couples therapist for partners from different backgrounds. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 2, 3],
    "faq_h2": "Common questions from Chicago",
    "faqs": [
        {"q": "What times can I book from Chicago?",
         "a": "Whenever suits you. When you book, we set the session in Chicago time, so you don't have to work out the time difference."},
        {"q": "My Farsi isn't great. Can I still have sessions?",
         "a": "Yes. Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English, and in Farsi sessions your therapist will take the time to find the words with you."},
        {"q": "Do I have to explain my religion or ethnicity?",
         "a": "Only if you want to and it matters for what you bring. Our therapists work with clients of many backgrounds and beliefs."},
        {"q": "Will anyone in the community find out?",
         "a": "Not unless you tell them. Sessions are never recorded, your file is seen only by your therapist, and we never reach out to anyone you know, unless someone's life is at serious risk."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it is processed within 72 hours."},
    ],
    "cta": {"eb": "From Chicago", "h2": "The first 20-minute conversation is free",
            "p": "Tell us what's on your mind. We'll suggest a therapist who has worked with the same thing, at a time that suits you."},
}

PAGES = [fa, en]
