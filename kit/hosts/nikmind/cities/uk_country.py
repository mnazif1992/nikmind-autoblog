from eu_common import *

S = "صفحه کشور بریتانیا"


def city_links(lang):
    items = [("/cities/london/", "لندن", "بارنت، فینچلی و زندگی گوش‌به‌زنگ"), ("/cities/manchester/", "منچستر", "شمال غرب و ماه‌های انتظار پناهندگی")] if lang == "fa" else \
            [("/en/cities/london/", "London", "Barnet, Finchley and living on alert"), ("/en/cities/manchester/", "Manchester", "The North West and asylum waiting")]
    a = "".join(f'<a href="{u}"><b>{t}</b>&nbsp;· {d}</a>' for u, t, d in items)
    return f'    <div class="city-others reveal" style="margin-top:1.25rem">{a}</div>\n'


fa_sections = (
    section("city", head(
        "بریتانیا",
        "روانشناس ایرانی در بریتانیا، برای جامعه‌ای که دو برابر شد",
        "از انگلستان، اسکاتلند، ولز یا ایرلند شمالی می‌توانی با روانشناس فارسی‌زبان نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای داشته باشی؛ بدون ارجاع GP و صف NHS، در هر ساعتی که برایت راحت است.",
        eyebrow_icon="i-globe")
        + prose([
            "طبق رصدخانه‌ی مهاجرت دانشگاه آکسفورد، در سرشماری ۲۰۲۱/۲۲ حدود <b>۱۱۴ هزار</b> نفر متولد ایران در بریتانیا زندگی می‌کردند. "
            "در ده سال ۲۰۱۶ تا ۲۰۲۵ هم حدود ۶۳ هزار ایرانی در بریتانیا درخواست پناهندگی دادند؛ بیشتر از هر ملیت دیگری. ۵۸ درصد تصمیم‌های اولیه درباره‌ی ایرانی‌ها در ۲۰۲۵ مثبت بود.",
            "یعنی کنار نسلی که دهه‌ها پیش آمده و خانه و کار و نوه دارد، جمعیت بزرگی هست که هنوز در سال‌های اول است: منتظر جواب، منتظر اجازه‌ی کار، منتظر دیدن خانواده. "
            "این دو گروه گاهی در یک شهر زندگی می‌کنند و از هم کم خبر دارند.",
        ])
        + f'    {src([(MO_IRAN, "Migration Observatory، اسفند ۱۴۰۴")])}\n'
        + city_links("fa"),
        comment="COUNTRY: UK")
    + section("country-rules", head(
        "چیزهایی که برای همه‌ی ایرانی‌های بریتانیا عوض شد",
        "اقامت دائم دیرتر، و یک خط تلفن برای بحران",
        None)
        + cards([
            card("ده سال به جای پنج سال", [
                "دولت بریتانیا اعلام کرده نقطه‌ی شروع برای اقامت دائم (ILR) از پنج سال به ده سال می‌رسد و مسیرهای سریع‌تر و کندتر بسته به شرایط هر نفر خواهد بود. "
                "طبق EIN، از ۶ فروردین ۱۴۰۶ برای ILR مدرک زبان انگلیسی در سطح B2 هم لازم است.",
                "برای کسی که سال‌ها روی «سال پنجم» حساب کرده بود، این خبر فقط اداری نیست. حس می‌کند خط پایان را جابه‌جا کرده‌اند. "
                '<a href="/blog/skilled-worker-visa-stress-uk/">بخوان: استرس ویزای کاری بریتانیا</a>'],
                n=1, sources=[(SETTLE_GOV, "GOV.UK"), (SETTLE_MO, "Migration Observatory"), (SETTLE_B2, "EIN")]),
            card("۱۱۱، گزینه‌ی سلامت روان", [
                f"در انگلستان از شهریور ۱۴۰۳ با گرفتن {num('111')} و انتخاب گزینه‌ی سلامت روان، شبانه‌روز به یک متخصص سلامت روان وصل می‌شوی؛ برای خودت یا کسی که نگرانش هستی."],
                n=2, sources=[(NHS111, "NHS England")]),
            card("Talking Therapies بدون GP", [
                "در انگلستان می‌شود خود را مستقیم به NHS Talking Therapies معرفی کرد. هدف رسمی شروع ظرف شش هفته برای ۷۵ درصد مراجعان است. "
                '<a href="/blog/nhs-therapy-waiting-list/">بخوان: صف انتظار NHS برای روان‌درمانی</a>'],
                n=3, sources=[(NHS_TT_STD, "NHS England")]),
        ])
        + cards([ours_card("جلسه با نیک‌مایند از بریتانیا", [
            "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. NHS هزینه‌ی جلسه را نمی‌دهد، "
            "ولی جلسه معمولاً از جلسه‌ی خصوصی بدون بیمه در بریتانیا کم‌هزینه‌تر است. روانپزشک‌های ما برای GP تو گزارش کتبی انگلیسی می‌نویسند.",
            'برای پرداخت از بریتانیا چند راه داریم؛ <a href="/#faq">روش‌های پرداخت را اینجا ببین</a>.'],
            f"{S} · قواعد")])
        + crisis("اگر در خطری",
                 f"در همه‌ی بریتانیا شماره‌ی اورژانس {num('999')} است. Samaritans با {num('116 123')} رایگان و شبانه‌روز جواب می‌دهد و SHOUT را می‌شود به {num('85258')} پیامک کرد.")
        + f'    {src([(NHS_LINES, "NHS، خطوط کمک")])}\n'
        + reading("درباره‌ی بریتانیا", [
            ("/blog/farsi-therapist-london/", "روانشناس ایرانی در لندن: NHS، بخش خصوصی یا جلسه‌ی آنلاین فارسی؟"),
            ("/blog/skilled-worker-visa-stress-uk/", "استرس ویزای کاری بریتانیا: وقتی اقامتت به یک کارفرما بسته است"),
            ("/blog/nhs-therapy-waiting-list/", "صف انتظار NHS برای روان‌درمانی: تا رسیدن نوبت با خودت چه کنی؟"),
        ])
        + others("کشورهای نزدیک", [("/countries/netherlands/", "هلند"), ("/countries/france/", "فرانسه"), ("/countries/belgium/", "بلژیک"), ("/cities/", "همه‌ی شهرها و کشورها")]),
        cls="section bg-fade-down")
)

