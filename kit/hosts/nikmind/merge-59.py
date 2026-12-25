# -*- coding: utf-8 -*-
"""Nik-Negar 3 cleanup of the iranian.nikmindclinic.com blog (owner's decision of 4 Dey 1405, 2026-12-25).

59 Persian articles and their English versions are merged by 301 into the article or page that answers the same question:
31 low-demand articles, 6 "service + city" articles that compete with the city and country pages, and the 22 articles that
were already out of Google's index. Numbers and verdicts: «جدول ادغام» in the review document (Search Console, 90 days to
2026-12-23). Same steps as merge-10.py: count first and touch nothing if anything is off, move the folders to a backup
(nothing is deleted), add the redirects, repoint internal links, clean sitemap.xml and llms.txt.

Run on the German server as before:  sudo python3 merge-59.py
Before it: the 37 new slugs must be in site/retired.json (pushed with this script) and the kit must have taken them off the
blog lists (it reads the file every 5 minutes); the script checks this itself.
"""
import os, re, shutil, sys, time
PUB = os.environ.get('NN_PUB', '/home/mrnazif/domains/iranian.nikmindclinic.com/public_html')
BK = os.environ.get('NN_BK', '/home/meysam/nikmind-backups') + '/merge-59-' + time.strftime('%Y%m%d-%H%M%S')
SITE = 'https://iranian.nikmindclinic.com'

# مقاله (فارسی و انگلیسی) -> مقصد. نسخه‌ی انگلیسی به /en + همان مقصد می‌رود.
MERGE = {
    'turkey-residence-permit-stress': '/blog/immigration-stress/',
    'housing-stress-netherlands': '/blog/immigration-stress/',
    'auslanderbehorde-stress-germany': '/blog/immigration-stress/',
    'stress-learning-german': '/blog/immigration-stress/',
    'waiting-for-canadian-pr-anxiety': '/blog/immigration-stress/',
    'living-in-limbo-armenia': '/blog/immigration-stress/',
    'green-card-waiting-anxiety': '/blog/immigration-stress/',
    'waiting-for-pr-australia-anxiety': '/blog/immigration-stress/',
    'tech-layoff-visa-stress': '/blog/immigration-stress/',
    'french-language-stress-montreal': '/blog/immigration-stress/',
    'homesick-in-new-zealand': '/blog/homesickness-family-after-immigration/',
    'homesick-in-adelaide': '/blog/homesickness-family-after-immigration/',
    'caring-for-aging-parents-in-the-us': '/blog/homesickness-family-after-immigration/',
    'cant-see-family-visa-usa': '/blog/homesickness-family-after-immigration/',
    'parents-visiting-from-iran-australia': '/blog/homesickness-family-after-immigration/',
    'loneliness-in-berlin': '/blog/loneliness-after-immigration/',
    'loneliness-after-moving-to-perth': '/blog/loneliness-after-immigration/',
    'social-anxiety-after-moving-to-australia': '/blog/anxiety-after-immigration/',
    'iranian-american-parents-and-kids': '/blog/family-counseling-iranians-abroad/',
    'raising-iranian-teenagers-australia': '/blog/family-counseling-iranians-abroad/',
    'raising-iranian-kids-in-texas': '/blog/family-counseling-iranians-abroad/',
    'imposter-syndrome-international-students': '/students/',
    'iranian-students-in-italy-stress': '/students/',
    'international-student-stress-melbourne': '/students/',
    'phd-student-mental-health-usa': '/students/',
    'fifo-work-mental-health-perth': '/cities/perth/',
    'adjusting-to-life-in-brisbane': '/cities/brisbane/',
    'winter-blues-melbourne': '/cities/melbourne/',
    'medicare-mental-health-plan-farsi': '/countries/australia/',
    'hurricane-anxiety-houston': '/cities/houston/',
    'therapy-insurance-usa-farsi': '/self-pay-insurance/',
}
# مقاله‌های «خدمت + شهر» که با صفحه‌ی شهر و کشور رقابت می‌کنند
SERVICE_CITY = {
    'farsi-therapist-toronto-vancouver': '/countries/canada/',
    'farsi-therapist-london': '/cities/london/',
    'iranian-psychiatrist-toronto': '/cities/toronto/',
    'persian-family-counseling-irvine': '/cities/orange-county/',
    'persian-psychologist-australia': '/countries/australia/',
    'persian-couples-therapy-los-angeles': '/cities/los-angeles/',
}
# ۲۲ مقاله‌ای که از ۱۸ آذر بیرون از ایندکس بودند
OUT_OF_INDEX = {
    'australian-workplace-culture-stress': '/countries/australia/',
    'burnout-in-new-york': '/cities/new-york/',
    'community-pressure-los-angeles-iranians': '/cities/los-angeles/',
    'cost-of-living-stress-london': '/cities/london/',
    'couples-conflict-sydney': '/cities/sydney/',
    'earthquake-anxiety-istanbul': '/cities/istanbul/',
    'elderly-iranians-loneliness-los-angeles': '/cities/los-angeles/',
    'financial-stress-immigrants-usa': '/countries/usa/',
    'job-insecurity-calgary': '/cities/calgary/',
    'job-search-stress-perth': '/cities/perth/',
    'job-search-stress-toronto': '/cities/toronto/',
    'living-far-from-family-perth': '/cities/perth/',
    'new-mum-no-family-support-perth': '/cities/perth/',
    'news-anxiety-iran-abroad': '/blog/anxiety-after-immigration/',
    'partner-visa-waiting-australia': '/countries/australia/',
    'postdoc-stress-san-diego': '/cities/san-diego/',
    'rental-stress-sydney': '/cities/sydney/',
    'skilled-worker-visa-stress-uk': '/countries/uk/',
    'starting-over-at-40-perth': '/cities/perth/',
    'survival-job-canada-depression': '/countries/canada/',
    'work-life-balance-sydney': '/cities/sydney/',
    'work-stress-in-dubai': '/cities/dubai/',
}

