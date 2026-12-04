from us_common import *

S = "صفحه شهر هیوستون"
fa_sections = (
    section("city", head(
        "هیوستون · تگزاس",
        "روانشناس ایرانی در هیوستون: جلسه‌ی فارسی، چه بیمه داشته باشی چه نه",
        "در هیوستون برای جلسه با روانشناس فارسی‌زبان نه بیمه لازم است نه ارجاع. نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد، در هر ساعتی که برایت راحت است، "
        "و هزینه‌اش معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کمتر است.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("تگزاس، ایالتی که بیمه برای خیلی‌ها نیست", [
                "طبق داده‌های سرشماری آمریکا، ۱۶٫۵ درصد مردم تگزاس در ۲۰۲۵ هیچ بیمه‌ی درمانی نداشتند؛ تقریباً دو برابر میانگین کشور (۸٫۴ درصد) و بیشتر از هر ایالت دیگر.",
                "برای کسی که قرارداد موقت دارد یا کسب‌وکار خودش را راه انداخته، «بعداً می‌روم» معمولاً یعنی هیچ‌وقت. "
                "اضطراب و بی‌خوابی ماه‌ها کش پیدا می‌کند، چون هر جلسه حساب‌وکتاب جدا دارد و آدم آن‌قدر صبر می‌کند تا کار به بحران بکشد."],
                n=1, sources=[(TX_UNINS, "Texas Public Radio، از داده‌های Census")]),
            card("بعد از بریل، هر هشدار هواشناسی فرق می‌کند", [
                "طوفان بریل در تیر ۱۴۰۳ (ژوئیه‌ی ۲۰۲۴) برق حدود ۲٫۲ میلیون مشترک CenterPoint را در منطقه‌ی هیوستون قطع کرد، آن هم وسط گرمای تابستان، و برای خیلی‌ها چند روز طول کشید.",
                "اضطراب طوفان در هیوستون فقط ترس از باد نیست؛ ترس از روزهای بی‌برق و بی‌کولر است. بعد از چنین تجربه‌ای، بعضی‌ها با هر هشدار دوباره همان حال را پیدا می‌کنند: "
                "تپش قلب، چک کردن مدام اخبار، خرید و انبار کردن، و بچه‌هایی که ترس پدر و مادر را زودتر از همه می‌گیرند. "
                '<a href="/blog/hurricane-anxiety-houston/">بخوان: اضطراب طوفان در هیوستون</a>'],
                n=2, sources=[(BERYL, "PBS NewsHour")]),
            card("دومین ایالت ایرانی‌های آمریکا", [
                "طبق برآورد مرکز پژوهشی پیو، حدود ۵۵ هزار ایرانی‌آمریکایی در تگزاس زندگی می‌کنند؛ بعد از کالیفرنیا، بیشتر از هر ایالت دیگر. "
                "ولی جمع پراکنده است و خیلی از بچه‌ها در مدرسه‌هایی بزرگ می‌شوند که شاید تنها ایرانی کلاسشان باشند. "
                '<a href="/blog/raising-iranian-kids-in-texas/">بخوان: تربیت فرزند ایرانی در تگزاس</a>'],
                n=3, sources=[(PEW, "Pew Research Center، ۲۰۲۶")]),
        ])
        + clock_block("America/Chicago", "هیوستون"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-kids", head(
        "برای خانواده‌ها",
        "وقتی نگرانی پدر و مادر به بچه‌ها می‌رسد",
        "درمانگرهای کودک و نوجوان ما با خود بچه کار می‌کنند و جداگانه با پدر و مادر. این دو موقعیت در خانواده‌های هیوستون آشناست.")
        + topics([
            topic("i-baby", "tone-peach", "بچه‌ای که از طوفان می‌ترسد",
                  "بعضی بچه‌ها بعد از یک طوفان بد، با هر رعد و هر قطعی برق دوباره می‌ترسند، بد می‌خوابند یا از تنها ماندن فرار می‌کنند. چند جلسه با درمانگر کودک، برای بچه و برای پدر و مادر، کمک می‌کند.",
                  f"{S} · کودک", "کودک و نوجوان"),
            topic("i-users", "tone-mint", "نوجوانی که بین دو فرهنگ گیر کرده",
                  "در مدرسه یک آدم است و در خانه یکی دیگر. وقتی این دو با هم دعوا می‌کنند، نتیجه‌اش معمولاً سکوت یا قهر است، نه گفت‌وگو.",
                  f"{S} · نوجوان", "کودک و نوجوان",
                  read=("/blog/iranian-american-parents-and-kids/", "بخوان: شکاف نسلی والدین ایرانی و فرزندان آمریکایی")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "اگر بیمه نداری",
        "سه شماره و یک جلسه‌ی فارسی",
        None)
        + cards([
            card("هریس سنتر: مرجع سلامت روان شهرستان هریس", [
                f"خط بحران و دسترسی هریس سنتر شبانه‌روزی است: {num('713-970-7000')}، یا رایگان از خارج شهر {num('1-866-970-7000')}. "
                "برای کمک در بحران و برای پرسیدن درباره‌ی خدمات همین شهرستان، که برای کسانی که بیمه ندارند مهم است."],
                icon="i-phone", sources=[(HARRIS, "The Harris Center")]),
            card("۹۸۸ با مترجم فارسی", [
                f"خط ملی بحران و خودکشی آمریکا شبانه‌روزی است؛ به {num('988')} زنگ بزن یا پیامک بده. در تماس تلفنی می‌توانی مترجم فارسی بخواهی."],
                icon="i-globe", sources=[(L988, "988 Lifeline، زبان‌ها")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. برای جلسه با ما بیمه لازم نیست، "
                "و هزینه‌ی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کمتر است. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. خط بحران هریس سنتر ({num('713-970-7000')}) و {num('988')} همیشه جواب می‌دهند.")
        + f'    {src([(HARRIS, "The Harris Center"), (L988, "988 Lifeline")])}\n'
        + reading("برای خواندن، از همین شهر", [
            ("/blog/hurricane-anxiety-houston/", "اضطراب طوفان در هیوستون: وقتی هر هشدار دلت را می‌لرزاند"),
            ("/blog/raising-iranian-kids-in-texas/", "تربیت فرزند ایرانی در تگزاس: مدرسه، زبان فارسی و دوست‌های تازه"),
            ("/blog/therapy-insurance-usa-farsi/", "بیمه و روانشناس فارسی‌زبان در آمریکا: از in-network تا جلسه‌ی آنلاین"),
        ])
        + us_others("houston"))
)

PICK = ["meysam-nikdanesh", "fatemeh-shabani", "azin-fathi", "fariba-kamali", "yousef-asmari"]

fa = {
    "path": "cities/houston/index.html",
    "description": "روانشناس ایرانی در هیوستون: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، بدون بیمه و ارجاع، در هر ساعتی که راحتی. برای اضطراب بعد از طوفان، کودک و نوجوان و خانواده. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هیوستون",
    "tagline": "برای حرف‌زدن به فارسی لازم نیست اول بیمه پیدا کنی.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و نه ارجاع لازم دارد نه بیمه. اگر نمی‌دانی از کجا شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر، از کودک تا بزرگسال",
                   "p": "درمانگرهای کودک و نوجوان برای بچه‌هایی که می‌ترسند یا بین دو فرهنگ مانده‌اند، و روانشناس‌های بالینی برای اضطراب پدر و مادرها. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [2, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از هیوستون",
    "faqs": [
        {"q": "از هیوستون چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت هیوستون هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "بیمه ندارم؛ می‌توانم با شما جلسه بگیرم؟",
         "a": "بله. برای جلسه با نیک‌مایند نه بیمه لازم است نه ارجاع پزشک. اگر بعداً بیمه‌ای مدرک خواست، نامه و گواهی جلسه می‌نویسیم."},
        {"q": "برای بچه‌ی شش‌ساله‌ام هم درمانگر دارید؟",
         "a": "بله. درمانگرهای کودک ما با خود بچه و با پدر و مادر کار می‌کنند. سن ثابتی برای شروع جلسه با خود بچه نداریم؛ درمانگر بعد از حرف‌زدن با شما تصمیم می‌گیرد."},
        {"q": "روانپزشک شما می‌تواند برایم دارو بنویسد؟",
         "a": "نسخه‌ای که در داروخانه‌ی آمریکا پیچیده می‌شود باید از پزشک دارای مجوز آمریکا باشد. روانپزشک ما ارزیابی می‌کند و برای پزشک خودت گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از هیوستون", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان",
            "p": "بگو نگرانی‌ات درباره‌ی خودت است یا بچه‌ات. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "City page Houston (EN)"
en_sections = (
    section("city", head(
        "Houston · Texas",
        "A Farsi-speaking therapist in Houston, insured or not",
        "You don't need insurance or a referral to see a Farsi-speaking therapist from Houston. NikMind offers 45-minute online sessions at a time that suits you, "
        "usually for less than an uncovered private session in the US. Dr. Meysam Nikdanesh also sees clients in English.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("The most uninsured state", [
                "Census data show 16.5% of Texans had no health insurance in 2025, almost double the national rate of 8.4% and the highest of any state. "
                "If you're a contractor, run your own business or are between jobs, therapy tends to wait until things are already bad."],
                n=1, lang="en", sources=[(TX_UNINS, "Texas Public Radio, from Census data")]),
            card("After Beryl", [
                "Hurricane Beryl knocked out power to about 2.2 million CenterPoint customers in July 2024, in full summer heat, and for many it took days to come back. "
                "Since then some people feel every storm alert in their body: a racing heart, refreshing the news, stockpiling, and kids who pick up the fear first. "
                '<a href="/en/blog/hurricane-anxiety-houston/">Read: Hurricane anxiety in Houston</a>'],
                n=2, lang="en", sources=[(BERYL, "PBS NewsHour")]),
        ])
        + clock_block("America/Chicago", "Houston", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Houston",
        "Local numbers, and a therapist who speaks your parents' language",
        "Texas has the second-largest Iranian-American population after California, about 55,000 people by Pew's estimate. The community is spread out, so the right therapist is rarely around the corner.")
        + cards([
            card("The Harris Center", [
                f"Harris County's mental health authority runs a 24/7 crisis and access line: {num('713-970-7000')}, or toll-free {num('1-866-970-7000')}. "
                "It's also where to ask about county services if you don't have insurance."],
                icon="i-phone", lang="en", sources=[(HARRIS, "The Harris Center"), (PEW, "Pew Research Center, 2026")]),
            ours_card("Online sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. You don't need insurance to book, "
                "and our child and teen therapists work with kids and parents separately."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-users", "tone-mint", "Raising Iranian kids in Texas",
                  "Farsi at home, English at school, and a teenager who is one person in each. When those two clash, the result is usually silence, not conversation.",
                  f"{E} · family", "Child & Adolescent",
                  read=("/en/blog/raising-iranian-kids-in-texas/", "Read: Raising Iranian kids in Texas"), lang="en"),
            topic("i-heart", "tone-coral", "Booking for a parent",
                  "If your mother or father is struggling and would only ever open up in Farsi, you can book for them and help with the first video call.",
                  f"{E} · parents", "Individual Therapy", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. The Harris Center ({num('713-970-7000')}) and {num('988')} answer 24/7; "
                 "on 988 you can ask for a Farsi interpreter.")
        + f'    {src([(HARRIS, "The Harris Center"), (L988, "988 Lifeline: languages")])}\n'
        + reading("More from Houston", [
            ("/en/blog/hurricane-anxiety-houston/", "Hurricane Anxiety Houston: When Every Storm Alert Sets Off Your Heart"),
            ("/en/blog/therapy-insurance-usa-farsi/", "Does Insurance Cover Therapy in the US? A Guide for Farsi Speakers"),
        ], lang="en")
        + us_others("houston", "en"))
)

en = {
    "path": "en/cities/houston/index.html",
    "description": "Farsi-speaking therapist for Iranians in Houston: 45-minute online sessions with no insurance or referral needed, at a time that suits you. Help with storm anxiety, kids, teens and family. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from Houston",
    "tagline": "You shouldn't need insurance to talk to someone in your own language.",
    "subtitle": "Video sessions of 45 minutes, no referral and no insurance needed. If you're not sure where to start, the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists, from kids to adults",
                   "p": "Child and teen therapists for kids who are scared or caught between two cultures, and clinical psychologists for anxious parents. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [2, 3, 4],
    "faq_h2": "Common questions from Houston",
    "faqs": [
        {"q": "What times can I book from Houston?",
         "a": "Whenever suits you. When you book, we set the session in Houston time, so you don't have to work out the time difference."},
        {"q": "I don't have insurance. Can I still book?",
         "a": "Yes. You don't need insurance or a referral for NikMind. If an insurer later asks for paperwork, we can write a letter and session certificates."},
        {"q": "Do you have therapists for young children?",
         "a": "Yes. Our child therapists work with the child and with the parents. There's no fixed age for sessions with the child directly; the therapist decides after talking with you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English. Mention it when you book."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. If you're unhappy with a session and ask for a refund, it is processed within 72 hours."},
    ],
    "cta": {"eb": "From Houston", "h2": "A free 20-minute conversation",
            "p": "Tell us whether you're worried about yourself or your child. We suggest a therapist who has worked with the same thing, at a time that suits you."},
}

PAGES = [fa, en]
