# Three older WordPress pages answer the same question as the pillar page, so they move into it with a 301
# (Nik-Negar 2 verdicts of 2026-12-11; the kit already keeps them out of Google's index through site/retired.json).
# Run on the German server AFTER the pillar page /blog/mental-health-after-immigration/ is published by Nik-Negar:
#   sudo python3 legacy-3.py
# Step one only counts; if anything is off, no file is touched. Nothing is deleted: folders go to the backup.
import os, re, shutil, sys, time
PUB = '/home/mrnazif/domains/iranian.nikmindclinic.com/public_html'
BK = '/home/meysam/nikmind-backups/legacy-3-' + time.strftime('%Y%m%d-%H%M%S')
SITE = 'https://iranian.nikmindclinic.com'
PILLAR = '/blog/mental-health-after-immigration/'
MOVES = {'/blog/%s/' % s: PILLAR for s in ('immigrant-mental-health', 'life-after-immigration', 'depression-after-immigration')}
HT_BEGIN = '# BEGIN legacy pages into the pillar page (2026-12)'
HT_RULES = [HT_BEGIN] + ['RedirectMatch 301 ^%s/?$ %s' % (o.rstrip('/'), PILLAR) for o in MOVES] + ['# END legacy pages into the pillar page']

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
    pillar = os.path.join(PUB, PILLAR.strip('/'), 'index.html')
    ph = read(pillar) if os.path.isfile(pillar) else ''
    if 'nn-answer' not in ph or 'index, follow' not in ph: bad.append('صفحه‌ی ستونی هنوز با نیک‌نگار منتشر نشده: ' + PILLAR)
    for old in MOVES:
        if not os.path.isfile(os.path.join(PUB, old.strip('/'), 'index.html')): bad.append('صفحه‌ی مبدأ نیست: ' + old)
    ht_root = os.path.join(PUB, '.htaccess'); root = read(ht_root)
    if HT_BEGIN in root: bad.append('ریدایرکت‌ها قبلاً در .htaccess هست')
    ht_blog = os.path.join(PUB, 'blog', '.htaccess'); blog = read(ht_blog) if os.path.isfile(ht_blog) else ''
    blog_new, n_old = blog, 0
    for old in MOVES:
        blog_new, n = re.subn(r'(/?\$ )%s( \[R=301,L\])' % re.escape(old), lambda m: m.group(1) + PILLAR + m.group(2), blog_new); n_old += n
    print('مبدأ: %d صفحه، ریدایرکت نشانی فارسی قدیمی که مستقیم می‌شود: %d' % (len(MOVES), n_old))
    if bad:
        print('\nمتوقف شد، هیچ فایلی عوض نشد:\n- ' + '\n- '.join(bad)); return False
    os.makedirs(BK, exist_ok=True)
    print('پشتیبان:', BK)
    for old in MOVES:
        dst = os.path.join(BK, 'merged', old.strip('/')); os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.move(os.path.join(PUB, old.strip('/')), dst)
    save(ht_root, root.rstrip('\n') + '\n\n' + '\n'.join(HT_RULES) + '\n')
    if blog_new != blog: save(ht_blog, blog_new)
    files = cards = links = 0
    skip = {'_data', 'wp-content', 'wp-includes', 'wp-admin', '_update', 'assets'}
    for d, dirs, fs in os.walk(PUB):
        dirs[:] = [x for x in dirs if x not in skip and not x.startswith('.')]
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(d, f); h = read(p); h2, c, l = relink(h)
            if h2 != h: save(p, h2); files += 1; cards += c; links += l
    print('لینک داخلی: %d فایل عوض شد (%d کارت برداشته شد، %d لینک به صفحه‌ی ستونی رفت)' % (files, cards, links))
    sm = os.path.join(PUB, 'sitemap.xml')
    if os.path.isfile(sm):
        x = read(sm); x0 = x
        for old in MOVES: x = re.sub(r'\s*<url>\s*<loc>%s</loc>.*?</url>' % re.escape(SITE + old), '', x, flags=re.S)
        if x != x0: save(sm, x)
    print('\nتمام شد.'); return True

if __name__ == '__main__':
    main()
