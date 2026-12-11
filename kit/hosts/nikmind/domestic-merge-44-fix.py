# اصلاح ادغام ۴۴ مقاله‌ی nikmindclinic.com (۲۰ آذر ۱۴۰۵)
# ۱) ریدایرکت‌ها از RedirectMatch در .htaccess ریشه (که روی این هاست کار نکرد و صفحه ۴۰۴ داد) به RewriteRule در blog/.htaccess می‌روند،
#    همان شکلی که ریدایرکت‌های قدیمی وردپرس همین سایت کار می‌کنند.
# ۲) کارت مقاله‌های ادغام‌شده از فهرست بلاگ، صفحه‌های دسته و «بیشتر بخوانید» برداشته می‌شود.
# ۳) هر ۴۴ نشانی روی سایت زنده امتحان می‌شود.
# با یوزر meysam روی هاست ایران:  python3 merge-44-fix.py      هیچ فایلی پاک نمی‌شود؛ نسخه‌ی قبلی هر فایل به پشتیبان می‌رود.
import json, os, re, shutil, subprocess, sys, time, urllib.request

SITE = 'https://nikmindclinic.com'
HOME = os.path.expanduser('~')
BK = os.path.join(HOME, 'nikmind-backups', 'merge-44-fix-' + time.strftime('%Y%m%d-%H%M%S'))
RAW = 'https://raw.githubusercontent.com/mnazif1992/nikmind-autoblog/%s/kit/hosts/nikmind/'
OLD_BEGIN, OLD_END = '# BEGIN merged articles (2026-12-11)', '# END merged articles'
NEW_BEGIN, NEW_END = '# BEGIN merged articles (2026-12-11, rewrite)', '# END merged articles (rewrite)'

