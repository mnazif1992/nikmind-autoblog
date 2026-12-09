from us_common import *

S = "صفحه شهر لس‌آنجلس"
fa_sections = (
    section("city", head(
        "لس‌آنجلس · کالیفرنیا",
        "روانشناس ایرانی در لس‌آنجلس: وقتی همه همدیگر را می‌شناسند",
        "در لس‌آنجلس روانشناس فارسی‌زبان کم نیست؛ پیدا کردن کسی که در حلقه‌ی آشناهایت نباشد سخت‌تر است. "
        "نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد، با درمانگرهایی که در تهران کار می‌کنند، بدون ارجاع و در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-map-pin")
        + prose([
            "طبق برآورد مرکز پژوهشی پیو از داده‌های ۲۰۲۴، حدود ۲۳۰ هزار ایرانی‌آمریکایی در منطقه‌ی شهری لس‌آنجلس زندگی می‌کنند (این منطقه اورنج کانتی را هم در بر می‌گیرد)؛ "
            "تقریباً سه نفر از هر ده ایرانی آمریکا. اداره‌ی سلامت روان شهرستان لس‌آنجلس هم فارسی را جزو سیزده «زبان آستانه»ی خودش آورده؛ "
            "یعنی زبان‌هایی که اطلاعات و خدمات این اداره باید به آن‌ها هم در دسترس باشد.",
            "این نزدیکی یک روی دیگر هم دارد. روان‌درمانگرها زیاد می‌شنوند که «دکترش دوست خاله‌ام است» یا «سر عروسی بعدی می‌بینمش». "
            "آدم وقتی می‌داند درمانگرش را در مهمانی بعدی می‌بیند، حرف اصلی را نگه می‌دارد. درمانگری که در تهران است فارسی و فرهنگ را می‌فهمد، ولی جزو هیچ جمعی در لس‌آنجلس نیست.",
        ])
        + f'    {src([(PEW, "Pew Research Center، ۲۰۲۶"), (LA_LANG, "LACDMH، برنامه‌ی دسترسی زبانی")])}\n'
        + clock_block("America/Los_Angeles", "لس‌آنجلس"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-generations", head(
        "سه نسل در یک شهر",
        "آنچه یک روان‌درمانگر در خانواده‌های ایرانی لس‌آنجلس می‌بیند",
        "جامعه‌ی ایرانی لس‌آنجلس از قدیمی‌ترین جمع‌های ایرانی بیرون از ایران است و حالا سن دارد. موضوع‌هایی که آدم‌ها را به جلسه می‌آورد هم با همین سن عوض شده.")
        + cards([
            card("پدر و مادری که حالا هفتاد و چند ساله‌اند", [
                "خیلی از کسانی که اواخر دهه‌ی ۵۰ و در دهه‌ی ۶۰ آمدند، امروز سالمندند. طبق گزارش ۲۰۲۶ دانشگاه چپمن بر پایه‌ی داده‌های سرشماری آمریکا، "
                "حدود ۲۷ درصد ایرانی‌آمریکایی‌ها شصت سال یا بیشتر دارند.",
                "در شهری که بی ماشین جایی نمی‌شود رفت، روزی که پدر دیگر رانندگی نمی‌کند دنیایش کوچک می‌شود. افسردگی سالمندها هم کمتر با جمله‌ی «افسرده‌ام» می‌آید؛ "
                "بیشتر به شکل بدخلقی، بی‌خوابی یا دردهایی که پزشک دلیلش را پیدا نمی‌کند."],
                n=1, sources=[(CHAPMAN, "Chapman University، ۲۰۲۶")]),
            card("نسل وسط: بچه‌ها از یک طرف، پدر و مادر از طرف دیگر", [
                "اگر چهل و چند ساله‌ای، احتمالاً هم دنبال کلاس بچه‌هایی و هم دنبال نوبت دکتر پدر و مادرت. خستگی این نقش معمولاً دیده نمی‌شود، چون اسمش را «وظیفه» گذاشته‌ایم. "
                "وقتی کم‌حوصلگی و احساس گناه با هم می‌آیند، وقت حرف‌زدن است. "
                '<a href="/blog/caring-for-aging-parents-in-the-us/">بخوان: مراقبت از پدر و مادر سالمند در آمریکا</a>'],
                n=2),
            card("زوج‌ها و «حرف مردم»", [
                "در جمعی که همه همدیگر را می‌شناسند، دعوای یک زوج زود خبر می‌شود و دو خانواده هم نظر می‌دهند. خیلی از زوج‌ها برای همین سراغ مشاور نمی‌روند، "
                "یا وقتی می‌روند که کار از گفت‌وگو گذشته. زوج‌درمانی آنلاین با درمانگری بیرون از این جمع، جای امن‌تری برای شروع است. "
                '<a href="/blog/persian-couples-therapy-los-angeles/">بخوان: زوج‌درمانی ایرانی در لس‌آنجلس</a>'],
                n=3),
        ])
        + inline_cta("اگر یکی از این‌ها قصه‌ی خانه‌ی شماست",
                     "می‌توانی برای خودت، برای دوتایی‌تان یا برای پدر و مادرت وقت بگیری. جلسه‌ی اول را می‌شود با هم شروع کرد.",
                     f"{S} · سه نسل", "سلام، از لس‌آنجلس پیام می‌دهم و درباره‌ی جلسه سؤال دارم."),
        cls="section bg-fade-down")
    + section("city-help", head(
        "راه‌ها در لس‌آنجلس",
        "اگر بیمه داری، و اگر نداری",
        "راهی که در لس‌آنجلس پیش رویت است به وضع بیمه‌ات بستگی دارد. ما یکی از این راه‌ها هستیم، نه جایگزین بقیه.")
        + cards([
            card("Medi-Cal یا بدون بیمه: خط شبانه‌روزی شهرستان", [
                f"خط کمک اداره‌ی سلامت روان شهرستان لس‌آنجلس ۲۴ ساعته است و برای غربالگری، ارجاع و کمک در بحران جواب می‌دهد: {num('(800) 854-7771')}. "
                "چون فارسی جزو زبان‌های آستانه‌ی این اداره است، برای تماس می‌توانی مترجم فارسی بخواهی."],
                icon="i-phone", sources=[(LA_HELP, "LACDMH، خط کمک"), (LA_LANG, "LACDMH")]),
            card("بیمه‌ی کارفرما", [
                "اول فهرست درمانگرهای in-network بیمه‌ات را ببین. درمانگر فارسی‌زبان با مجوز کالیفرنیا در لس‌آنجلس پیدا می‌شود، هرچند وقت خالی‌شان محدود است. "
                "خیلی از کارفرماها هم برنامه‌ی EAP دارند که چند جلسه‌ی رایگان می‌دهد؛ از منابع انسانی بپرس. "
                '<a href="/blog/therapy-insurance-usa-farsi/">بخوان: بیمه و روانشناس فارسی‌زبان در آمریکا</a>'],
                icon="i-shield-check"),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی آمریکا هزینه‌اش را نمی‌دهد، "
                "ولی هزینه‌ی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در آمریکا کمتر است. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و اگر با درمانگرت جور نشدی، عوضش می‌کنیم."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. اگر خودت یا کسی در خطر فوری است با {num('911')} تماس بگیر. "
                 f"خط ملی بحران و خودکشی آمریکا شبانه‌روزی است؛ به {num('988')} زنگ بزن یا پیامک بده و در تماس تلفنی مترجم فارسی بخواه. "
                 f"خط ۲۴ ساعته‌ی شهرستان لس‌آنجلس هم همیشه جواب می‌دهد: {num('(800) 854-7771')}.")
        + f'    {src([(L988, "988 Lifeline، زبان‌ها"), (LA_HELP, "LACDMH")])}\n'
        + reading("برای خواندن، از همین شهر", [
            ("/blog/community-pressure-los-angeles-iranians/", "چشم و هم‌چشمی در جامعه‌ی ایرانی لس‌آنجلس: وقتی مقایسه خسته‌ات می‌کند"),
            ("/blog/persian-couples-therapy-los-angeles/", "زوج‌درمانی ایرانی در لس‌آنجلس: وقتی خانواده‌ها و حرف مردم وارد رابطه می‌شوند"),
            ("/blog/caring-for-aging-parents-in-the-us/", "مراقبت از پدر و مادر سالمند در آمریکا: وقتی آن‌ها تنها هستند و تو خسته"),
        ])
        + us_others("los-angeles"))
)

PICK = ["meysam-nikdanesh", "mohammadreza-mohseni", "sareh-askari", "mohammad-ghazanfari", "sadaf-mafhoom", "elham-shariati"]

fa = {
    "path": "cities/los-angeles/index.html",
    "description": "روانشناس ایرانی در لس‌آنجلس: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی با درمانگری بیرون از جمع آشناها، بدون ارجاع و در هر ساعتی که راحتی. زوج‌درمانی و جلسه برای پدر و مادر سالمند. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از لس‌آنجلس",
    "tagline": "در لس‌آنجلس همه همدیگر را می‌شناسند؛ درمانگرت لازم نیست یکی از آن‌ها باشد.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع لازم ندارد. اگر نمی‌دانی با کدام درمانگر شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "درمانگرهایی که با این موضوع‌ها کار می‌کنند",
                   "p": "زوج‌درمانگر، روانپزشک برای وقتی که پای دارو وسط است، و درمانگرهایی که با سالمندها، مراقب‌های خسته و رابطه‌های خانوادگی کار می‌کنند. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": PICK},
    "reviews": [1, 2, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از لس‌آنجلس",
    "faqs": [
        {"q": "از لس‌آنجلس چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت لس‌آنجلس هماهنگ می‌کنیم؛ لازم نیست اختلاف ساعت را خودت حساب کنی."},
        {"q": "می‌خواهم برای پدر یا مادرم وقت بگیرم؛ چطور؟",
         "a": "خودت رزرو کن و اگر بخواهی در شروع جلسه‌ی اول کنارشان باش تا تماس تصویری راه بیفتد. جلسه به فارسی است و بعد از آن خودشان با درمانگر ادامه می‌دهند. اگر لازم باشد جلسه‌ی خانوادگی هم می‌گذاریم."},
        {"q": "کسی می‌فهمد که من جلسه دارم؟",
         "a": "نه. هرچه در جلسه گفته می‌شود بین تو و درمانگر می‌ماند، جلسه‌ها ضبط نمی‌شوند و یادداشت‌ها فقط دست درمانگر است. تنها استثنا خطر جدی برای جان خودت یا دیگران است."},
        {"q": "بیمه‌ام هزینه‌ی جلسه را می‌دهد؟",
         "a": "بیمه‌های آمریکا معمولاً هزینه‌ی جلسه با نیک‌مایند را نمی‌دهند. اگر بیمه یا کارفرمایت مدرکی بخواهد، نامه و گواهی جلسه برایت می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "اگر با درمانگرم جور نشدم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر از جلسه ناراضی بودی و بازپرداخت خواستی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از لس‌آنجلس", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، رایگان و بیرون از جمع آشناها",
            "p": "در گفت‌وگوی رایگان اول بگو این روزها چه چیزی سنگین است: برای خودت، برای رابطه‌ات یا برای پدر و مادرت. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده."},
}

# ---------------------------------------------------------------- English
E = "City page Los Angeles (EN)"
en_sections = (
    section("city", head(
        "Los Angeles · California",
        "A Farsi-speaking therapist for LA, from outside the circle",
        "Los Angeles has plenty of Farsi-speaking therapists. The hard part is finding one who isn't a friend of your aunt. "
        "NikMind's therapists work from Tehran and see clients online for 45-minute sessions, in Farsi or, with some therapists, in English, at a time that suits you and with no referral.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("Tehrangeles is real, and so is the fishbowl", [
                f"Pew Research Center counts about {num('230,000')} Iranian Americans in the Los Angeles metro area, roughly three in ten of all Iranians in the US and 1.8% of everyone living there.",
                "Growing up inside a community that size can feel like living in a fishbowl: who you date, what you study, whether your parents approve. "
                "A lot of second-generation Iranians want a therapist who gets the culture without being part of the circle."],
                n=1, lang="en", sources=[(PEW, "Pew Research Center, 2026")]),
            card("When it's your parents who need the help", [
                "Many of the people who arrived around 1979 are now in their seventies. Chapman University's 2026 report, based on Census data, puts about 27% of Iranian Americans at 60 or older.",
                "Depression in an older Iranian parent rarely arrives with the word \"depressed\". It shows up as irritability, broken sleep, or aches no doctor can explain. "
                "A therapist who speaks their Farsi, idioms and all, can reach them in a way an interpreted session can't."],
                n=2, lang="en", sources=[(CHAPMAN, "Chapman University, 2026")]),
        ])
        + clock_block("America/Los_Angeles", "Los Angeles", "en", "en-US"),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Options in LA",
        "Insured, uninsured, or somewhere in between",
        "Which door you knock on in LA depends mostly on your coverage. We are one of the options, not a replacement for the rest.")
        + cards([
            card("LA County's 24/7 Help Line", [
                f"The LA County Department of Mental Health runs a 24/7 line for screening, referrals and crisis support: {num('(800) 854-7771')}. "
                "Farsi is one of the department's 13 threshold languages, so you can ask for Farsi language help, which matters if you are calling for a parent."],
                icon="i-phone", lang="en", sources=[(LA_HELP, "LACDMH: Help Line"), (LA_LANG, "LACDMH: language access")]),
            card("Employer coverage and EAPs", [
                "Check your plan's in-network list first; there are Farsi-speaking therapists licensed in California, though their openings are limited. "
                "Many employers also offer an EAP with a few free sessions. "
                '<a href="/en/blog/therapy-insurance-usa-farsi/">Read: Does insurance cover therapy in the US?</a>'],
                icon="i-shield-check", lang="en"),
            ours_card("Online sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. US insurance won't pay, "
                "but a session usually costs less than an uncovered private session in the US. Dr. Meysam Nikdanesh and Dr. Mohammad Ghazanfari also see clients in English. "
                "The first 20-minute conversation is free."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-heart-handshake", "tone-coral", "Couples, and the families behind them",
                  "When both families have opinions and half the community hears about every fight, many couples never try counselling. Starting with someone outside that world is easier.",
                  f"{E} · couples", "Couples Therapy",
                  read=("/en/blog/persian-couples-therapy-los-angeles/", "Read: Persian couples therapy in LA"), lang="en"),
            topic("i-users", "tone-sand", "Caring for aging parents",
                  "If you're juggling your kids' schedules and your parents' appointments, the exhaustion is real even when it feels like duty. Talk about it before it turns into resentment.",
                  f"{E} · caregivers", "Individual Therapy",
                  read=("/en/blog/caring-for-aging-parents-in-the-us/", "Read: Caring for aging immigrant parents"), lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. If you or someone else is in immediate danger, call {num('911')}. "
                 f"The 988 Suicide & Crisis Lifeline answers 24/7 by call or text, and phone callers can ask for a Farsi interpreter. LA County's Help Line is always open on {num('(800) 854-7771')}.")
        + f'    {src([(L988, "988 Lifeline: languages"), (LA_HELP, "LACDMH")])}\n'
        + reading("More from Los Angeles", [
            ("/en/blog/community-pressure-los-angeles-iranians/", "Pressure in the Persian Community Los Angeles: Comparison, Gossip and Your Peace"),
            ("/en/blog/persian-couples-therapy-los-angeles/", "Persian Couples Therapy Los Angeles: When Family and Gossip Get Into Your Relationship"),
        ], lang="en")
        + us_others("los-angeles", "en"))
)

