from us_common import *

S = "صفحه شهر سن‌دیگو"
fa_sections = (
    section("city", head(
        "سن‌دیگو · کالیفرنیا",
        "روانشناس ایرانی در سن‌دیگو: برای دانشجو و پژوهشگری که سال‌هاست خانه نرفته",
        "اگر در سن‌دیگو درس می‌خوانی، پست‌داکی یا در آزمایشگاه کار می‌کنی و دلت می‌خواهد به فارسی حرف بزنی، نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای دارد؛ "
        "بدون ارجاع و در هر ساعتی که برایت راحت است. دانشجوها تخفیف دارند.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("ویزایی که فقط یک بار در را باز می‌کند", [
                "دانشجوهای ایرانی سال‌هاست معمولاً ویزای تحصیلی یک‌بار ورود می‌گیرند؛ یعنی بیرون رفتن از آمریکا، حتی برای چند روز، یعنی دوباره ویزا گرفتن. "
                "از خرداد ۱۴۰۴ (ژوئن ۲۰۲۵) هم ورود اتباع ایران به آمریکا به‌طور کامل محدود شده و دفترهای بین‌الملل دانشگاه‌ها هشدار می‌دهند کسی که بیرون برود، به احتمال زیاد نمی‌تواند برگردد.",
                "نتیجه را در زندگی آدم‌ها می‌شود دید: عروسی خواهر از پشت گوشی، خداحافظی از راه دور با پدربزرگی که بیمار است، سوگی که مراسم ندارد. "
                "غمی که جایی برای تمام شدن پیدا نمی‌کند، ماه‌ها زیر کار و درس ادامه پیدا می‌کند و کم‌کم خواب و تمرکز را می‌گیرد. "
                '<a href="/blog/cant-see-family-visa-usa/">بخوان: سال‌ها ندیدن خانواده به خاطر ویزا</a>'],
                n=1, sources=[(PAAIA_VISA, "PAAIA، ویزای دانشجویی"), (NIAC_BAN, "NIAC، ممنوعیت ورود ۲۰۲۵"), (WASHU_BAN, "WashU، توصیه به دانشجوها")]),
            card("آزمایشگاه، استاد راهنما و قراردادی که هر سال تمدید می‌شود", [
                "طبق برآورد مرکز پژوهشی پیو، حدود ۲۵ هزار ایرانی‌آمریکایی در منطقه‌ی سن‌دیگو زندگی می‌کنند. در کل آمریکا هم، طبق گزارش دانشگاه چپمن، "
                "استاد و مدرس دانشگاه سومین شغل رایج ایرانی‌آمریکایی‌هاست.",
                "برای پژوهشگر مهاجر، وابستگی به یک استاد راهنما، بودجه‌ای که معلوم نیست سال بعد باشد و اقامتی که به همین قرارداد بسته است، "
                "اضطرابی می‌سازد که معمولاً جدی گرفته نمی‌شود؛ تا روزی که خواب به هم بریزد. "
                '<a href="/blog/phd-student-mental-health-usa/">بخوان: سلامت روان دانشجویان دکتری ایرانی در آمریکا</a>'],
                n=2, sources=[(PEW, "Pew Research Center، ۲۰۲۶"), (CHAPMAN, "Chapman University، ۲۰۲۶")]),
        ])
        + clock_block("America/Los_Angeles", "سن‌دیگو"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "کمک در سن‌دیگو",
        "یک خط محلی که فارسی هم جواب می‌دهد",
        "سن‌دیگو برای بحران و ارجاع یک شماره‌ی مشخص دارد. برای درمان ادامه‌دار به فارسی، جلسه‌ی آنلاین هم هست.")
        + cards([
            card("خط دسترسی و بحران سن‌دیگو (ACL)", [
                f"این خط رایگان و محرمانه شبانه‌روز جواب می‌دهد: {num('(888) 724-7240')}. همان مرکز محلی ۹۸۸ است؛ "
                "اگر از شماره‌ای با کد ۶۱۹ یا ۸۵۸ یا ۷۶۰ به ۹۸۸ زنگ بزنی، به همین‌جا وصل می‌شوی. با مترجم به بیش از ۲۰۰ زبان کمک می‌کند و بروشور فارسی هم دارد. "
                "اگر لازم باشد، تیم سیار بحران را هم به محل تو می‌فرستد."],
                icon="i-phone", sources=[(SD_ACL, "County of San Diego، ACL"), (SD_CRISIS, "County of San Diego")]),
            card("مرکز مشاوره‌ی دانشگاه", [
                "اگر دانشجو هستی، مرکز مشاوره‌ی دانشگاهت معمولاً اولین جای رایگان یا کم‌هزینه است و با بیمه‌ی دانشجویی هم آشناست. "
                "می‌شود همان‌جا شروع کرد و برای درمانی که به فارسی ادامه پیدا کند، با ما جلسه گذاشت."],
                icon="i-graduation"),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی دانشجویی هزینه را نمی‌دهد، "
                "ولی هزینه‌ی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کمتر است و دانشجوها تخفیف هم دارند. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                f"{S} · راه‌ها"),
        ])
        + topics([
            topic("i-pill", "tone-peach", "بی‌خوابی و اضطراب ماه‌های طولانی",
                  "اگر ماه‌هاست خواب درستی نداری و تمرکز کار آزمایشگاه را گرفته، یک جلسه با روانپزشک فارسی‌زبان شرح‌حال کامل را می‌گیرد. "
                  "نسخه‌ی داروخانه‌ی آمریکا را پزشک آمریکایی می‌نویسد؛ روانپزشک ما برایش گزارش کتبی انگلیسی می‌نویسد.",
                  f"{S} · روانپزشک", "روانپزشکی",
                  read=("/blog/farsi-speaking-psychiatrist-online/", "بخوان: روانپزشک آنلاین فارسی‌زبان")),
            topic("i-heart", "tone-coral", "رابطه‌ای که نصفش در ایران است",
                  "وقتی همسر یا نامزدت پشت همان ممنوعیت سفر مانده، رابطه هم مثل خودت معلق می‌شود. زوج‌درمانی آنلاین هست، حتی اگر یکی‌تان در ایران باشد.",
                  f"{S} · رابطه از راه دور", "زوج‌درمانی",
                  read=("/blog/long-distance-relationship-immigration/", "بخوان: رابطه از راه دور بعد از مهاجرت")),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. در سن‌دیگو، {num('988')} یا {num('(888) 724-7240')} "
                 "تو را به خط بحران محلی وصل می‌کند که شبانه‌روزی است و مترجم فارسی دارد.")
        + f'    {src([(SD_ACL, "County of San Diego، ACL")])}\n'
        + reading("برای خواندن", [
            ("/blog/phd-student-mental-health-usa/", "سلامت روان دانشجویان دکتری ایرانی در آمریکا: از استاد راهنما تا سال‌ها دوری از خانه"),
            ("/blog/cant-see-family-visa-usa/", "سال‌ها ندیدن خانواده به خاطر ویزا: وقتی نه تو می‌توانی بروی، نه آن‌ها بیایند"),
            ("/blog/green-card-waiting-anxiety/", "استرس انتظار گرین کارت: وقتی سال‌ها زندگی‌ات «در جریان بررسی» است"),
        ])
        + us_others("san-diego"))
)