MERGE = json.loads(r'''{"adhd-in-children": "/blog/iva-2-attention-test/", "bipolar-disorder": "/services/psychiatry/", "coping-with-war-news": "/blog/coping-with-negative-news-in-crisis/", "depression": "/blog/hidden-depression-signs/", "dyslexia": "/blog/learning-disorders/", "eating-disorders-guide": "/services/individual-counseling/", "internet-overuse": "/blog/teen-phone-addiction/", "keys-to-achieving-goals": "/blog/psychology-of-achieving-goals/", "lessons-from-1403": "/blog/achieving-new-year-goals/", "life-skills": "/blog/personal-development-approaches/", "new-year-resolutions-mental-health": "/blog/achieving-new-year-goals/", "psychologist-vs-psychiatrist": "/services/psychiatry/", "schema-therapy": "/blog/therapy-approaches-in-psychology/", "talking-to-children-about-war": "/blog/effects-of-war-on-children-and-teens/", "war-stress-insomnia": "/blog/resilience-and-stress-in-wartime/", "preparing-mentally-for-immigration": "/services/immigration-psychology/", "vaginismus": "/services/sex-therapy/", "konkur-stress": "/blog/exam-stress/", "feeling-empty": "/blog/hidden-depression-signs/", "positive-parenting": "/blog/how-to-say-no-to-your-child/", "insomnia-and-anxiety": "/blog/anxiety-disorders/", "in-person-vs-online-therapy": "/blog/online-psychologist-consultation/", "dealing-with-teenage-lying": "/blog/parenting-teenagers/", "couples-therapy-sessions": "/services/couples-therapy/", "self-harm-in-teens-parents-guide": "/services/teen-counseling/", "health-anxiety": "/blog/anxiety-disorders/", "child-tantrums": "/blog/stubborn-child/", "sibling-rivalry": "/services/child-counseling/", "study-motivation": "/services/academic-counseling/", "midlife-crisis": "/services/individual-counseling/", "marital-boredom": "/blog/emotional-divorce/", "teen-depression": "/services/teen-counseling/", "psychological-erectile-dysfunction": "/services/sex-therapy/", "online-psychiatrist-visit": "/services/psychiatry/", "depression-therapist-west-tehran": "/blog/psychology-clinic-west-tehran/", "homesickness-after-immigration": "/services/immigration-psychology/", "loneliness": "/services/individual-counseling/", "blended-family": "/services/family-counseling/", "choosing-high-school-major": "/services/academic-counseling/", "phobias": "/blog/anxiety-disorders/", "tics-in-children": "/services/child-counseling/", "divorce-counseling": "/blog/life-after-divorce/", "mmpi-test": "/blog/psychological-tests/", "shy-teenager": "/blog/social-anxiety/"}''')
TITLES = json.loads(r'''{"adhd-in-children": "همه چیز درباره‌ی بیش فعالی کودکان", "bipolar-disorder": "همه چیز در مورد اختلال دو قطبی", "coping-with-war-news": "مواجه با اخبار در زمان جنگ", "depression": "همه چیز در مورد اختلال افسردگی", "dyslexia": "اختلال یادگیری خواندن (اختلال دیسلکسیا)", "eating-disorders-guide": "بررسی جامع اختلال خوردن", "internet-overuse": "پرسه‌ زنی در اینترنت و راه‌های مدیریت آن", "keys-to-achieving-goals": "کلیدهای دستیابی به اهداف", "lessons-from-1403": "از تغییرات تا رشد: درس‌های ارزشمند سال 1403", "life-skills": "مهارت‌های زندگی", "new-year-resolutions-mental-health": "تصمیمات سال نو و تاثیر آن‌ها بر بهبود سلامت روان", "psychologist-vs-psychiatrist": "تفاوت روانشناس و روانپزشک چیست؟", "schema-therapy": "طرحواره درمانی چیست؟", "talking-to-children-about-war": "چگونه با فرزندان خود در مورد جنگ صحبت کنیم؟", "war-stress-insomnia": "بی‌خوابی ناشی از استرس جنگ", "preparing-mentally-for-immigration": "آمادگی روانی برای مهاجرت؛ اضطراب قبل از رفتن، تصمیم‌گیری و آماده کردن خانواده", "vaginismus": "واژینیسموس؛ نقش اضطراب، نشانه‌ها و درمان با همکاری سکس‌تراپیست و پزشک", "konkur-stress": "استرس کنکور؛ برنامه‌ی خواب و مطالعه، نقش خانواده و مشاوره‌ی تحصیلی", "feeling-empty": "احساس پوچی؛ از کجا می‌آید، کی نشانه‌ی افسردگی است و چه کمکی می‌کند", "positive-parenting": "فرزندپروری مثبت؛ تربیت بدون تنبیه و تحقیر، با قانون و محبت", "insomnia-and-anxiety": "بی‌خوابی و اضطراب؛ چرا به هم گره می‌خورند و چطور این چرخه را بشکنیم", "in-person-vs-online-therapy": "مشاوره حضوری یا آنلاین؛ کدام برای شما و مشکلتان مناسب‌تر است؟", "dealing-with-teenage-lying": "دروغ گفتن نوجوان؛ چرا دروغ می‌گوید، واکنش درست والدین و برگرداندن اعتماد", "couples-therapy-sessions": "زوج درمانی چند جلسه است؟ مراحل درمان و اگر همسرتان نیاید چه کنید", "self-harm-in-teens-parents-guide": "خودآزاری نوجوانان؛ راهنمای والدین برای شناختن نشانه‌ها و واکنش درست", "health-anxiety": "وسواس بیماری؛ ترس دائمی از بیمار بودن و راه بیرون آمدن از آن", "child-tantrums": "بهانه‌گیری کودک؛ چرا قشقرق راه می‌اندازد و والدین در لحظه چه کنند", "sibling-rivalry": "حسادت بین خواهر و برادر؛ ریشه‌ها، اشتباه مقایسه و رفتار درست بعد از تولد فرزند دوم", "study-motivation": "بی‌انگیزگی در درس خواندن؛ فرقش با تنبلی و افسردگی و قدم‌های برگشتن به مطالعه", "midlife-crisis": "بحران میانسالی؛ نشانه‌ها در زن و مرد و استفاده از آن برای بازنگری زندگی", "marital-boredom": "دلزدگی زناشویی؛ از کجا شروع می‌شود، فرقش با طلاق عاطفی و راه برگشت صمیمیت", "teen-depression": "افسردگی نوجوان؛ نشانه‌هایی که با بدخلقی اشتباه می‌شود، کی نگران شویم و چطور حرف بزنیم", "psychological-erectile-dysfunction": "ناتوانی جنسی روانی؛ نقش اضطراب عملکرد، نشانه‌ها و مسیر درمان", "online-psychiatrist-visit": "ویزیت آنلاین روانپزشک؛ چطور انجام می‌شود، برای چه کسانی مناسب است و کی باید حضوری رفت", "depression-therapist-west-tehran": "روانشناس افسردگی در غرب تهران؛ کی برویم، سراغ چه کسی و جلسه‌ی اول چطور است", "homesickness-after-immigration": "دلتنگی بعد از مهاجرت؛ کی طبیعی است، کی نشانه‌ی افسردگی و چطور با آن کنار بیاییم", "loneliness": "احساس تنهایی؛ فرقش با تنها بودن، اثرش بر سلامت روان و قدم‌های کوچک برای ارتباط", "blended-family": "ازدواج مجدد و فرزندان؛ آماده کردن بچه‌ها، نقش ناپدری و نامادری و چالش‌های خانواده‌ی تازه", "choosing-high-school-major": "انتخاب رشته دبیرستان؛ علاقه، استعداد، تست‌ها و جای خانواده در تصمیم", "phobias": "انواع فوبیا؛ ترس از ارتفاع، آسانسور و پرواز و درمان با مواجهه‌ی تدریجی", "tics-in-children": "تیک عصبی کودکان؛ کی گذراست، نقش استرس و واکنش درست والدین", "divorce-counseling": "مشاوره طلاق؛ تصمیم آگاهانه، کم کردن آسیب به بچه‌ها و جدایی کم‌تنش", "mmpi-test": "تست MMPI؛ چه چیزی را می‌سنجد، چه کسی باید تفسیرش کند و چرا نسخه‌ی آنلاین کافی نیست", "shy-teenager": "خجالتی بودن نوجوان؛ فرقش با اضطراب اجتماعی و کمک بدون فشار و برچسب"}''')