en = {
    "path": "en/cities/los-angeles/index.html",
    "description": "Farsi-speaking therapist for Iranians in Los Angeles, from outside the community: 45-minute online sessions in Farsi or English, no referral, at a time that suits you. Couples and help for aging parents.",
    "h1_sub": "Online sessions in Farsi, from Los Angeles",
    "tagline": "Everyone in LA knows everyone. Your therapist doesn't have to.",
    "subtitle": "Sessions are by video, last 45 minutes and need no referral. Not sure where to start? The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Therapists for what this page covers",
                   "p": "A couples therapist, a psychiatrist for medication questions, and therapists who work with older adults, tired caregivers and family conflict. The full list of 40+ therapists is on the therapists page.",
                   "pick": PICK},
    "reviews": [1, 2, 4],
    "faq_h2": "Common questions about therapy from Los Angeles",
    "faqs": [
        {"q": "What times can I book from Los Angeles?",
         "a": "Whenever suits you. When you book, we set the session in LA time, so you don't have to work out the time difference yourself."},
        {"q": "Can I book for my mother, who only speaks Farsi?",
         "a": "Yes. You can book for her and join the start of the first video call to help her connect. Sessions are in Farsi, and after that she continues with her therapist on her own. Family sessions are possible too."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. Dr. Meysam Nikdanesh, Dr. Zahra Rezazadeh and Dr. Mohammad Ghazanfari see clients in English. Mention it when you book."},
        {"q": "Will my insurance cover it?",
         "a": "US insurance plans usually won't pay for sessions with NikMind. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "Is it confidential, given how small the community is?",
         "a": "Yes. What you say stays between you and your therapist, sessions are never recorded and notes are kept by your therapist only. The one exception is a serious risk to your life or someone else's."},
    ],
    "cta": {"eb": "From Los Angeles", "h2": "A free 20-minute conversation, outside the circle",
            "p": "Tell us what has been weighing on you, for yourself, your relationship or your parents. We suggest a therapist who has worked with the same thing, at a time that suits you."},
}

PAGES = [fa, en]