PICK_C = ["meysam-nikdanesh", "zahra-rezazadeh", "mohammad-ghazanfari", "mohammadreza-mohseni", "sareh-askari", "atefeh-mohammadi"]

fa = {
    "path": "countries/uk/index.html",
    "description": "روانشناس ایرانی در بریتانیا: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی از هر شهر، بدون ارجاع GP و صف NHS. تغییر اقامت دائم به ده سال، ۱۱۱ گزینه‌ی سلامت روان، و صفحه‌ی لندن و منچستر. گفت‌وگوی اول رایگان.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از هر جای بریتانیا",
    "tagline": "از فینچلی تا گلاسگو، یک زبان.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و نه ارجاع لازم دارد نه بیمه. وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم و گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "چند درمانگر از تیم ما",
                   "p": "روان‌درمانگر، روانشناس بالینی، زوج‌درمانگر، درمانگر کودک و روانپزشک. دکتر نیک‌دانش، دکتر رضازاده و دکتر غضنفری جلسه به انگلیسی هم دارند.",
                   "pick": PICK_C},
    "reviews": [1, 2, 3],
    "faq_h2": "پرسش‌های ایرانی‌های بریتانیا",
    "faqs": [
        {"q": "NHS یا بیمه‌ی خصوصی هزینه‌ی جلسه را می‌دهد؟",
         "a": "معمولاً نه، چون درمانگرهای نیک‌مایند پروانه‌ی ایران را دارند. اگر بیمه یا کارفرما مدرکی بخواهد، نامه و گواهی جلسه می‌نویسیم؛ پذیرفتنش با خود آن‌هاست."},
        {"q": "از بریتانیا چه ساعتی جلسه برگزار می‌شود؟",
         "a": "هر ساعتی که برایت راحت باشد. موقع رزرو، وقت جلسه را با ساعت شهر خودت هماهنگ می‌کنیم."},
        {"q": "هزینه را چطور از بریتانیا پرداخت کنم؟",
         "a": "چند راه داریم: پرداخت ارزی، با ارز دیجیتال یا واریز ریالی از حساب ایران. هنگام رزرو، پشتیبانی راهی را که برایت ساده‌تر است هماهنگ می‌کند."},
        {"q": "روانپزشک شما می‌تواند دارو بنویسد که در داروخانه‌ی بریتانیا بپیچم؟",
         "a": "نسخه‌ی داروخانه‌ی بریتانیا باید از پزشک دارای مجوز در بریتانیا باشد. روانپزشک ما ارزیابی می‌کند و برای GP تو گزارش کتبی انگلیسی می‌نویسد."},
        {"q": "در اسکاتلند یا ولز زندگی می‌کنم؛ فرقی دارد؟",
         "a": "برای جلسه با ما نه. فقط خط‌های کمک محلی فرق دارد؛ Samaritans با ۱۱۶ ۱۲۳ در همه‌ی بریتانیا جواب می‌دهد."},
    ],
    "cta": {"eb": "از بریتانیا", "h2": "از گفت‌وگوی رایگان شروع کن",
            "p": "در ۲۰ دقیقه بگو چه چیزی سنگین است و کجای بریتانیایی؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده است."},
}

