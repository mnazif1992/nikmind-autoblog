from ca_common import *

S = "صفحه شهر ادمونتون"
fa_sections = (
    section("city", head(
        "ادمونتون · آلبرتا",
        "روانشناس ایرانی در ادمونتون: برای صبح‌هایی که هنوز تاریک است",
        "در ادمونتون، Access 24/7 درِ ورود رایگان و شبانه‌روزی به خدمات سلامت روان بزرگسالان است و یک مرکز تازه‌واردها هم مشاوره‌ی مخصوص مهاجران دارد؛ هر دو انگلیسی. "
        "نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد که به وقت ادمونتون از نیمه‌شب تا ۱ بعدازظهر برگزار می‌شود.",
        eyebrow_icon="i-map-pin")
        + prose([
            "از نوامبر ۲۰۲۶ آلبرتا ساعتش را دیگر عقب نمی‌کشد. نتیجه در ادمونتون، که شمالی‌ترین شهر بزرگ کاناداست، این است که اواخر دسامبر آفتاب نزدیک <b>۱۰ صبح</b> طلوع می‌کند "
            "و روز حدود هفت ساعت و نیم است. خیلی‌ها در تاریکی سر کار یا کلاس می‌روند.",
            "کم‌شدن نور برای خیلی‌ها فقط یک ناراحتی فصلی نیست؛ خواب و اشتها و انرژی را عوض می‌کند و حس دلتنگی را بیشتر. اگر هر زمستان همین الگو تکرار می‌شود، بهتر است از پاییز درباره‌اش حرف بزنی، نه وسط بهمن."])
        + f'    {src([(AB_SUN, "Daily Hive: طلوع ۱۰ صبح در زمستان آلبرتا"), (AB_TIME, "دولت آلبرتا، ساعت آلبرتا")])}\n'
        + cards([
            card("ساعت جلسه: ۹ ساعت و نیم، تمام سال", [
                "ادمونتون حالا تمام سال ۹ ساعت و نیم از تهران عقب‌تر است. جلسه‌ی ۷ صبح ادمونتون، ۴:۳۰ بعدازظهر تهران است. "
                "کسانی که شب‌کارند یا دیر می‌خوابند، گاهی جلسه‌ی نیمه‌شب را ترجیح می‌دهند که ۹:۳۰ صبح تهران است."],
                n=1, extra=clock("Etc/GMT+6", "الان در ادمونتون", "الان در تهران")),
            card("دانشجوی ارشد و دکترا", [
                "ادمونتون برای خیلی‌ها با پذیرش ارشد یا دکترا شروع می‌شود. سال‌های تحصیلات تکمیلی دور از خانه فشار خاص خودش را دارد: "
                "رابطه با استاد راهنما، بودجه‌ای که به پروژه بسته است، مقاله‌ای که رد می‌شود و حس اینکه همه از تو جلوترند.",
                "این‌ها را در جلسه زیاد می‌شنویم و می‌دانیم که «فقط درس است» نیست؛ کل زندگی‌ات به آن بسته شده. برای دانشجوها تخفیف داریم."],
                n=2),
            card("همسری که همراه آمد", [
                "وقتی یکی برای درس یا کار آمده و دیگری همراهش، معمولاً دومی است که روزهای طولانی و تاریک را در خانه می‌گذراند، دنبال کار است و دوستی ندارد. "
                "گاهی حال بدِ همسر همراه دیده نمی‌شود، چون «او که درگیر درس نیست». جلسه‌ی فردی برای همسر همراه هم به همان اندازه مهم است."],
                n=3),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "کمک در ادمونتون",
        "خدمات محلی، و جایگاه جلسه‌ی فارسی",
        "خدمات عمومی آلبرتا رایگان است و بیشترش انگلیسی. این چند مورد را بهتر است داشته باشی.")
        + cards([
            card("Access 24/7", [
                f"یک شماره برای خدمات سلامت روان و اعتیاد بزرگسالان در منطقه‌ی ادمونتون: {num('780-424-2424')}. "
                "از راهنمایی و ارزیابی تا مداخله در بحران، شبانه‌روزی."],
                icon="i-phone", sources=[(AHS_ACCESS, "Alberta Health Services"), (EDM_CMHA, "CMHA Edmonton")]),
            card("مشاوره برای تازه‌واردها", [
                "مرکز Edmonton Mennonite Centre for Newcomers خدمات درمانی و مشاوره‌ی مخصوص مهاجران دارد. برای پیدا کردن گزینه‌های دیگر مشاوره در محله‌ات، با " + num('211') + " تماس بگیر."],
                icon="i-users", sources=[(EDM_CMHA, "CMHA Edmonton، فهرست منابع")]),
            card("دانشگاه آلبرتا", [
                "دانشجوهای دانشگاه آلبرتا علاوه بر خدمات خود دانشگاه، به خط‌های شبانه‌روزی استان هم دسترسی دارند؛ دانشگاه فهرستشان را در صفحه‌ی «Need Help Now» گذاشته است."],
                icon="i-graduation", sources=[(UALBERTA, "University of Alberta")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما در تهران کار می‌کنند و پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. بیمه‌ی درمانی آلبرتا هزینه را نمی‌دهد، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی در کانادا کمتر هزینه دارد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است."],
                f"{S} · راه‌ها"),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. "
                 f"خط بحران CMHA ادمونتون شبانه‌روزی است: {num('780-482-4357')}. Access 24/7 ({num('780-424-2424')}) و خط ملی {num('988')} هم همیشه جواب می‌دهند.")
        + f'    {src([(EDM_CMHA, "CMHA Edmonton"), (CA988, "دولت کانادا، ۹۸۸")])}\n'
        + reading("برای خواندن", [
            ("/blog/culture-shock-canada/", "شوک فرهنگی در کانادا: از ادب و تعارف تا زمستان طولانی"),
            ("/blog/homesickness-family-after-immigration/", "دلتنگی خانواده بعد از مهاجرت"),
            ("/blog/anxiety-after-immigration/", "اضطراب بعد از مهاجرت: چرا می‌آید و چه کاری از دستت برمی‌آید"),
        ])
        + ca_others("edmonton"),
        cls="section bg-fade-down")
)

fa = {
    "path": "cities/edmonton/index.html",
    "description": "روانشناس ایرانی در ادمونتون: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، از نیمه‌شب تا ظهر به وقت ادمونتون، بدون ارجاع. زمستان تاریک، دانشجوهای تحصیلات تکمیلی و همسر همراه.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، از ادمونتون",
    "tagline": "آفتاب ساعت ده طلوع می‌کند؛ جلسه‌ات می‌تواند زودتر باشد.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و ارجاع پزشک لازم ندارد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "شش درمانگر برای این صفحه",
                   "p": "افت روحیه‌ی زمستانی، فشار تحصیلات تکمیلی و تنهایی. فهرست کامل بیش از ۴۰ درمانگر در صفحه‌ی درمانگرهاست.",
                   "pick": ["meysam-nikdanesh", "sadaf-mafhoom", "yousef-asmari", "zahra-asl-soleimani", "saeedeh-izadi", "nima-khazri"]},
    "reviews": [0, 2, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از ادمونتون",
    "faqs": [
        {"q": "از ادمونتون چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "از نوامبر ۲۰۲۶ ادمونتون تمام سال ۹ ساعت و نیم از تهران عقب‌تر است. ساعت کاری ما به وقت ادمونتون از نیمه‌شب تا ۱ بعدازظهر است."},
        {"q": "دانشجوی دکترا هستم؛ تخفیف دارید؟",
         "a": "بله، برای دانشجوها تخفیف داریم. جزئیاتش را در واتس‌اپ پذیرش بپرس."},
        {"q": "هر زمستان حالم بد می‌شود؛ از کی شروع کنم؟",
         "a": "بهتر است پیش از تاریک‌ترین ماه‌ها شروع کنی. اگر نشانه‌ها شدید است، روانپزشک ما می‌تواند ارزیابی کند و برای پزشک خانواده‌ات گزارش انگلیسی بنویسد."},
        {"q": "بیمه‌ی دانشگاه یا کارفرما هزینه را برمی‌گرداند؟",
         "a": "به بیمه‌ات بستگی دارد. اگر نامه یا گواهی جلسه بخواهند برایت می‌نویسیم؛ قبول یا ردش با بیمه است."},
        {"q": "اگر با درمانگرم جور نشدم؟",
         "a": "درمانگرت را بدون هزینه عوض می‌کنیم. اگر بازپرداخت بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از ادمونتون", "h2": "پیش از تاریک‌ترین ماه‌ها",
            "p": "در گفت‌وگوی رایگان ۲۰ دقیقه‌ای بگو چه چیزی سنگین شده؛ درمانگری پیشنهاد می‌شود که با همان موضوع کار کرده، در ساعتی که با روزِ ادمونتون جور است."},
}

# ---------------------------------------------------------------- English
E = "City page Edmonton (EN)"
en_sections = (
    section("city", head(
        "Edmonton · Alberta",
        "A Farsi-speaking therapist in Edmonton, for mornings that are still dark",
        "In Edmonton, Access 24/7 is the free, round-the-clock front door to adult mental health services, and a newcomer centre offers counselling for immigrants; both work in English. "
        "NikMind's 45-minute online sessions in Farsi run from midnight to 1 pm Edmonton time.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Alberta stopped turning its clocks back in November 2026. In Edmonton, Canada's most northerly big city, that means the sun rises close to <b>10 am</b> in late December "
            "and the day lasts about seven and a half hours. Plenty of people go to work or class in the dark.",
            "Less light isn't just a seasonal grumble for many people; it changes sleep, appetite and energy, and it sharpens homesickness. If the same pattern returns every winter, start talking about it in the autumn, not in February."])
        + f'    {src([(AB_SUN, "Daily Hive: 10 am winter sunrises in Alberta"), (AB_TIME, "Government of Alberta: Alberta Time")])}\n'
        + cards([
            card("9.5 hours from Tehran, all year", [
                "Edmonton is now 9.5 hours behind Tehran all year. A 7 am session in Edmonton is 4:30 pm in Tehran. Night-shift workers and night owls sometimes prefer a midnight session, which is 9:30 am in Tehran."],
                n=1, lang="en", extra=clock("Etc/GMT+6", "Now in Edmonton", "Now in Tehran", "en", "en-CA")),
            card("Graduate students", [
                "For many people, Edmonton starts with a master's or PhD offer. Graduate school far from home has its own pressures: the relationship with your supervisor, funding tied to a project, rejected papers and the sense that everyone else is ahead.",
                "We hear this often, and we know it isn't \"just school\": your whole life hangs on it. Students get a discount."],
                n=2, lang="en"),
            card("The partner who came along", [
                "When one of you came for study or work and the other followed, it's usually the second who spends the long dark days at home, job hunting, without friends. "
                "Their low mood often goes unnoticed because \"they're not the one under pressure\". Individual sessions for the accompanying partner matter just as much."],
                n=3, lang="en"),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in Edmonton",
        "Local services, and where therapy in Farsi fits",
        "Alberta's public services are free and mostly in English. These are worth keeping handy.")
        + cards([
            card("Access 24/7", [
                f"One number for adult mental health and addiction services in the Edmonton area: {num('780-424-2424')}. From navigation and assessment to crisis intervention, around the clock."],
                icon="i-phone", lang="en", sources=[(AHS_ACCESS, "Alberta Health Services"), (EDM_CMHA, "CMHA Edmonton")]),
            card("Counselling for newcomers", [
                f"The Edmonton Mennonite Centre for Newcomers offers therapeutic and counselling services for immigrants. For other counselling options near you, call {num('211')}."],
                icon="i-users", lang="en", sources=[(EDM_CMHA, "CMHA Edmonton resource list")]),
            card("University of Alberta", [
                "Besides campus services, U of A students can use the province's 24/7 lines; the university lists them on its Need Help Now page."],
                icon="i-graduation", lang="en", sources=[(UALBERTA, "University of Alberta")]),
            ours_card("Online sessions with NikMind", [
                "Our therapists work in Tehran and are licensed by Iran's Psychology and Counselling Organization or Medical Council. Alberta Health won't pay, "
                "but a session usually costs less than an uncovered private session in Canada. The first 20-minute conversation is free."],
                f"{E} · options", lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. "
                 f"CMHA Edmonton's distress line is open 24/7 on {num('780-482-4357')}. Access 24/7 ({num('780-424-2424')}) and the national {num('988')} line are always there too.")
        + f'    {src([(EDM_CMHA, "CMHA Edmonton"), (CA988, "Government of Canada: 988")])}\n'
        + reading("Further reading", [
            ("/en/blog/culture-shock-canada/", "Culture Shock in Canada: Politeness, Long Winters and Work Culture"),
            ("/en/blog/homesickness-family-after-immigration/", "How to Deal With Homesickness Abroad"),
            ("/en/blog/anxiety-after-immigration/", "Anxiety After Immigration: Why It Happens and What Helps"),
        ], lang="en")
        + ca_others("edmonton", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/edmonton/index.html",
    "description": "Farsi-speaking therapist for Iranians in Edmonton: 45-minute online sessions from midnight to noon Edmonton time, no referral. Dark winters, graduate students and accompanying partners.",
    "h1_sub": "Online sessions in Farsi, from Edmonton",
    "tagline": "The sun rises at ten. Your session can start earlier.",
    "subtitle": "Sessions are by video, last 45 minutes and need no referral. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Six therapists for this page",
                   "p": "Winter low mood, graduate school pressure and loneliness. The full list of 40+ therapists is on the therapists page.",
                   "pick": ["meysam-nikdanesh", "sadaf-mafhoom", "yousef-asmari", "zahra-asl-soleimani", "saeedeh-izadi", "nima-khazri"]},
    "reviews": [0, 2, 4],
    "faq_h2": "Common questions about therapy from Edmonton",
    "faqs": [
        {"q": "What times can I book from Edmonton?",
         "a": "Since November 2026 Edmonton is 9.5 hours behind Tehran all year. Our hours run from midnight to 1 pm Edmonton time."},
        {"q": "I'm a PhD student. Is there a discount?",
         "a": "Yes, we offer a student discount. Ask on WhatsApp for details."},
        {"q": "I feel low every winter. When should I start?",
         "a": "Ideally before the darkest months. If symptoms are severe, our psychiatrist can assess you and write an English report for your family doctor."},
        {"q": "Will my university or workplace insurance reimburse it?",
         "a": "That depends on your plan. We can write a letter and session certificates if asked; acceptance is up to the insurer."},
        {"q": "What if my therapist isn't the right fit?",
         "a": "We'll change your therapist at no cost. Refunds, if you ask for one, are processed within 72 hours."},
    ],
    "cta": {"eb": "From Edmonton", "h2": "Before the darkest months",
            "p": "Tell us what has got heavier in a free 20-minute conversation. We'll suggest a therapist who has worked with the same thing, at a time that fits your Edmonton day."},
}

PAGES = [fa, en]