# مقاله‌هایی که پیش‌تر ادغام شده‌اند و هنوز در llms.txt مانده‌اند
EARLIER = ['farsi-speaking-psychiatrist-online', 'farsi-speaking-psychologist-for-immigrants', 'farsi-therapist-los-angeles-usa',
           'iranian-psychiatrist-germany', 'iranian-psychologist-istanbul', 'iranian-therapist-dubai', 'marriage-counseling-germany',
           'online-therapy-canada', 'online-therapy-europe', 'online-therapy-in-farsi-from-the-us', 'online-therapy-netherlands',
           'immigrant-mental-health', 'life-after-immigration', 'depression-after-immigration']

ALL = {}
for part in (MERGE, SERVICE_CITY, OUT_OF_INDEX): ALL.update(part)
assert len(ALL) == 59, len(ALL)
MOVES = {}                                   # نشانی قدیم -> نشانی تازه
for s, d in ALL.items():
    MOVES['/blog/%s/' % s] = d
    MOVES['/en/blog/%s/' % s] = '/en' + d

HT_BEGIN = '# BEGIN merged articles (2026-12-25, nik-negar 3)'
HT_RULES = [HT_BEGIN]
for s, d in ALL.items():
    HT_RULES.append('RedirectMatch 301 ^/(en/)?blog/%s/?$ /$1%s' % (s, d.lstrip('/')))
HT_RULES.append('# END merged articles (nik-negar 3)')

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
def relink(h, me=''):
    """کارت‌های مقاله‌های ادغامی را برمی‌دارد و بقیه‌ی لینک‌ها را به مقصد تازه می‌برد.
    لینکی که مقصد تازه‌اش خود همین صفحه است باز می‌شود و متنش می‌ماند (صفحه به خودش لینک نمی‌دهد)."""
    cards = links = 0
    for old, new in MOVES.items():
        if old.rstrip('/') not in h: continue
        h, n = re.subn(CARD % (re.escape(SITE), re.escape(old)), '', h, flags=re.S); cards += n
        if new == me:
            h, n = re.subn(r'<a [^>]*href="(?:%s)?%s?"[^>]*>(.*?)</a>' % (re.escape(SITE), re.escape(old)), r'\1', h, flags=re.S); links += n
        h, n = re.subn(r'(href=")(%s)?%s?(["#?])' % (re.escape(SITE), re.escape(old)),
                       lambda m: m.group(1) + (m.group(2) or '') + new + m.group(3), h); links += n
    return h, cards, links

