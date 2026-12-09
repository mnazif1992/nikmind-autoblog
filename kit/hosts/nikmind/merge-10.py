import os, re, shutil, sys, time
PUB = '/home/mrnazif/domains/iranian.nikmindclinic.com/public_html'
BK = '/home/meysam/nikmind-backups/merge-10-' + time.strftime('%Y%m%d-%H%M%S')
SITE = 'https://iranian.nikmindclinic.com'
TODAY = time.strftime('%Y-%m-%d')

# مقاله‌ی نیک‌نگار (فارسی و انگلیسی) -> مقصد
BOTH = {
    'farsi-therapist-los-angeles-usa': '/countries/usa/',
    'iranian-psychologist-istanbul': '/cities/istanbul/',
    'iranian-therapist-dubai': '/cities/dubai/',
    'iranian-psychiatrist-germany': '/countries/germany/',
    'marriage-counseling-germany': '/services/couples-therapy/',
    'farsi-speaking-psychiatrist-online': '/services/psychiatry/',
}
# صفحه‌ی وردپرسی قدیمی (فقط فارسی) -> مقصد
FA_ONLY = {
    'online-therapy-canada': '/countries/canada/',
    'online-therapy-netherlands': '/countries/netherlands/',
    'online-therapy-europe': '/',
    'farsi-speaking-psychologist-for-immigrants': '/services/immigration-psychology/',
}
MOVES = {}                                   # نشانی قدیم -> نشانی تازه
for s, d in BOTH.items():
    MOVES['/blog/%s/' % s] = d
    MOVES['/en/blog/%s/' % s] = '/en' + d
for s, d in FA_ONLY.items():
    MOVES['/blog/%s/' % s] = d

# سه بخش تازه‌ی صفحه‌های خدمت: (فایل، تیتری که بخش تازه پیش از آن می‌آید، متن تازه)
ADD = [
 ('services/psychiatry/index.html', '<h2>جلسه‌ها چطور است</h2>',
  '<h2>کی واقعاً به روانپزشک نیاز دارید</h2><p>هر حال بدی دارو نمی‌خواهد. دلتنگی، تنهایی ماه‌های اول یا کلافگی از زبان تازه معمولاً با روان‌درمانی و گذشت زمان سبک‌تر می‌شود. ولی در این موقعیت‌ها بهتر است روانپزشک هم شما را ببیند: چند هفته است تقریباً هر روز غمگین‌اید یا از چیزی لذت نمی‌برید و کار یا درستان لنگ مانده؛ خوابتان جدی به هم ریخته؛ حمله‌های پانیک تکرار می‌شود و به خاطرش جاهایی مثل مترو یا محل کار را کنار گذاشته‌اید؛ برای آرام شدن به الکل یا مواد پناه می‌برید؛ یا در ایران دارو مصرف می‌کردید و درمانتان نباید قطع شود.</p>\n    '),
 ('services/psychiatry/index.html', '<h2>اگر دارو لازم شد</h2>',
  '<h2>قبل از اولین ویزیت چطور آماده شوید</h2><p>چند روز حالتان را یادداشت کنید: از کی شروع شد، چه ساعت‌هایی بدتر است و خواب و اشتهایتان چطور است. فهرست همه‌ی داروها و مکمل‌هایی را که مصرف می‌کنید بنویسید، حتی قرص خواب یا داروی گیاهی. اگر بیماری جسمی دارید یا در خانواده سابقه‌ی مشکل روانی هست، آن را هم بگویید. برای جلسه جای آرام و خصوصی پیدا کنید و سؤال‌هایتان را از قبل بنویسید. همین یادداشت‌ها به کار پزشک محلی‌تان هم می‌آید.</p>\n    '),
 ('en/services/psychiatry/index.html', '<h2>How sessions work</h2>',
  '<h2>When you really need a psychiatrist</h2><p>Not every hard time needs medication. Homesickness, loneliness in the first months or frustration with a new language usually ease with therapy and time. But in these situations it is worth having a psychiatrist see you too: for several weeks you have felt low almost every day, or nothing feels enjoyable, and work or study is suffering; your sleep is seriously disrupted; panic attacks keep coming back and you have started avoiding places like the subway or your workplace; you rely on alcohol or drugs to calm down; or you were on medication in Iran and your treatment should not be interrupted.</p>\n    '),
 ('en/services/psychiatry/index.html', '<h2>If medication is needed</h2>',
  '<h2>How to prepare for your first appointment</h2><p>Keep notes for a few days: when things started, what time of day is worst, and how your sleep and appetite are. List every medication and supplement you take, including sleeping pills and herbal remedies. Mention any physical health condition and any family history of mental health problems. Find a quiet, private place for the session and write your questions down beforehand. The same notes will help your local doctor too.</p>\n    '),
 ('services/couples-therapy/index.html', '<h2>وقتی زوج‌درمانی گزینه‌ی اول نیست</h2>',
  '<h2>اگر همسرتان حاضر به زوج‌درمانی نیست</h2><p>خیلی وقت‌ها یکی از دو نفر آماده‌تر است. نفر دیگر شاید فکر کند زوج‌درمانی یعنی شکست، یا نگران باشد درمانگر طرف همسرش را بگیرد. درباره‌ی همین نگرانی حرف بزنید و اصرار نکنید. پیشنهادش را هم وسط دعوا مطرح نکنید. می‌توانید اول خودتان جلسه‌ی فردی بگیرید؛ گاهی همین که یک نفر واکنش‌هایش را بشناسد و کمی عوض کند، فضای خانه آرام‌تر می‌شود.</p>\n    '),
 ('en/services/couples-therapy/index.html', '<h2>When couples therapy is not the first step</h2>',
  '<h2>If your partner does not want couples therapy</h2><p>Often one of you is more ready than the other. Your partner may think couples therapy means the relationship has failed, or worry that the therapist will take your side. Talk about that worry rather than pushing, and do not bring the idea up in the middle of an argument. You can start with an individual session yourself; sometimes when one person understands their own reactions and changes them a little, things at home calm down.</p>\n    '),
]

