from ca_common import *

S = "صفحه شهر ونکوور"
fa_sections = (
    section("city", head(
        "ونکوور · بریتیش کلمبیا",
        "روانشناس ایرانی در ونکوور: صبح‌ها، با فاصله‌ای که دیگر عوض نمی‌شود",
        "در بریتیش کلمبیا هزینه‌ی روانشناس خصوصی را MSP نمی‌دهد و جلسه‌های رایگان استانی بیشتر کوتاه و انگلیسی‌اند. "
        "نیک‌مایند جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی دارد که به وقت ونکوور از صبح زود تا ظهر برگزار می‌شود، بدون ارجاع.",
        eyebrow_icon="i-map-pin")
        + prose([
            "از مارس ۲۰۲۶ بریتیش کلمبیا دیگر ساعتش را عقب و جلو نمی‌کشد و تمام سال روی ساعت تابستانی (UTC-7) مانده است. "
            "ایران هم ساعت را جابه‌جا نمی‌کند، پس ونکوور حالا <b>تمام سال ۱۰ ساعت و نیم</b> از تهران عقب‌تر است. "
            "ساعت کاری ما، ۹:۳۰ صبح تا ۱۰:۳۰ شب تهران، در ونکوور می‌شود ۱۱ شب تا ظهر روز بعد. جلسه‌ی ۷:۳۰ صبح ونکوور، ۶ عصر تهران است."])
        + f'    <div class="reveal" style="margin-top:1rem">{clock("Etc/GMT+7", "الان در ونکوور", "الان در تهران")}</div>\n'
        + f'    {src([(BC_DST, "دولت بریتیش کلمبیا، ساعت دائمی")])}\n'
        + cards([
            card("نورث‌شور، جایی که همسایه هم فارسی حرف می‌زند", [
                "طبق سرشماری ۲۰۲۱، در نورث ونکوور و وست ونکوور ایران در کنار چین و بریتانیا جزو کشورهای اصلی تولد مهاجران است؛ "
                "یعنی در این چند محله، همسایه و همکار و هم‌کلاسی بچه‌ات به احتمال زیاد ایرانی است.",
                "این نزدیکی امنیت می‌دهد، ولی وقتی موضوع حرف‌زدن ازدواجِ لنگان یا افسردگی است، خیلی‌ها دقیقاً به همین دلیل سراغ درمانگر محلی فارسی‌زبان نمی‌روند: "
                "ممکن است او را سر صف نانوایی ببینند. درمانگری در شهر دیگر، این نگرانی را ندارد."],
                n=1, sources=[(NSNEWS, "North Shore News، سرشماری ۲۰۲۱")]),
            card("خداحافظی دوم: وقتی دوستانت به آلبرتا می‌روند", [
                "در سال ۲۰۲۳ حدود <b>۳۷٬۶۵۰ نفر</b> از بریتیش کلمبیا به آلبرتا رفتند و فقط ۲۲٬۴۰۰ نفر از آلبرتا به این استان آمدند. جریان اصلی جابه‌جایی بریتیش کلمبیا، رفت‌وآمد با همین همسایه است.",
                "برای مهاجر، دوستانِ این‌جا جای خانواده را گرفته‌اند. وقتی یکی‌یکی به کلگری و ادمونتون می‌روند، "
                "سوگی تکرار می‌شود که اسم ندارد: نه کسی مرده، نه کسی برگشته ایران، ولی حلقه‌ات کوچک‌تر شده. حرف‌زدن درباره‌اش کمک می‌کند پیش از آنکه به گوشه‌گیری برسد."],
                n=2, sources=[(AB_MIG, "CBC به نقل از Statistics Canada")]),
            card("سه ماه اول، بدون MSP", [
                "تازه‌واردها در بریتیش کلمبیا باید باقیِ ماه ورود و دو ماه بعدش را صبر کنند تا MSP شروع شود. "
                "این همان ماه‌هایی است که اضطراب جاافتادن از همه بیشتر است و پیدا کردن پزشک خانواده هم وقت می‌برد.",
                "جلسه‌ی آنلاین به MSP و ارجاع وابسته نیست؛ از هفته‌ی اول می‌شود شروع کرد."],
                n=3, sources=[(MSP_WAIT, "دولت بریتیش کلمبیا، دوره‌ی انتظار MSP")]),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "کمک در بریتیش کلمبیا",
        "شماره‌ها و راه‌هایی که بهتر است بدانی",
        "این‌ها خدمات استانی است؛ بیشترشان رایگان و انگلیسی‌اند. ما در کنارشان یک راه فارسی هستیم.")
        + cards([
            card("خط ۳۱۰ سلامت روان", [
                f"برای حمایت عاطفی و پیدا کردن خدمات، شبانه‌روز به {num('310-6789')} زنگ بزن؛ کد منطقه لازم ندارد."],
                icon="i-phone", sources=[(BC_LINES, "HelpStartsHere، دولت بریتیش کلمبیا")]),
            card("دانشجوها: Here2Talk", [
                f"هر دانشجوی ثبت‌نام‌شده در دانشگاه یا کالج بریتیش کلمبیا، داخلی یا بین‌المللی، می‌تواند شبانه‌روز و رایگان با مشاور حرف بزند: {num('1-877-857-3397')}. "
                "جلسه تک‌نوبتی است و برای ادامه ارجاع می‌دهند. نیک‌مایند هم برای دانشجوها تخفیف دارد."],
                icon="i-graduation", sources=[(HERE2TALK, "HealthLink BC، Here2Talk")]),
            ours_card("جلسه‌ی آنلاین فارسی با نیک‌مایند", [
                "درمانگرهای ما پروانه‌ی سازمان نظام روانشناسی یا نظام پزشکی ایران را دارند. MSP و بیمه‌ی استانی هزینه را نمی‌دهند، "
                "ولی جلسه معمولاً از جلسه‌ی خصوصی در کانادا کمتر هزینه دارد. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است و درمانگر را اگر لازم شد بی‌هزینه عوض می‌کنیم."],
                f"{S} · راه‌ها"),
        ])
        + topics([
            topic("i-heart-handshake", "tone-coral", "اجاره، پول و دعوای زوج‌ها",
                  "در شهری که بخش بزرگی از درآمد خرج خانه می‌شود، دعوا سر پول معمولاً درباره‌ی پول نیست؛ درباره‌ی ترس از آینده و حس منصفانه نبودن است.",
                  f"{S} · زوج‌ها", "زوج‌درمانی"),
            topic("i-users", "tone-mint", "رفتن یا ماندن",
                  "تصمیم کوچ به آلبرتا یا برگشت به ایران را تنهایی و زیر فشار نگیر. در جلسه می‌شود ترس‌ها و خواسته‌های هر دو نفر را جدا از هم شنید.",
                  f"{S} · تصمیم مهاجرت دوم", "روان‌شناسی مهاجرت",
                  read=("/blog/regret-immigration-canada/", "بخوان: پشیمانی از مهاجرت به کانادا")),
        ])
        + crisis("اگر همین حالا حالت خوب نیست",
                 f"نیک‌مایند خدمات اورژانسی ندارد. در خطر فوری با {num('911')} تماس بگیر. "
                 f"خط بحران بریتیش کلمبیا {num('1-800-784-2433')} و خط ملی {num('988')} (تماس یا پیامک) شبانه‌روزی‌اند. خط محلی بحران ونکوور: {num('604-872-3311')}.")
        + f'    {src([(BC_CRISIS, "Crisis Centre BC"), (CA988, "دولت کانادا، ۹۸۸")])}\n'
        + reading("برای خواندن", [
            ("/blog/farsi-therapist-toronto-vancouver/", "روانشناس ایرانی در تورنتو و ونکوور: حضوری یا آنلاین؟"),
            ("/blog/moving-abroad-alone/", "مهاجرت به تنهایی: بین آزادی و تنهایی"),
            ("/blog/marriage-counseling-iranians-abroad/", "مشاوره ازدواج برای ایرانیان خارج از کشور"),
        ])
        + ca_others("vancouver"),
        cls="section bg-fade-down")
)

fa = {
    "path": "cities/vancouver/index.html",
    "description": "روانشناس ایرانی در ونکوور و نورث‌شور: جلسه‌ی آنلاین ۴۵ دقیقه‌ای به فارسی، صبح‌ها به وقت ونکوور، بدون ارجاع و بدون نیاز به MSP. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "h1_sub": "جلسه‌ی آنلاین به فارسی، صبح‌ها به وقت ونکوور",
    "tagline": "ونکوور حالا تمام سال ده ساعت و نیم با تهران فاصله دارد.",
    "subtitle": "جلسه تصویری و ۴۵ دقیقه‌ای است و نه ارجاع می‌خواهد نه کارت MSP. گفت‌وگوی ۲۰ دقیقه‌ای اول رایگان است.",
    "sections_html": fa_sections,
    "therapists": {"eyebrow": "درمانگرها", "h2": "پنج درمانگر برای این صفحه",
                   "p": "زوج‌درمانی، تنهایی و سوگ دوستی‌ها، و تصمیم‌های بزرگ مهاجرت. همه‌ی بیش از ۴۰ درمانگر در صفحه‌ی درمانگرها هستند.",
                   "pick": ["meysam-nikdanesh", "mohammadreza-mohseni", "aliakbar-askari", "elham-shariati", "nazanin-mirzakhani"]},
    "reviews": [1, 2, 4],
    "faq_h2": "پرسش‌های رایج درباره‌ی جلسه از ونکوور",
    "faqs": [
        {"q": "از ونکوور چه ساعتی می‌توانم جلسه بگیرم؟",
         "a": "از مارس ۲۰۲۶ ونکوور تمام سال ۱۰ ساعت و نیم از تهران عقب‌تر است. ساعت کاری ما در ونکوور از ۱۱ شب تا ظهر روز بعد است؛ بیشتر مراجعان صبح زود جلسه می‌گیرند."},
        {"q": "هنوز کارت MSP ندارم؛ می‌توانم شروع کنم؟",
         "a": "بله. جلسه‌ی آنلاین به MSP، ارجاع یا نوع ویزا بستگی ندارد و از روزهای اول ورود می‌شود شروع کرد."},
        {"q": "بیمه‌ی محل کارم هزینه را برمی‌گرداند؟",
         "a": "به بیمه‌ات بستگی دارد. اگر نامه یا گواهی جلسه بخواهند برایت می‌نویسیم؛ قبول یا رد آن با بیمه است."},
        {"q": "در نورث ونکوور درمانگر فارسی‌زبان هست؛ چرا آنلاین؟",
         "a": "اگر حضوری راحت‌تری، رفتن پیش درمانگر محلی انتخاب خوبی است. بعضی‌ها ترجیح می‌دهند درمانگرشان بیرون از جمع آشنایان باشد یا ساعت صبحِ قبل از کار برایشان مهم است."},
        {"q": "اگر از جلسه راضی نبودم؟",
         "a": "درمانگر را بدون هزینه عوض می‌کنیم و اگر بازپرداخت بخواهی، ظرف ۷۲ ساعت انجام می‌شود."},
    ],
    "cta": {"eb": "از ونکوور", "h2": "یک گفت‌وگوی ۲۰ دقیقه‌ای، پیش از ظهر",
            "p": "بگو این روزها چه چیزی سنگین است: هزینه‌ها، رابطه، رفتن دوست‌ها یا خستگی‌ای که اسم ندارد. درمانگری پیشنهاد می‌شود که با همین کار کرده."},
}

# ---------------------------------------------------------------- English
E = "City page Vancouver (EN)"
en_sections = (
    section("city", head(
        "Vancouver · British Columbia",
        "A Farsi-speaking therapist in Vancouver, on a clock that no longer shifts",
        "In BC, MSP doesn't pay for a private psychologist, and the free provincial options are mostly short and in English. "
        "NikMind offers 45-minute online sessions in Farsi, from early morning to noon Vancouver time, with no referral.",
        eyebrow_icon="i-map-pin")
        + prose([
            "Since March 2026 British Columbia has stayed on daylight time all year (UTC-7). Iran doesn't change its clocks either, so Vancouver is now <b>10.5 hours behind Tehran all year</b>. "
            "Our hours, 9:30 am to 10:30 pm in Tehran, run from 11 pm to noon in Vancouver. A 7:30 am session is 6 pm in Tehran."])
        + f'    <div class="reveal" style="margin-top:1rem">{clock("Etc/GMT+7", "Now in Vancouver", "Now in Tehran", "en", "en-CA")}</div>\n'
        + f'    {src([(BC_DST, "BC Government: permanent daylight time")])}\n'
        + cards([
            card("The North Shore, where Farsi is spoken next door", [
                "In the 2021 Census, Iran sat alongside China and the UK among the top birthplaces of immigrants in North and West Vancouver. In these neighbourhoods your neighbour, your colleague and your kid's classmate may well be Iranian too.",
                "That closeness feels safe. But when the subject is a struggling marriage or depression, some people avoid a local Farsi-speaking therapist for exactly that reason: they might bump into them at the bakery. "
                "A therapist in another city takes that worry away."],
                n=1, lang="en", sources=[(NSNEWS, "North Shore News, 2021 Census")]),
            card("The second goodbye: friends moving to Alberta", [
                "In 2023 about <b>37,650 people</b> moved from BC to Alberta and only 22,400 went the other way. Alberta is where most of the people leaving BC end up.",
                "For immigrants, friends here stand in for family. When they leave for Calgary or Edmonton one by one, there's a loss with no name: nobody died, nobody went back to Iran, but your circle got smaller. "
                "It helps to talk about it before it turns into withdrawal."],
                n=2, lang="en", sources=[(AB_MIG, "CBC, from Statistics Canada")]),
            card("Mixed couples and second-generation clients", [
                "If one of you is Iranian and the other isn't, or you grew up between two cultures, sessions can be in English with a therapist who knows both sides. "
                "Ask for an English-speaking therapist when you book."],
                n=3, lang="en"),
        ]),
        comment="CITY: LOCAL CONTEXT")
    + section("city-help", head(
        "Help in British Columbia",
        "Numbers and routes worth knowing",
        "These are provincial services, most of them free and in English. We sit alongside them as an option in Farsi.")
        + cards([
            card("310Mental Health Support", [
                f"For emotional support and finding services, call {num('310-6789')} any time. No area code needed."],
                icon="i-phone", lang="en", sources=[(BC_LINES, "HelpStartsHere, BC Government")]),
            card("Students: Here2Talk", [
                f"Any student registered at a BC college or university, domestic or international, can talk to a counsellor free, 24/7: {num('1-877-857-3397')}. "
                "Sessions are single-session with referrals onward. NikMind also has a student discount."],
                icon="i-graduation", lang="en", sources=[(HERE2TALK, "HealthLink BC: Here2Talk")]),
            card("New to BC? Mind the MSP wait", [
                "New residents wait out the rest of their arrival month plus two more before MSP starts. Online sessions don't depend on MSP or a referral, so you can start in week one."],
                icon="i-clock", lang="en", sources=[(MSP_WAIT, "BC Government: MSP wait period")]),
            ours_card("Online sessions with NikMind", [
                "Our therapists are licensed by Iran's Psychology and Counselling Organization or Medical Council. MSP won't pay, "
                "but a session usually costs less than an uncovered private session in Canada. The first 20-minute conversation is free, and we'll change your therapist at no cost if needed."],
                f"{E} · options", lang="en"),
        ])
        + topics([
            topic("i-heart-handshake", "tone-coral", "Rent, money and arguments",
                  "In a city where housing swallows so much of your income, fights about money are rarely about money. They're about fear of the future and feeling it isn't fair.",
                  f"{E} · couples", "Couples Therapy", lang="en"),
            topic("i-users", "tone-mint", "Stay, move or go back",
                  "Don't make the call to move to Alberta, or back to Iran, alone and under pressure. In a session both partners' fears and wishes can be heard separately.",
                  f"{E} · second move", "Migration Psychology", read=("/en/blog/regret-immigration-canada/", "Read: Regret moving to Canada?"), lang="en"),
        ])
        + crisis("If you're not safe right now",
                 f"NikMind is not an emergency service. In immediate danger, call {num('911')}. "
                 f"BC's crisis line {num('1-800-784-2433')} and the national {num('988')} (call or text) are open 24/7. Vancouver's local distress line is {num('604-872-3311')}.")
        + f'    {src([(BC_CRISIS, "Crisis Centre BC"), (CA988, "Government of Canada: 988")])}\n'
        + reading("Further reading", [
            ("/en/blog/farsi-therapist-toronto-vancouver/", "Farsi Speaking Therapist in Toronto and Vancouver"),
            ("/en/blog/moving-abroad-alone/", "Moving Abroad Alone: Freedom, Loneliness and Finding Your People"),
            ("/en/blog/marriage-counseling-iranians-abroad/", "Farsi Speaking Marriage Counselor: Online Couples Therapy"),
        ], lang="en")
        + ca_others("vancouver", "en"),
        cls="section bg-fade-down")
)

en = {
    "path": "en/cities/vancouver/index.html",
    "description": "Farsi-speaking therapist for Iranians in Vancouver and the North Shore: 45-minute online sessions in the morning, no referral and no MSP needed. The first 20-minute conversation is free.",
    "h1_sub": "Online sessions in Farsi, Vancouver mornings",
    "tagline": "Vancouver is now 10.5 hours from Tehran, all year.",
    "subtitle": "Sessions are by video, last 45 minutes and need neither a referral nor an MSP card. The first 20-minute conversation is free.",
    "sections_html": en_sections,
    "therapists": {"eyebrow": "Therapists", "h2": "Five therapists for this page",
                   "p": "Couples work, loneliness and lost friendships, and big migration decisions. The full list of 40+ therapists is on the therapists page.",
                   "pick": ["meysam-nikdanesh", "mohammadreza-mohseni", "aliakbar-askari", "elham-shariati", "nazanin-mirzakhani"]},
    "reviews": [1, 2, 4],
    "faq_h2": "Common questions about therapy from Vancouver",
    "faqs": [
        {"q": "What times can I book from Vancouver?",
         "a": "Since March 2026 Vancouver is 10.5 hours behind Tehran all year. Our hours run from 11 pm to noon Vancouver time; most clients book early mornings."},
        {"q": "I don't have MSP yet. Can I start?",
         "a": "Yes. Online sessions don't depend on MSP, a referral or your visa type, so you can start in your first days here."},
        {"q": "Will my extended health benefits cover it?",
         "a": "That depends on your plan. If they ask for a letter or session certificates we'll write them; whether they accept them is up to the insurer."},
        {"q": "Can we have couples sessions in English?",
         "a": "Yes. Some of our therapists work in English, which helps mixed couples. Mention it when you book."},
        {"q": "What if I'm not happy with a session?",
         "a": "We'll change your therapist at no cost, and refunds, if you ask for one, are processed within 72 hours."},
    ],
    "cta": {"eb": "From Vancouver", "h2": "A 20-minute conversation, before noon",
            "p": "Tell us what's heavy right now: costs, your relationship, friends leaving, or a tiredness you can't name. We'll suggest a therapist who has worked with just that."},
}

PAGES = [fa, en]
