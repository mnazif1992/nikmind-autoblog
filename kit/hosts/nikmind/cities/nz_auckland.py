from ca_common import *

S = "صفحه شهر اوکلند"
fa_sections = (
    section("city", head(
        "اوکلند · نیوزیلند",
        "روانشناس ایرانی در اوکلند: جلسه‌ی عصر، بعد از کار",
        "در نیوزیلند بسیاری از مطب‌های پزشک عمومی (GP) متخصص سلامت روان دارند که جلسه‌ی کوتاه رایگان می‌دهد، معمولاً همان روز، به انگلیسی؛ خط ۱۷۳۷ هم شبانه‌روزی و رایگان است. "
        "برای درمان ادامه‌دار به فارسی، جلسه‌ی آنلاین ۴۵ دقیقه‌ای نیک‌مایند به وقت اوکلند از ۶ یا ۷ عصر شروع می‌شود.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("عصرِ اوکلند، صبحِ تهران", [
                "اوکلند در زمستان خودش (آوریل تا سپتامبر) <b>۸ ساعت و نیم</b> و در تابستان <b>۹ ساعت و نیم</b> از تهران جلوتر است. "
                "ساعت کاری ما، ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران، در اوکلند می‌شود ۶ عصر تا ۷ صبح (در تابستان ۷ عصر تا ۸ صبح).",
                "یعنی برخلاف کانادا و آمریکا، اینجا جلسه‌ی بعد از کار جا دارد: ساعت ۷ عصر اوکلند در زمستان ۱۰:۳۰ صبح تهران است. "
                "ولی همین اختلاف ساعت یک روی دیگر هم دارد: خبرهای ایران معمولاً نیمه‌شب و سحر می‌رسد، وقتی همه خوابند و نمی‌شود به کسی زنگ زد."],
                n=1, extra=clock("Pacific/Auckland", "الان در اوکلند", "الان در تهران", locale="fa-IR")),
            card("بیشتر ایرانی‌های نیوزیلند همین‌جا هستند", [
                "در سرشماری ۲۰۲۳، <b>۳٬۹۸۴ نفر</b> در اوکلند قومیت خود را ایرانی یا پارسی گفته‌اند؛ بیش از دوسوم ایرانی‌های کل نیوزیلند. "
                "سهم متولدان ایران از جمعیت اوکلند (۰٫۲۳٪) بیش از دو برابر ولینگتون است.",
                "با این حال جمع کوچک است و پراکنده در شهری بزرگ و پهن. خیلی‌ها می‌گویند در اوکلند «دوست ایرانی دارند ولی خانواده ندارند»؛ "
                "روزِ بد، کسی نیست که بی‌خبر در بزند."],
                n=2, sources=[(NZ_ETH, "Stats NZ از طریق Figure.NZ، سرشماری ۲۰۲۳"), (NZ_BORN, "Figure.NZ، متولدان ایران")]),
            card("ویزایی که به کارفرما بسته است", [
                "بسیاری از مهاجرهای کاری با ویزای AEWV آمده‌اند. برای عوض کردن کارفرما، شغل یا محل کار با این ویزا، باید درخواست تغییر شرایط یا ویزای تازه داد.",
                "از نگاه درمانگر این یعنی گاهی آدم در کاری که اذیتش می‌کند می‌ماند، چون رفتن هزینه‌ی اقامتی دارد. این حس گیر افتادن، اگر حرفش زده نشود، به خانه و رابطه هم می‌رسد."],
                n=3, sources=[(NZ_AEWV, "Immigration New Zealand، AEWV")]),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-far", head(
        "دورترین نقطه",
        "وقتی تا خانه یک روز کامل راه است",
        "از اوکلند تا تهران پرواز مستقیم نیست و سفر یک روز کامل یا بیشتر طول می‌کشد. برای همین خیلی‌ها سال‌ها خانواده‌شان را نمی‌بینند و دلتنگی شکل خاصی پیدا می‌کند.")
        + topics([
            topic("i-moon", "tone-powder", "خبرهای نیمه‌شب",
                  "گوشی‌ای که ساعت ۳ صبح با خبر ایران روشن می‌شود و آدمی که تا صبح بیدار می‌ماند. اگر این الگو خواب و کارت را گرفته، درباره‌اش حرف بزن.",
                  f"{S} · خبرهای ایران", "روان‌شناسی مهاجرت", read=("/blog/news-anxiety-iran-abroad/", "بخوان: اضطراب اخبار ایران از دور")),
            topic("i-heart", "tone-coral", "دلتنگی‌ای که کهنه نمی‌شود",
                  "برای پدر و مادری که سفر طولانی برایشان سخت است، دیدار گاهی به سال‌ها بعد موکول می‌شود. این دوری، سوگی است که دیده نمی‌شود.",
                  f"{S} · دلتنگی", "درمان فردی", read=("/blog/homesick-in-new-zealand/", "بخوان: دلتنگی بعد از مهاجرت به نیوزیلند")),
            topic("i-baby", "tone-peach", "بچه‌ای که اینجا بزرگ می‌شود",
                  "بچه‌ای که مادربزرگ و پدربزرگ را فقط در تماس تصویری دیده، با فارسی هم فاصله می‌گیرد. درمانگرهای کودک ما با پدر و مادر کار می‌کنند.",
                  f"{S} · کودک", "کودک و نوجوان", read=("/blog/bilingual-children/", "بخوان: کودک دوزبانه")),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "کمک در اوکلند",
        "خدمات رایگان نیوزیلند، و جایگاه جلسه‌ی فارسی",
        None)
        + cards([
            card("متخصص سلامت روان در مطب GP", [
                "برنامه‌ی Access and Choice در مطب‌های پزشک عمومی «Health Improvement Practitioner» گذاشته که جلسه‌های کوتاه رایگان می‌دهد و اغلب همان روزِ ویزیت پزشک. "
                "فهرست خدمات رایگان را در wellbeingsupport.health.nz می‌شود جست‌وجو کرد."],
                icon="i-stethoscope", sources=[(NZ_AC, "Te Whatu Ora"), (NZ_ACCESS, "Mental Health Foundation")]),
            card("خط ۱۷۳۷", [
                f"با تماس یا پیامک به {num('1737')}، شبانه‌روز و رایگان با مشاور آموزش‌دیده حرف می‌زنی."],
                icon="i-phone", sources=[(NZ_1737, "1737")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. ارجاع GP لازم نیست و یارانه‌ی دولتی شامل جلسه نمی‌شود، "
                "ولی هزینه‌ی جلسه معمولاً از جلسه‌ی خصوصی در نیوزیلند کمتر است. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('111')} تماس بگیر. "
                 f"خط {num('1737')} (تماس یا پیامک) و لایف‌لاین ({num('0800 543 354')}) شبانه‌روزی‌اند.")
        + f'    {src([(NZ_LINES, "Mental Health Foundation، خط‌های کمک")])}\n'
        + reading("برای خواندن", [
            ("/blog/homesick-in-new-zealand/", "دلتنگی بعد از مهاجرت به نیوزیلند: وقتی دورترین نقطه از خانه‌ای"),
            ("/blog/online-therapy-session-how-it-works/", "مشاوره آنلاین برای ایرانیان خارج از کشور: جلسه دقیقاً چطور برگزار می‌شود؟"),
            ("/blog/news-anxiety-iran-abroad/", "اضطراب اخبار ایران از دور: باخبر بمان، غرق نشو"),
        ])
        + others("بیشتر", [("/countries/new-zealand/", "روانشناس ایرانی در نیوزیلند"), ("/countries/australia/", "استرالیا"), ("/cities/sydney/", "سیدنی"), ("/cities/", "همه‌ی شهرها و کشورها")]))
)

fa = {
    "path": "cities/auckland/index.html",
    "description": "روانشناس ایرانی در اوکلند: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، عصرها بعد از کار به وقت اوکلند، بدون ارجاع GP. خدمات رایگان نیوزیلند و خط ۱۷۳۷. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، عصرها به وقت اوکلند",
    "tagline": "شبِ اوکلند، صبحِ تهران.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع GP لازم ندارد. اگر نمی‌دانی با کدام درمانگر شروع کنی، گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "شش درمانگر برای این صفحه",
                   "p": "دلتنگی و سوگ از دور، اضطراب خبرها، رابطه و فرزند. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": ["meysam-nikdanesh", "elham-shariati", "zahra-rezazadeh", "mohammadreza-mohseni", "azin-fathi", "fariba-kamali"]},
    "reviews": [1, 3, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از اوکلند",
    "faqs": [
        {"q": "از اوکلند چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران است؛ در اوکلند یعنی ۶ عصر تا ۷ صبح در زمستان نیوزیلند و ۷ عصر تا ۸ صبح در تابستانش. بیشتر مراجعان اوکلند جلسه‌ی عصر بعد از کار می‌گیرند."},
        {"q": "برای جلسه با شما ارجاع GP لازم است؟",
         "a": "نه. جلسه آنلاین است و ارجاع، نوع ویزا یا ثبت‌نام در مطب خاصی نمی‌خواهد."},
        {"q": "بیمه‌ی خصوصی‌ام هزینه را برمی‌گرداند؟",
         "a": "به بیمه‌ات بستگی دارد. اگر نامه یا گواهی جلسه بخواهند برایت می‌نویسیم؛ قبول یا ردش با خود بیمه است."},
        {"q": "برای زوج‌ها هم جلسه دارید؟",
         "a": "بله، زوج‌درمانی آنلاین داریم. شکل جلسه‌ی اول، مشترک یا جدا، را درمانگر با شما تعیین می‌کند."},
        {"q": "اگر با درمانگرم راحت نبودم چه؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر بازپرداخت بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از اوکلند", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، امشب",
            "p": "بگو این روزها چه چیزی سنگین است. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی از عصرِ اوکلند که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "City page Auckland (EN)"
en_sections = (
    section("city", head(
        "Auckland · New Zealand",
        "A Farsi-speaking therapist in Auckland, in the evening after work",
        "Many New Zealand GP practices have a mental health practitioner who offers short free sessions, often the same day and in English, and 1737 is free around the clock. "
        "For ongoing therapy in Farsi, NikMind's 45-minute online sessions start from 6 or 7 pm Auckland time.",
        eyebrow_icon="i-map-pin")
        + cards([
            card("An Auckland evening is a Tehran morning", [
                "Auckland is <b>8.5 hours ahead</b> of Tehran in the New Zealand winter (April to September) and <b>9.5 hours</b> in summer. "
                "Our hours, 9:30 am to 10:30 pm in Tehran, become 6 pm to 7 am in Auckland (7 pm to 8 am in summer).",
                "So unlike Canada or the US, there's room for a session after work: 7 pm in Auckland is 10:30 am in Tehran in winter. "
                "The same gap has a downside: news from Iran tends to land in the middle of the night, when everyone you'd call is asleep."],
                n=1, lang="en", extra=clock("Pacific/Auckland", "Now in Auckland", "Now in Tehran", "en", "en-NZ")),
            card("Most of New Zealand's Iranians live here", [
                "In the 2023 Census, <b>3,984 people</b> in Auckland gave their ethnicity as Iranian or Persian, more than two thirds of all Iranians in New Zealand. "
                "The Iran-born share of Auckland's population (0.23%) is more than double Wellington's.",
                "Still, the community is small and spread across a big, sprawling city. People often say they have Iranian friends here but no family; on a bad day, nobody drops by unannounced."],
                n=2, lang="en", sources=[(NZ_ETH, "Stats NZ via Figure.NZ, 2023 Census"), (NZ_BORN, "Figure.NZ: born in Iran")]),
            card("A visa tied to your employer", [
                "Many work migrants hold an Accredited Employer Work Visa. Changing employer, job or location on it means applying for a job change or a new visa.",
                "Clinically, that sometimes means staying in a job that is wearing you down because leaving carries a residency cost. That feeling of being stuck, left unspoken, spills over into home and relationships."],
                n=3, lang="en", sources=[(NZ_AEWV, "Immigration New Zealand: AEWV")]),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-far", head(
        "The far end of the map",
        "When home is a full day away",
        "There are no direct flights from Auckland to Tehran, and the trip takes a full day or more. Many people go years without seeing family, and homesickness takes a particular shape.")
        + topics([
            topic("i-moon", "tone-powder", "Midnight news",
                  "A phone that lights up at 3 am with news from Iran, and someone who stays awake till morning. If that pattern is costing you sleep and work, talk about it.",
                  f"{E} · news from Iran", "Migration Psychology", read=("/en/blog/news-anxiety-iran-abroad/", "Read: News anxiety in the diaspora"), lang="en"),
            topic("i-heart", "tone-coral", "Homesickness that doesn't fade",
                  "When long flights are hard for ageing parents, visits get pushed back by years. That distance is a grief nobody around you sees.",
                  f"{E} · homesickness", "Individual Therapy", read=("/en/blog/homesick-in-new-zealand/", "Read: Homesick in New Zealand"), lang="en"),
            topic("i-baby", "tone-peach", "Kids growing up here",
                  "A child who has only met their grandparents on video calls can drift from Farsi too. Our child therapists work with parents as well.",
                  f"{E} · children", "Child & Adolescent", read=("/en/blog/bilingual-children/", "Read: Raising bilingual children"), lang="en"),
        ]),
        cls="section bg-fade-down")
    + section("city-help", head(
        "Help in Auckland",
        "New Zealand's free services, and where therapy in Farsi fits",
        None)
        + cards([
            card("A mental health practitioner at your GP", [
                "Through the Access and Choice programme, GP practices have Health Improvement Practitioners who offer short free sessions, often on the same day as your GP visit. "
                "You can search free services at wellbeingsupport.health.nz."],
                icon="i-stethoscope", lang="en", sources=[(NZ_AC, "Te Whatu Ora"), (NZ_ACCESS, "Mental Health Foundation")]),
            card("1737", [
                f"Call or text {num('1737')} any time to talk to a trained counsellor, free."],
                icon="i-phone", lang="en", sources=[(NZ_1737, "1737")]),
            ours_card("Online sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. You don't need a GP referral and public funding doesn't apply, "
                "but a session usually costs less than an uncovered private session in New Zealand. The first 20-minute conversation is free."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('111')}. "
                 f"{num('1737')} (call or text) and Lifeline ({num('0800 543 354')}) are open 24/7.")
        + f'    {src([(NZ_LINES, "Mental Health Foundation: helplines")])}\n'
        + reading("Further reading", [
            ("/en/blog/homesick-in-new-zealand/", "Homesick in New Zealand: Living at the Far End of the Map"),
            ("/en/blog/online-therapy-session-how-it-works/", "Therapy in Farsi Online: How a Session Actually Works"),
            ("/en/blog/news-anxiety-iran-abroad/", "News Anxiety in the Iranian Diaspora"),
        ], lang="en")
        + others("More", [("/en/countries/new-zealand/", "Farsi-speaking therapists in New Zealand"), ("/en/countries/australia/", "Australia"), ("/en/cities/sydney/", "Sydney"), ("/en/cities/", "All cities and countries")]))
)

en = {
    "path": "en/cities/auckland/index.html",
    "description": "Farsi-speaking therapist for Iranians in Auckland: 45-minute online sessions in the evening after work, no GP referral. New Zealand's free services and 1737. First conversation free.",
    "h1_sub": "Online sessions in Farsi, Auckland evenings",
    "tagline": "Night in Auckland, morning in Tehran.",
    "subtitle": "Sessions are by video, last 45 minutes and need no GP referral. If you're not sure which therapist to start with, the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Six therapists for this page",
                   "p": "Grief and homesickness at a distance, news anxiety, relationships and children. The full list of 40+ therapists is on the therapists page.",
                   "pick": ["meysam-nikdanesh", "elham-shariati", "zahra-rezazadeh", "mohammadreza-mohseni", "azin-fathi", "fariba-kamali"]},
    "reviews": [1, 3, 4],
    "faq_h2": "Common questions about therapy from Auckland",
    "faqs": [
        {"q": "What times can I book from Auckland?",
         "a": "Our hours are 9:30 am to 10:30 pm Tehran time: 6 pm to 7 am in the New Zealand winter and 7 pm to 8 am in summer. Most Auckland clients book an evening after work."},
        {"q": "Do I need a GP referral?",
         "a": "No. Sessions are online and don't need a referral, a particular visa or enrolment with a practice."},
        {"q": "Will my private health insurance pay?",
         "a": "That depends on your policy. We can write a letter and session certificates if asked; acceptance is up to the insurer."},
        {"q": "Do you see couples?",
         "a": "Yes, online. Your therapist will agree with you whether the first session is joint or separate."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. Refunds, if you ask for one, are processed within 72 hours."},
    ],
    "cta": {"eb": "From Auckland", "h2": "A 20-minute conversation, tonight",
            "p": "Tell us what's weighing on you. We'll suggest a therapist who has worked with the same issue, at a time in your Auckland evening that suits you."},
}

PAGES = [fa, en]