def main():
    bad = []
    # ---------- قدم اول: فقط شمردن. اگر چیزی نخواند، به هیچ فایلی دست نمی‌زنیم ----------
    for old, new in MOVES.items():
        src = os.path.join(PUB, old.strip('/'), 'index.html')
        dst = os.path.join(PUB, new.strip('/'), 'index.html')
        if not os.path.isfile(src): bad.append('صفحه‌ی مبدأ نیست: ' + old)
        if not os.path.isfile(dst): bad.append('صفحه‌ی مقصد نیست: ' + new)
        if new in MOVES: bad.append('مقصد خودش ادغام می‌شود: ' + new)
    print('مبدأ و مقصد: %d نشانی (%d مقاله، فارسی و انگلیسی)' % (len(MOVES), len(ALL)))
    ht_root = os.path.join(PUB, '.htaccess')
    root = read(ht_root) if os.path.isfile(ht_root) else None
    if root is None: bad.append('.htaccess ریشه پیدا نشد')
    elif HT_BEGIN in root: bad.append('این ریدایرکت‌ها قبلاً در .htaccess هست')
    # کیت باید مقاله‌ها را از فهرست و نقشه‌ی سایت بلاگ برداشته باشد (site/retired.json)
    for rel in ('blog/sitemap-blog.xml', 'en/blog/sitemap-blog.xml', 'blog/index.html', 'en/blog/index.html'):
        p = os.path.join(PUB, rel)
        if not os.path.isfile(p): bad.append('پیدا نشد: ' + rel); continue
        t = read(p)
        left = [s for s in ALL if '/blog/%s/' % s in t]
        if left: bad.append('کیت هنوز این‌ها را از %s برنداشته (چند دقیقه صبر کنید): %s' % (rel, '، '.join(left[:6]) + (' …' if len(left) > 6 else '')))
    if bad:
        print('\nمتوقف شد، هیچ فایلی عوض نشد:\n- ' + '\n- '.join(bad)); return False

    # ---------- قدم دوم: اجرا ----------
    os.makedirs(BK, exist_ok=True)
    print('\nپشتیبان:', BK)
    # ۱) پوشه‌ی صفحه‌های ادغامی به پشتیبان می‌رود (پاک نمی‌شود)
    for old in MOVES:
        src = os.path.join(PUB, old.strip('/'))
        dst = os.path.join(BK, 'merged', old.strip('/'))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.move(src, dst)
    print('پوشه به پشتیبان رفت: %d' % len(MOVES))
    # ۲) ریدایرکت‌ها
    save(ht_root, root.rstrip('\n') + '\n\n' + '\n'.join(HT_RULES) + '\n')
    print('ریدایرکت ۳۰۱: %d قاعده برای %d نشانی' % (len(HT_RULES) - 2, len(MOVES)))
    # ۳) لینک‌های داخلی بقیه‌ی صفحه‌ها
    files = cards = links = 0
    skip = {'_data', 'wp-content', 'wp-includes', 'wp-admin', '_update', 'assets'}
    for d, dirs, fs in os.walk(PUB):
        dirs[:] = [x for x in dirs if x not in skip and not x.startswith('.')]
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(d, f)
            h = read(p)
            me = '/' + os.path.relpath(d, PUB).replace(os.sep, '/').strip('./')
            h2, c, l = relink(h, (me + '/').replace('//', '/'))
            if h2 != h:
                save(p, h2); files += 1; cards += c; links += l
    print('لینک داخلی: %d فایل عوض شد (%d کارت برداشته شد، %d لینک به مقصد تازه رفت)' % (files, cards, links))
    # ۴) نقشه‌ی سایت اصلی: برداشتن نشانی‌های ادغامی اگر جایی مانده
    sm = os.path.join(PUB, 'sitemap.xml')
    if os.path.isfile(sm):
        x = read(sm); x0 = x; gone = 0
        for old in MOVES:
            x, n = re.subn(r'\s*<url>\s*<loc>%s</loc>.*?</url>' % re.escape(SITE + old), '', x, flags=re.S); gone += n
        if x != x0: save(sm, x)
        print('نقشه‌ی سایت: %d نشانی برداشته شد' % gone)
    # ۵) llms.txt: سطر مقاله‌هایی که دیگر صفحه‌ی خودشان را ندارند (این ۵۹ تا و ۱۴ ادغام قبلی)
    stale = set(MOVES)
    for s in EARLIER: stale.add('/blog/%s/' % s); stale.add('/en/blog/%s/' % s)
    for name in ('llms.txt', 'en/llms.txt'):
        p = os.path.join(PUB, name)
        if not os.path.isfile(p): continue
        lines = read(p).split('\n'); keep = []
        for ln in lines:
            m = re.match(r'\s*- \[[^\]]*\]\((%s)?(/[^)\s]*)\)' % re.escape(SITE), ln)
            if m and m.group(2) in stale: continue
            keep.append(ln)
        if len(keep) != len(lines):
            save(p, '\n'.join(keep))
        print('%s: %d سطر برداشته شد' % (name, len(lines) - len(keep)))
    print('\nتمام شد. برای برگرداندن: بلوک «%s» را از .htaccess بردارید و پوشه‌ها را از %s/merged برگردانید.' % (HT_BEGIN, BK))
    return True

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