def find_pub():
    for p in (os.path.join(HOME, 'domains', 'nikmindclinic.com', 'public_html'), '/home/nikda2/domains/nikmindclinic.com/public_html'):
        if os.path.isfile(os.path.join(p, 'index.html')) and os.path.isdir(os.path.join(p, 'blog')):
            return os.path.realpath(p)

def read(p): return open(p, encoding='utf-8', errors='surrogateescape').read()

def save(pub, p, text):
    dst = os.path.join(BK, 'files', os.path.relpath(p, pub))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(p, dst)
    st = os.stat(p); tmp = p + '.nmtmp'
    open(tmp, 'w', encoding='utf-8', errors='surrogateescape').write(text)
    os.chmod(tmp, st.st_mode); os.replace(tmp, p)

def norm(t):
    t = re.sub(r'<[^>]+>', ' ', t)
    t = t.replace('ي', 'ی').replace('ك', 'ک')
    return re.sub(r'[\s‌‏‎:؛،,.\-–—؟?!«»"()]+', '', t)

NT = {s: norm(t) for s, t in TITLES.items()}

def is_merged_card(inner):
    """کارت = لینکی که عکس یا تیتر دارد. ادغامی است اگر تیترش یکی از ۴۴ عنوان باشد یا عکسش به نام یکی از آن‌ها باشد"""
    if not re.search(r'<img\b|<h[2-4]\b', inner): return None
    for m in re.finditer(r'<img\b[^>]*\bsrc="([^"]+)"', inner):
        for s in MERGE:
            if re.search(r'/%s(?:-card|-cover)?\.(?:webp|jpe?g|png)(?:\?|$)' % re.escape(s), m.group(1)): return s
    h = re.search(r'<h[2-4][^>]*>(.*?)</h[2-4]>', inner, re.S)
    if h:
        ht = norm(h.group(1))
        if len(ht) >= 8:
            for s, t in NT.items():
                if ht == t: return s                                      # فقط عنوان کاملاً یکسان، تا کارت مقاله‌ی هم‌نام دیگری برداشته نشود
    return None

CARD = re.compile(r'<a\b(?=[^>]*\bclass=")[^>]*>(?:(?!</?a\b).){0,3000}?</a>\s*', re.S)
LI = re.compile(r'<(li|article|div)\b(?=[^>]*\bclass="[^"]*(?:card|post|item|related)[^"]*")[^>]*>\s*(<a\b[^>]*>(?:(?!</?a\b).){0,3000}?</a>)\s*</\1>\s*', re.S)

def strip_cards(h):
    n = 0; hit = []
    def drop(m):
        nonlocal n
        s = is_merged_card(m.group(2) if m.re is LI else m.group(0))
        if not s: return m.group(0)
        n += 1; hit.append(s); return ''
    h = LI.sub(drop, h)
    h = CARD.sub(drop, h)
    return h, n, hit