# ---------------------------------------------------------------- English
E = "Country page UK (EN)"
en_sections = (
    section("city", head(
        "United Kingdom",
        "Farsi-speaking therapists across the UK",
        "From England, Scotland, Wales or Northern Ireland, you can book 45-minute online sessions with NikMind, in Farsi or English, with no GP referral or NHS wait, at a time that suits you.",
        eyebrow_icon="i-globe")
        + prose([
            "The Migration Observatory at Oxford counts around <b>114,000</b> Iranian-born people in the UK at the 2021/22 Census. Between 2016 and 2025 about 63,000 Iranian citizens applied for asylum here, more than any other nationality, and 58% of initial decisions on Iranian claims in 2025 were positive.",
            "So the British-Iranian community holds two very different stories at once: families settled for decades, and people still in their first uncertain years. Our two city pages follow those stories.",
        ])
        + f'    {src([(MO_IRAN, "Migration Observatory, March 2026")])}\n'
        + city_links("en"),
        comment="COUNTRY: UK")
    + section("country-rules", head(
        "What changed for everyone",
        "A longer road to settlement, and a single crisis number",
        None)
        + cards([
            card("Ten years, not five", [
                "The government has set ten years as the new starting point for indefinite leave to remain, with faster and slower routes depending on circumstances. EIN reports that from 26 March 2027 ILR applicants will need English at B2.",
                "If you'd been counting down to year five, this can feel like the finish line was moved. That's worth talking about."],
                n=1, lang="en", sources=[(SETTLE_GOV, "GOV.UK"), (SETTLE_MO, "Migration Observatory"), (SETTLE_B2, "EIN")]),
            card("111, mental health option", [
                f"Since August 2024, anyone in England can call {num('111')}, choose the mental health option and speak to a mental health professional, 24/7."],
                n=2, lang="en", sources=[(NHS111, "NHS England")]),
            ours_card("Therapy with NikMind from the UK", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council, so the NHS and most insurers won't pay; "
                "a session usually costs less than an uninsured private session in the UK, and our psychiatrists can write an English report for your GP.",
                'There are several ways to pay from the UK; <a href="/en/#faq">see the payment options here</a>.'],
                f"{E} · rules", lang="en"),
        ])
        + crisis("If you're in danger",
                 f"Across the UK, {num('999')} is the emergency number. Samaritans answer free, 24/7, on {num('116 123')}, and you can text SHOUT to {num('85258')}.")
        + f'    {src([(NHS_LINES, "NHS: helplines")])}\n'
        + reading("About the UK", [
            ("/en/blog/skilled-worker-visa-stress-uk/", "Skilled Worker Visa Stress in the UK: When Your Stay Depends on One Employer"),
            ("/en/blog/nhs-therapy-waiting-list/", "NHS Therapy Waiting List: What to Do While You Wait for Your Turn"),
        ], lang="en")
        + others("Nearby countries", [("/en/countries/netherlands/", "Netherlands"), ("/en/countries/france/", "France"), ("/en/countries/belgium/", "Belgium"), ("/en/cities/", "All cities and countries")]),
        cls="section bg-fade-down")
)

en = {
    "path": "en/countries/uk/index.html",
    "description": "Farsi-speaking therapists for Iranians across the UK: 45-minute online sessions in Farsi or English, no GP referral or NHS wait. The move to ten-year settlement, NHS 111 mental health option, and pages for London and Manchester. First conversation free.",
    "h1_sub": "Online sessions in Farsi, from anywhere in the UK",
    "tagline": "From Finchley to Glasgow, one language.",
    "subtitle": "Video sessions of 45 minutes, no referral or insurance needed. We match the time to your city, and the first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "A few of our therapists",
                   "p": "A psychotherapist, clinical psychologists, a couples therapist, a child therapist and a psychiatrist. Dr. Nikdanesh, Dr. Rezazadeh and Dr. Ghazanfari also hold sessions in English.",
                   "pick": PICK_C},
    "reviews": [1, 2, 3],
    "faq_h2": "Questions from Iranians in the UK",
    "faqs": [
        {"q": "Will the NHS or my insurer pay for sessions?",
         "a": "Usually not, because NikMind's therapists are licensed in Iran. If your insurer or employer asks, we can write a letter and session certificates; whether they accept them is up to them."},
        {"q": "What time are sessions from the UK?",
         "a": "Whenever suits you. When you book, we set the session in UK time."},
        {"q": "How do I pay from the UK?",
         "a": "There are several ways: foreign currency, cryptocurrency or a rial transfer from an Iranian account. When you book, our team will arrange whichever is easiest for you."},
        {"q": "Can I have sessions in English?",
         "a": "Yes. " + EN_THERAPISTS},
        {"q": "Can your psychiatrist prescribe medication?",
         "a": "A prescription filled at a UK pharmacy has to come from a UK-registered prescriber. Our psychiatrist can assess you and write an English report for your GP."},
    ],
    "cta": {"eb": "From the UK", "h2": "Start with a free conversation",
            "p": "Tell us in 20 minutes what's weighing on you and where in the UK you are. We'll suggest a therapist who has worked with the same thing."},
}

PAGES = [fa, en]
