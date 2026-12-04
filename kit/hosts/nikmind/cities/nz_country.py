from ca_common import *

S = "صفحه کشور نیوزیلند"


def city_nums(lang):
    if lang == "fa":
        txt = "اوکلند <b>۳٬۹۸۴</b> نفر، کرایست‌چرچ ۳۵۱، شهر ولینگتون ۳۰۳ و همیلتون ۱۹۲ نفر."
        link = '<a href="/cities/auckland/"><b>اوکلند</b>&nbsp;· صفحه‌ی شهر</a>'
    else:
        txt = "Auckland <b>3,984</b>, Christchurch 351, Wellington city 303 and Hamilton 192."
        link = '<a href="/en/cities/auckland/"><b>Auckland</b>&nbsp;· city page</a>'
    return prose([txt]) + f'    <div class="city-others reveal" style="margin-top:1rem">{link}</div>\n'


fa_sections = (
    section("city", head(
        "نیوزیلند",
        "روانشناس ایرانی در نیوزیلند: کمک رایگان کوتاه، یا درمان ادامه‌دار به فارسی",
        "در نیوزیلند جلسه‌های کوتاه رایگان سلامت روان در بسیاری از مطب‌های پزشک عمومی هست و خط ۱۷۳۷ شبانه‌روز جواب می‌دهد؛ هر دو انگلیسی. "
        "نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد که به وقت نیوزیلند عصرها، بعد از کار، برگزار می‌شود.",
        eyebrow_icon="i-globe")
        + prose(["در سرشماری ۲۰۲۳، این تعداد در شهرهای اصلی قومیت خود را ایرانی یا پارسی گفته‌اند. بیشتر ایرانی‌های نیوزیلند در اوکلندند و برای اوکلند صفحه‌ی جدا داریم."])
        + city_nums("fa")
        + f'    {src([(NZ_ETH, "Stats NZ از طریق Figure.NZ، سرشماری ۲۰۲۳")])}\n',
        comment="COUNTRY: NEW ZEALAND")
    + section("country-rules", head(
        "در همه‌ی نیوزیلند", "آنچه در هر شهری یکی است", None)
        + cards([
            card("Access and Choice در مطب GP", [
                "در بسیاری از مطب‌ها متخصص سلامت روان (Health Improvement Practitioner)، مربی سلامت و همیار هست و جلسه‌ی کوتاهشان رایگان است. "
                "فهرست خدمات رایگان در wellbeingsupport.health.nz است."],
                n=1, sources=[(NZ_AC, "Te Whatu Ora"), (NZ_ACCESS, "Mental Health Foundation")]),
            card("خط ۱۷۳۷", [
                f"تماس یا پیامک به {num('1737')}، شبانه‌روز و رایگان، با مشاور آموزش‌دیده یا همیاری که خودش تجربه‌ی مشابه داشته."],
                n=2, sources=[(NZ_1737, "1737")]),
            card("اختلاف ساعت با تهران", [
                "نیوزیلند در زمستان خودش (آوریل تا سپتامبر) ۸ ساعت و نیم و در تابستان ۹ ساعت و نیم از تهران جلوتر است. "
                "ساعت کاری ما در نیوزیلند از ۶ یا ۷ عصر تا صبح روز بعد است؛ جلسه‌ی بعد از کار راحت جا می‌شود."],
                n=3, extra=clock("Pacific/Auckland", "الان در نیوزیلند", "الان در تهران")),
            ours_card("جلسه با نیک‌مایند از نیوزیلند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. ارجاع GP لازم نیست و یارانه‌ی دولتی شامل جلسه نمی‌شود، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی در نیوزیلند کمتر هزینه دارد. اگر بیمه‌ات نامه یا گواهی جلسه بخواهد، می‌نویسیم.",
                'برای پرداخت از نیوزیلند چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
                f"{S} · قاعده‌ها"),
        ])
        + crisis("اگر در خطری",
                 f"در نیوزیلند {num('111')} شماره‌ی اورژانس است. خط {num('1737')} و لایف‌لاین ({num('0800 543 354')}) شبانه‌روزی‌اند.")
        + f'    {src([(NZ_LINES, "Mental Health Foundation")])}\n'
        + reading("درباره‌ی نیوزیلند", [
            ("/blog/homesick-in-new-zealand/", "دلتنگی بعد از مهاجرت به نیوزیلند: وقتی دورترین نقطه از خانه‌ای"),
            ("/blog/online-therapy-session-how-it-works/", "جلسه‌ی آنلاین دقیقاً چطور برگزار می‌شود؟"),
        ])
        + others("کشورهای دیگر", [("/countries/australia/", "استرالیا"), ("/countries/canada/", "کانادا"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

fa = {
    "path": "countries/new-zealand/index.html",
    "description": "روانشناس ایرانی در نیوزیلند: خدمات رایگان Access and Choice و خط ۱۷۳۷، و جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی با نیک‌مایند، عصرها به وقت نیوزیلند. صفحه‌ی اوکلند.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای نیوزیلند",
    "tagline": "دورترین کشور از ایران، با جلسه‌ای که سر شب شروع می‌شود.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع GP لازم ندارد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روانشناس بالینی، درمانگر تحلیلی و درمانگری که با زوج‌ها کار می‌کند. همه‌ی بیش از ۴۰ درمانگر در صفحه‌ی درمانگرها هستند.",
                   "pick": ["meysam-nikdanesh", "negin-milani", "hani-rahimi", "farimah-zare", "mohammadhossein-farvardin"]},
    "reviews": [1, 2, 3],
    "faq_h2": "پرسش‌های ایرانی‌های نیوزیلند",
    "faqs": [
        {"q": "از نیوزیلند چه ساعتی جلسه برگزار می‌شود؟",
         "a": "ساعت کاری ما ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران است؛ در نیوزیلند یعنی از ۶ عصر (در تابستان نیوزیلند ۷ عصر) تا صبح روز بعد."},
        {"q": "هزینه را چطور از نیوزیلند پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت دلاری، یورویی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "در ولینگتون یا کرایست‌چرچ هستم؛ می‌توانم جلسه بگیرم؟",
         "a": "بله، از هر شهری. جلسه آنلاین است و ساعت نیوزیلند در همه‌ی کشور یکی است."},
        {"q": "برای دانشجوها تخفیف دارید؟",
         "a": "بله. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "اگر از جلسه راضی نبودم؟",
         "a": "درمانگر را بدون هزینه عوض می‌کنیم و بازپرداخت، اگر بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از نیوزیلند", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است. درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی از عصرِ نیوزیلند که برایت راحت است."},
}

# ---------------------------------------------------------------- English
E = "Country page New Zealand (EN)"
en_sections = (
    section("city", head(
        "New Zealand",
        "Farsi-speaking therapists in New Zealand: short free help, or ongoing therapy in Farsi",
        "In New Zealand many GP practices offer short free mental health sessions, and 1737 answers around the clock; both are in English. "
        "NikMind's 45-minute online sessions in Farsi take place in the New Zealand evening, after work.",
        eyebrow_icon="i-globe")
        + prose(["In the 2023 Census, these numbers of people in the main cities gave their ethnicity as Iranian or Persian. Most of New Zealand's Iranians live in Auckland, which has its own page."])
        + city_nums("en")
        + f'    {src([(NZ_ETH, "Stats NZ via Figure.NZ, 2023 Census")])}\n',
        comment="COUNTRY: NEW ZEALAND")
    + section("country-rules", head(
        "Across New Zealand", "What's the same wherever you live", None)
        + cards([
            card("Access and Choice at your GP", [
                "Many practices have a Health Improvement Practitioner, a health coach and a support worker whose short sessions are free. Search free services at wellbeingsupport.health.nz."],
                n=1, lang="en", sources=[(NZ_AC, "Te Whatu Ora"), (NZ_ACCESS, "Mental Health Foundation")]),
            card("1737", [
                f"Call or text {num('1737')} any time, free, to reach a trained counsellor or a peer supporter with lived experience."],
                n=2, lang="en", sources=[(NZ_1737, "1737")]),
            card("The gap with Tehran", [
                "New Zealand is 8.5 hours ahead of Tehran in its winter (April to September) and 9.5 hours in summer. "
                "Our hours run from 6 or 7 pm New Zealand time until the next morning, so an after-work session fits easily."],
                n=3, lang="en", extra=clock("Pacific/Auckland", "Now in New Zealand", "Now in Tehran", "en", "en-NZ")),
            ours_card("Therapy with NikMind from New Zealand", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. No GP referral is needed and public funding doesn't apply, "
                "but a session usually costs less than an uncovered private session in New Zealand. If your insurer asks for a letter or session certificates, we'll write them.",
                'There are several ways to pay from New Zealand; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"In New Zealand the emergency number is {num('111')}. {num('1737')} and Lifeline ({num('0800 543 354')}) are open 24/7.")
        + f'    {src([(NZ_LINES, "Mental Health Foundation")])}\n'
        + reading("About New Zealand", [
            ("/en/blog/homesick-in-new-zealand/", "Homesick in New Zealand: Living at the Far End of the Map"),
            ("/en/blog/online-therapy-session-how-it-works/", "Therapy in Farsi Online: How a Session Actually Works"),
        ], lang="en")
        + others("Other countries", [("/en/countries/australia/", "Australia"), ("/en/countries/canada/", "Canada"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/new-zealand/index.html",
    "description": "Farsi-speaking therapists for Iranians in New Zealand: free Access and Choice services and 1737, plus 45-minute online sessions with NikMind in the New Zealand evening. Auckland page.",
    "h1_sub": "Online sessions in Farsi, from anywhere in New Zealand",
    "tagline": "The furthest country from Iran, with sessions that start in the evening.",
    "subtitle": "Sessions are by video, last 45 minutes and need no GP referral. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "Clinical psychologists, an analytic therapist and a therapist who works with couples. The full list of 40+ therapists is on the therapists page.",
                   "pick": ["meysam-nikdanesh", "negin-milani", "hani-rahimi", "farimah-zare", "mohammadhossein-farvardin"]},
    "reviews": [1, 2, 3],
    "faq_h2": "Questions from Iranians in New Zealand",
    "faqs": [
        {"q": "What time are sessions from New Zealand?",
         "a": "Our hours are 9:30 am to 10:30 pm Tehran time: from 6 pm (7 pm in the New Zealand summer) until the next morning, New Zealand time."},
        {"q": "How do I pay from New Zealand?",
         "a": "There are several ways: US dollars, euros, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "I'm in Wellington or Christchurch. Can I book?",
         "a": "Yes, from anywhere. Sessions are online and New Zealand has a single time zone."},
        {"q": "Do you have a student discount?",
         "a": "Yes. Ask on WhatsApp for details."},
        {"q": "What if I'm not happy with a session?",
         "a": "We'll change your therapist at no cost, and refunds, if you ask for one, are processed within 72 hours."},
    ],
    "cta": {"eb": "From New Zealand", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you. We'll suggest a therapist who has worked with the same thing, at a time in your New Zealand evening that suits you."},
}

PAGES = [fa, en]