PICK = ["meysam-nikdanesh", "nima-khazri", "negin-milani", "mahsa-naseri", "hadis-negahdari"]

fa = {
    "path": "cities/san-diego/index.html",
    "description": "روانشناس ایرانی در سن‌دیگو برای دانشجو و پژوهشگر: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون ارجاع، در هر ساعتی که راحتی و با تخفیف دانشجویی. خط بحران فارسی‌پذیر سن‌دیگو. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از سن‌دیگو",
    "tagline": "وقتی نمی‌شود به خانه رفت، می‌شود به زبان خانه حرف زد.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. دانشجوها تخفیف دارند و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای دوری، سوگ و فشار کار پژوهشی",
                   "p": "درمانگرهایی که با اضطراب، سوگ از راه دور و فرسودگی کار می‌کنند، و روانپزشک برای وقتی که بی‌خوابی طول کشیده. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [0, 1, 3],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از سن‌دیگو",
    "faqs": [
        {"q": "از سن‌دیگو چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت سن‌دیگو هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "دانشجو هستم؛ تخفیف دارید؟",
         "a": "بله، برای دانشجوها تخفیف داریم. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "بیمه‌ی دانشجویی‌ام هزینه را می‌دهد؟",
         "a": "بیمه‌ی دانشجویی معمولاً فقط درمانگرهای شبکه‌ی خودش را پوشش می‌دهد و هزینه‌ی جلسه با نیک‌مایند را نمی‌دهد. اگر مدرکی بخواهد، نامه و گواهی جلسه برایت می‌نویسیم؛ پذیرفتنش با خودشان است."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که در داروخانه‌ی آمریکا پیچیده می‌شود باید از پزشک دارای مجوز آمریکا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت یا مرکز سلامت دانشگاه گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از سن‌دیگو", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو این روزها چه چیزی سنگین‌تر است: دوری، درس و کار، یا خبری که از خانه رسیده. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده."},
}

# ---------------------------------------------------------------- English
E = "City page San Diego (EN)"
en_sections = (
    section("city", head(
        "San Diego · California",
        "Therapy in Farsi for Iranian students and researchers in San Diego",
        "If you're doing a PhD or a postdoc in San Diego, or you're the partner who moved here with someone who is, NikMind offers 45-minute online sessions in Farsi, "
        "with no referral and at a time that suits you. There's a student discount, and the first 20-minute conversation is free.",
        eyebrow_icon="i-map-pin")
        + prose([
            "For years, Iranian students have usually been issued single-entry visas: leave the US for a conference or a family visit, and you need a new visa to come back. "
            "Since June 2025, Iranian nationals have also been under a full US entry ban, and university international offices warn that anyone who leaves is unlikely to be allowed back in.",
            "So people miss weddings, say goodbye to a sick grandparent over a phone screen, and grieve without a funeral to go to. Grief like that has nowhere to settle. "
            "It sits under the lab work for months and shows up as broken sleep, a short temper, or a sudden flatness about the research you used to love.",
        ])
        + f'    {src([(PAAIA_VISA, "PAAIA: student visas"), (NIAC_BAN, "NIAC: 2025 travel ban"), (WASHU_BAN, "WashU: travel guidance")])}\n'
        + clock_block("America/Los_Angeles", "San Diego", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in San Diego",
        "A local line that can work in Farsi, and a therapist who does",
        None)
        + cards([
            card("San Diego Access & Crisis Line", [
                f"Free, confidential and open 24/7: {num('(888) 724-7240')}. It's the county's local 988 center, so calling 988 from a 619, 858 or 760 number reaches it too. "
                "Interpreters cover more than 200 languages, there's a Farsi brochure, and it can send a mobile crisis team if needed."],
                icon="i-phone", lang="en", sources=[(SD_ACL, "County of San Diego: ACL")]),
            card("Your campus counselling centre", [
                "For students, campus counselling is usually the first free or low-cost stop, and it knows your student insurance. "
                "You can start there and add sessions in Farsi with us if you want therapy in your own language."],
                icon="i-graduation", lang="en"),
            ours_card("Online sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. Student insurance won't pay, "
                "but a session usually costs less than an uncovered private session in the US, and students get a discount."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. In San Diego, {num('988')} or {num('(888) 724-7240')} reaches the local crisis line, "
                 "which answers 24/7 and has Farsi interpreters.")
        + f'    {src([(SD_ACL, "County of San Diego: ACL")])}\n'
        + reading("Further reading", [
            ("/en/blog/phd-student-mental-health-usa/", "PhD Student Mental Health USA: Advisors, Funding and Years Away From Home"),
            ("/en/blog/cant-see-family-visa-usa/", "Not Seeing Family for Years Because of Visa Rules: Living With the Distance"),
        ], lang="en")
        + us_others("san-diego", "en"))
)

en = {
    "path": "en/cities/san-diego/index.html",
    "description": "Farsi-speaking therapist for Iranian students, postdocs and families in San Diego: 45-minute online sessions, no referral, any time that suits you, with a student discount. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from San Diego",
    "tagline": "When you can't go home, you can still talk in the language of home.",
    "subtitle": "Video sessions of 45 minutes with no referral. Students get a discount, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for distance, grief and research pressure",
                   "p": "Therapists who work with anxiety, grief at a distance and burnout, plus a psychiatrist for when the insomnia has gone on too long. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [0, 1, 3],
    "faq_h2": "Common questions from San Diego",
    "faqs": [
        {"q": "What times can I book from San Diego?",
         "a": "Whenever suits you. When you book, we set the session in San Diego time, so you don't have to work out the time difference."},
        {"q": "Is there a student discount?",
         "a": "Yes. Ask our team on WhatsApp for the details."},
        {"q": "Will my student health insurance cover it?",
         "a": "Usually not; student plans tend to cover only their own network. If your plan asks, we can write a letter and session certificates, but whether they accept them is up to them."},
        {"q": "My partner is still in Iran. Can we do couples sessions?",
         "a": "Yes. Couples sessions are online, so each of you can join from where you are, including from Iran."},
        {"q": "Can your psychiatrist prescribe for me?",
         "a": "A prescription filled in the US has to come from a US-licensed prescriber. Our psychiatrist assesses you and writes an English report for your doctor or campus health centre."},
    ],
    "cta": {"eb": "From San Diego", "h2": "A free 20-minute conversation",
            "p": "Tell us what's heaviest right now: the distance, the lab, or news from home. We suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