def status(path):
    r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-m', '20', '-w', '%{http_code} %{redirect_url}', SITE + path], capture_output=True, text=True)
    return r.stdout.strip() or 'curl خطا'

def main():
    pub = find_pub()
    if not pub: print('پوشه‌ی سایت پیدا نشد؛ به هیچ فایلی دست نزدم.'); return False
    print('سایت:', pub)
    root_f, blog_f = os.path.join(pub, '.htaccess'), os.path.join(pub, 'blog', '.htaccess')
    root = read(root_f) if os.path.isfile(root_f) else ''
    blog = read(blog_f) if os.path.isfile(blog_f) else ''
    bad = []
    if NEW_BEGIN in blog or NEW_BEGIN in root: bad.append('اصلاح قبلاً اجرا شده')
    a, b = root.find(OLD_BEGIN), root.find(OLD_END)
    if a < 0 or b < a: bad.append('بلاک RedirectMatch قبلی در .htaccess ریشه پیدا نشد')
    eng = lambda t: re.search(r'^[ \t]*RewriteEngine[ \t]+On[ \t]*$', t, re.M | re.I)
    if eng(blog): tgt, ttext, prefix = blog_f, blog, ''               # همان‌جا که ریدایرکت‌های قدیمی این سایت هست
    elif eng(root): tgt, ttext, prefix = root_f, None, 'blog/'
    else: tgt = None; bad.append('در .htaccess خط RewriteEngine On پیدا نشد')
    for s, d in MERGE.items():
        if not os.path.isfile(os.path.join(pub, d.strip('/'), 'index.html')): bad.append('صفحه‌ی مقصد نیست: ' + d)
        if os.path.isdir(os.path.join(pub, 'blog', s)): bad.append('پوشه‌ی مقاله هنوز سر جایش است: /blog/%s/' % s)
    if bad:
        print('متوقف شد، هیچ فایلی عوض نشد:\n- ' + '\n- '.join(bad)); return False

    os.makedirs(BK, exist_ok=True)
    print('پشتیبان:', BK)
    # ۱) ریدایرکت‌ها
    root2 = (root[:a] + root[b + len(OLD_END):]).replace('\n\n\n', '\n\n').lstrip('\n')
    save(pub, root_f, root2)
    if ttext is None: ttext = root2
    m = eng(ttext)
    rules = [NEW_BEGIN] + ['RewriteRule ^%s%s/?$ %s [R=301,L]' % (prefix, s, d) for s, d in MERGE.items()] + [NEW_END]
    save(pub, tgt, ttext[:m.end()] + '\n' + '\n'.join(rules) + ttext[m.end():])
    print('ریدایرکت: بلاک RedirectMatch از .htaccess ریشه برداشته شد و %d RewriteRule در %s، درست بعد از RewriteEngine On، نشست' % (len(MERGE), os.path.relpath(tgt, pub)))
    # ۲) کارت‌ها
    files = cards = 0; per = {}
    skip = {'_data', 'wp-content', 'wp-includes', 'wp-admin', '_update', 'assets', 'node_modules'}
    for d, dirs, fs in os.walk(pub):
        dirs[:] = [x for x in dirs if x not in skip and not x.startswith('.')]
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(d, f); h = read(p)
            h2, n, hit = strip_cards(h)
            if n:
                save(pub, p, h2); files += 1; cards += n
                for s in hit: per[s] = per.get(s, 0) + 1
    print('کارت برداشته‌شده: %d در %d صفحه' % (cards, files))
    none = [s for s in MERGE if s not in per]
    if none: print('مقاله‌هایی که هیچ کارتی ازشان پیدا نشد: ' + '، '.join(none))
    # ۳) امتحان روی سایت زنده
    print('\nامتحان روی سایت زنده:')
    ok = 0
    for s, d in MERGE.items():
        r = status('/blog/%s/' % s)
        good = r.startswith('301') and r.endswith(d)
        ok += good
        if not good: print('  /blog/%s/ → %s (باید ۳۰۱ به %s باشد)' % (s, r, d))
    print('ریدایرکت درست: %d از %d' % (ok, len(MERGE)))
    for u in ('/blog/', '/'):
        print('  %s → %s' % (u, status(u)))
    print('\nتمام شد.')
    return True

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