HT_BEGIN = '# BEGIN merged articles (2026-12-10)'
HT_RULES = [HT_BEGIN]
for s, d in BOTH.items():
    HT_RULES.append('RedirectMatch 301 ^/(en/)?blog/%s/?$ /$1%s' % (re.escape(s).replace('\\-', '-'), d.lstrip('/')))
for s, d in FA_ONLY.items():
    HT_RULES.append('RedirectMatch 301 ^/blog/%s/?$ %s' % (s, d))
HT_RULES.append('# END merged articles')

def read(p): return open(p, encoding='utf-8', errors='surrogateescape').read()

def save(p, text):
    rel = os.path.relpath(p, PUB)
    dst = os.path.join(BK, 'files', rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(p, dst)
    st = os.stat(p); tmp = p + '.nmtmp'
    open(tmp, 'w', encoding='utf-8', errors='surrogateescape').write(text)
    os.chmod(tmp, st.st_mode); os.chown(tmp, st.st_uid, st.st_gid); os.replace(tmp, p)

CARD = r'<a (?=[^>]*class="(?:post|nn-card)\b)[^>]*href="(?:%s)?%s?"[^>]*>.*?</a>\s*'
def relink(h):
    """کارت‌های مقاله‌های ادغامی را برمی‌دارد و بقیه‌ی لینک‌ها را به مقصد تازه می‌برد"""
    cards = links = 0
    for old, new in MOVES.items():
        if old.rstrip('/') not in h: continue
        h, n = re.subn(CARD % (re.escape(SITE), re.escape(old)), '', h, flags=re.S); cards += n
        h, n = re.subn(r'(href=")(%s)?%s?(["#?])' % (re.escape(SITE), re.escape(old)),
                       lambda m: m.group(1) + (m.group(2) or '') + new + m.group(3), h); links += n
    return h, cards, links

def main():
    bad = []
    # ---------- قدم اول: فقط شمردن. اگر چیزی نخواند، به هیچ فایلی دست نمی‌زنیم ----------
    pages = {}
    for rel, anchor, new in ADD:
        p = os.path.join(PUB, rel)
        if rel not in pages: pages[rel] = read(p) if os.path.isfile(p) else None
        h = pages[rel]
        n = 0 if h is None else h.count(anchor)
        title = re.search(r'<h2>(.*?)</h2>', new).group(1)
        dup = h is not None and ('<h2>%s</h2>' % title) in h
        print('%-40s لنگر: %d بار%s' % (rel, n, ' (بخش تازه از قبل هست)' if dup else ''))
        if n != 1 or dup: bad.append('لنگر ' + rel)
    for old, new in MOVES.items():
        src = os.path.join(PUB, old.strip('/'), 'index.html')
        dst = os.path.join(PUB, new.strip('/'), 'index.html')
        if not os.path.isfile(src): bad.append('صفحه‌ی مبدأ نیست: ' + old)
        if not os.path.isfile(dst): bad.append('صفحه‌ی مقصد نیست: ' + new)
    print('مبدأ و مقصد: %d ریدایرکت' % len(MOVES))
    ht_root, ht_blog = os.path.join(PUB, '.htaccess'), os.path.join(PUB, 'blog', '.htaccess')
    root = read(ht_root); blog = read(ht_blog)
    if HT_BEGIN in root: bad.append('ریدایرکت‌ها قبلاً در .htaccess هست')
    blog_new, fa_rules = blog, 0
    for s, d in FA_ONLY.items():
        blog_new, n = re.subn(r'(/?\$ )/blog/%s/( \[R=301,L\])' % re.escape(s), lambda m: m.group(1) + d + m.group(2), blog_new)
        fa_rules += n
    print('ریدایرکت نشانی فارسی قدیمی که مستقیم می‌شود: %d (انتظار: %d)' % (fa_rules, len(FA_ONLY)))
    if fa_rules != len(FA_ONLY): bad.append('ریدایرکت‌های نشانی فارسی در blog/.htaccess')
    # کیت باید ۶ مقاله را از فهرست و نقشه‌ی سایت بلاگ برداشته باشد (کیت ۱.۴.۳، site/retired.json)
    for rel in ('blog/sitemap-blog.xml', 'en/blog/sitemap-blog.xml', 'blog/index.html', 'en/blog/index.html'):
        t = read(os.path.join(PUB, rel))
        left = [s for s in BOTH if '/blog/%s/' % s in t]
        if left: bad.append('کیت هنوز این‌ها را از %s برنداشته: %s' % (rel, '، '.join(left)))
    if bad:
        print('\nمتوقف شد، هیچ فایلی عوض نشد:\n- ' + '\n- '.join(bad)); return False

    # ---------- قدم دوم: اجرا ----------
    os.makedirs(BK, exist_ok=True)
    print('\nپشتیبان:', BK)
    # ۱) سه بخش تازه در صفحه‌های خدمت
    for rel in pages:
        h = pages[rel]
        for r, anchor, new in ADD:
            if r == rel: h = h.replace(anchor, new + anchor)
        save(os.path.join(PUB, rel), h)
    print('بخش تازه اضافه شد: %d بخش در %d صفحه' % (len(ADD), len(pages)))
    # ۲) پوشه‌ی صفحه‌های ادغامی به پشتیبان می‌رود (پاک نمی‌شود)
    for old in MOVES:
        src = os.path.join(PUB, old.strip('/'))
        dst = os.path.join(BK, 'merged', old.strip('/'))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.move(src, dst)
    print('پوشه به پشتیبان رفت: %d' % len(MOVES))
    # ۳) ریدایرکت‌ها
    save(ht_root, root.rstrip('\n') + '\n\n' + '\n'.join(HT_RULES) + '\n')
    save(ht_blog, blog_new)
    print('ریدایرکت ۳۰۱: %d قاعده برای %d نشانی' % (len(HT_RULES) - 2, len(MOVES)))
    # ۴) لینک‌های داخلی بقیه‌ی صفحه‌ها
    files = cards = links = 0
    skip = {'_data', 'wp-content', 'wp-includes', 'wp-admin', '_update', 'assets'}
    for d, dirs, fs in os.walk(PUB):
        dirs[:] = [x for x in dirs if x not in skip and not x.startswith('.')]
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(d, f)
            h = read(p)
            h2, c, l = relink(h)
            if h2 != h:
                save(p, h2); files += 1; cards += c; links += l
    print('لینک داخلی: %d فایل عوض شد (%d کارت برداشته شد، %d لینک به مقصد تازه رفت)' % (files, cards, links))
    # ۵) نقشه‌ی سایت: تاریخ چهار صفحه‌ی خدمت، و برداشتن نشانی‌های ادغامی اگر جایی مانده
    sm = os.path.join(PUB, 'sitemap.xml')
    if os.path.isfile(sm):
        x = read(sm); x0 = x; touched = gone = 0
        for rel in pages:
            u = SITE + '/' + rel.replace('index.html', '')
            x, n = re.subn(r'(<loc>%s</loc>\s*<lastmod>)[^<]*(</lastmod>)' % re.escape(u), lambda m: m.group(1) + TODAY + m.group(2), x); touched += n
        for old in MOVES:
            x, n = re.subn(r'\s*<url>\s*<loc>%s</loc>.*?</url>' % re.escape(SITE + old), '', x, flags=re.S); gone += n
        if x != x0: save(sm, x)
        print('نقشه‌ی سایت: تاریخ %d صفحه به‌روز شد، %d نشانی برداشته شد' % (touched, gone))
    print('\nتمام شد.')
    return True

if __name__ == '__main__':
    main()
