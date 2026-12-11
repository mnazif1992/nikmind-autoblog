# ادغام ۴۴ مقاله‌ی کم‌نمایش سایت داخلی nikmindclinic.com در صفحه‌های هم‌موضوع (تصمیم ۲۰ آذر ۱۴۰۵)
# با یوزر meysam روی هاست ایران اجرا می‌شود:  python3 merge-44.py
# اول همه‌چیز را می‌شمارد؛ اگر مقصدی نبود یا ریدایرکت‌ها قبلاً اضافه شده بود، به هیچ فایلی دست نمی‌زند.
# هیچ فایلی پاک نمی‌شود: پوشه‌ی مقاله‌ها و نسخه‌ی قبلی هر فایل عوض‌شده به پوشه‌ی پشتیبان می‌رود.
import os, re, shutil, sys, time

SITE = 'https://nikmindclinic.com'
HOME = os.path.expanduser('~')
BK = os.path.join(HOME, 'nikmind-backups', 'merge-44-' + time.strftime('%Y%m%d-%H%M%S'))

# مقاله -> صفحه‌ی مقصد
MERGE = {
    # مقاله‌های قدیمی سایت
    'adhd-in-children': '/blog/iva-2-attention-test/',
    'bipolar-disorder': '/services/psychiatry/',
    'coping-with-war-news': '/blog/coping-with-negative-news-in-crisis/',
    'depression': '/blog/hidden-depression-signs/',
    'dyslexia': '/blog/learning-disorders/',
    'eating-disorders-guide': '/services/individual-counseling/',
    'internet-overuse': '/blog/teen-phone-addiction/',
    'keys-to-achieving-goals': '/blog/psychology-of-achieving-goals/',
    'lessons-from-1403': '/blog/achieving-new-year-goals/',
    'life-skills': '/blog/personal-development-approaches/',
    'new-year-resolutions-mental-health': '/blog/achieving-new-year-goals/',
    'psychologist-vs-psychiatrist': '/services/psychiatry/',
    'schema-therapy': '/blog/therapy-approaches-in-psychology/',
    'talking-to-children-about-war': '/blog/effects-of-war-on-children-and-teens/',
    'war-stress-insomnia': '/blog/resilience-and-stress-in-wartime/',
    # مقاله‌های نیک‌نگار
    'preparing-mentally-for-immigration': '/services/immigration-psychology/',
    'vaginismus': '/services/sex-therapy/',
    'konkur-stress': '/blog/exam-stress/',
    'feeling-empty': '/blog/hidden-depression-signs/',
    'positive-parenting': '/blog/how-to-say-no-to-your-child/',
    'insomnia-and-anxiety': '/blog/anxiety-disorders/',
    'in-person-vs-online-therapy': '/blog/online-psychologist-consultation/',
    'dealing-with-teenage-lying': '/blog/parenting-teenagers/',
    'couples-therapy-sessions': '/services/couples-therapy/',
    'self-harm-in-teens-parents-guide': '/services/teen-counseling/',
    'health-anxiety': '/blog/anxiety-disorders/',
    'child-tantrums': '/blog/stubborn-child/',
    'sibling-rivalry': '/services/child-counseling/',
    'study-motivation': '/services/academic-counseling/',
    'midlife-crisis': '/services/individual-counseling/',
    'marital-boredom': '/blog/emotional-divorce/',
    'teen-depression': '/services/teen-counseling/',
    'psychological-erectile-dysfunction': '/services/sex-therapy/',
    'online-psychiatrist-visit': '/services/psychiatry/',
    'depression-therapist-west-tehran': '/blog/psychology-clinic-west-tehran/',
    'homesickness-after-immigration': '/services/immigration-psychology/',
    'loneliness': '/services/individual-counseling/',
    'blended-family': '/services/family-counseling/',
    'choosing-high-school-major': '/services/academic-counseling/',
    'phobias': '/blog/anxiety-disorders/',
    'tics-in-children': '/services/child-counseling/',
    'divorce-counseling': '/blog/life-after-divorce/',
    'mmpi-test': '/blog/psychological-tests/',
    'shy-teenager': '/blog/social-anxiety/',
}
HT_BEGIN = '# BEGIN merged articles (2026-12-11)'

def find_pub():
    for p in (os.path.join(HOME, 'domains', 'nikmindclinic.com', 'public_html'),
              '/home/nikda2/domains/nikmindclinic.com/public_html',
              os.path.join(HOME, 'public_html')):
        if os.path.isfile(os.path.join(p, 'index.html')) and os.path.isdir(os.path.join(p, 'blog')):
            return os.path.realpath(p)
    return None

def read(p): return open(p, encoding='utf-8', errors='surrogateescape').read()

def save(pub, p, text):
    dst = os.path.join(BK, 'files', os.path.relpath(p, pub))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(p): shutil.copy2(p, dst)
    st = os.stat(p) if os.path.exists(p) else None
    tmp = p + '.nmtmp'
    open(tmp, 'w', encoding='utf-8', errors='surrogateescape').write(text)
    if st: os.chmod(tmp, st.st_mode)
    os.replace(tmp, p)

def url_re(slug):
    return r'(?:%s)?/blog/%s/?' % (re.escape(SITE), re.escape(slug))

def relink(h, live):
    """کارت مقاله‌های ادغامی را برمی‌دارد؛ هر لینک دیگر به آن‌ها به صفحه‌ی مقصد می‌رود"""
    cards = links = 0
    for slug, new in MERGE.items():
        if '/blog/%s' % slug not in h: continue
        u = url_re(slug)
        # کارت: <article class="…card…"> یا <a class="…card…"> که به همین مقاله لینک دارد
        # فقط عنصرهایی که کلاسشان card دارد و کوتاه‌اند؛ متن خود مقاله‌ها هرگز برداشته نمی‌شود
        h, n = re.subn(r'<article (?=[^>]*class="[^"]*card[^"]*")[^>]*>(?:(?!</?article\b).){0,1500}?href="%s"(?:(?!</?article\b).){0,1500}?</article>\s*' % u, '', h, flags=re.S); cards += n
        h, n = re.subn(r'<a (?=[^>]*class="[^"]*card[^"]*")[^>]*href="%s"[^>]*>(?:(?!</?a\b).){0,1500}?</a>\s*' % u, '', h, flags=re.S); cards += n
        h, n = re.subn(r'(href=")%s(["#?])' % u, lambda m: m.group(1) + new + m.group(2), h); links += n
    return h, cards, links

def main():
    pub = find_pub()
    if not pub:
        print('پوشه‌ی سایت nikmindclinic.com پیدا نشد؛ به هیچ فایلی دست نزدم.'); return False
    print('سایت:', pub)
    bad, live, missing = [], [], []
    # ---------- قدم اول: فقط شمردن ----------
    for slug, new in MERGE.items():
        if os.path.isfile(os.path.join(pub, 'blog', slug, 'index.html')): live.append(slug)
        else: missing.append(slug)
        if not os.path.isfile(os.path.join(pub, new.strip('/'), 'index.html')): bad.append('صفحه‌ی مقصد نیست: ' + new)
    print('مقاله‌ی منتشرشده‌ای که ادغام می‌شود: %d از %d' % (len(live), len(MERGE)))
    if missing: print('روی سایت نیست (منتشر نشده؛ ریدایرکت می‌گیرد تا اگر بعداً تأیید شد هم دیده نشود): ' + '، '.join(missing))
    ht = os.path.join(pub, '.htaccess')
    root = read(ht) if os.path.isfile(ht) else ''
    if HT_BEGIN in root: bad.append('ریدایرکت‌ها قبلاً در .htaccess اضافه شده')
    # ریدایرکت‌های قدیمی (مثلاً نشانی فارسی وردپرس) که به این مقاله‌ها می‌رسند، مستقیم به مقصد تازه بروند
    hts = {}
    for f in (ht, os.path.join(pub, 'blog', '.htaccess')):
        if not os.path.isfile(f): continue
        t = read(f); out = []; changed = 0
        for line in t.split('\n'):
            tok = line.split()
            if not tok or tok[0] not in ('Redirect', 'RedirectMatch', 'RedirectPermanent', 'RewriteRule'):
                out.append(line); continue
            if tok[0] == 'RewriteRule' and len(tok) >= 3: pi, ti = 1, 2
            elif len(tok) >= 3: pi, ti = len(tok) - 2, len(tok) - 1
            else: out.append(line); continue
            for slug, dest in MERGE.items():
                one = r'(?<![a-z0-9-])%s(?![a-z0-9-])' % re.escape(slug)
                tgt = re.fullmatch(r'(?:%s)?/?blog/%s/?' % (re.escape(SITE), re.escape(slug)), tok[ti])
                if tgt:
                    tok[ti] = dest; changed += 1
                    print('  %s\n    → %s' % (line.strip(), ' '.join(tok)))
                    line = ' '.join(tok)
                elif re.search(one, tok[pi]) and 'blog' in tok[pi]:
                    bad.append('در %s قاعده‌ای هست که نشانی /blog/%s/ را به جای دیگری می‌برد: %s' % (os.path.relpath(f, pub), slug, line.strip()))
            out.append(line)
        if changed: hts[f] = ('\n'.join(out), changed)
    if hts: print('ریدایرکت قدیمی که مستقیم به مقصد تازه می‌رود: %d' % sum(c for _, c in hts.values()))
    if bad:
        print('\nمتوقف شد، هیچ فایلی عوض نشد:\n- ' + '\n- '.join(sorted(set(bad)))); return False

    # ---------- قدم دوم: اجرا ----------
    os.makedirs(BK, exist_ok=True)
    print('\nپشتیبان:', BK)
    # ۱) ریدایرکت‌های قدیمی مستقیم می‌شوند، و ریدایرکت ۳۰۱ تازه بالای .htaccess می‌آید
    for f, (t, c) in hts.items(): save(pub, f, t)
    if ht in hts: root = hts[ht][0]
    rules = [HT_BEGIN] + ['RedirectMatch 301 ^/blog/%s/?$ %s' % (s, d) for s, d in MERGE.items()] + ['# END merged articles']
    if root: save(pub, ht, '\n'.join(rules) + '\n\n' + root)
    else: open(ht, 'w', encoding='utf-8').write('\n'.join(rules) + '\n')
    print('ریدایرکت ۳۰۱: %d قاعده' % len(MERGE))
    # ۲) پوشه‌ی مقاله‌ها به پشتیبان می‌رود (پاک نمی‌شود)
    for slug in live:
        dst = os.path.join(BK, 'merged', 'blog', slug)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.move(os.path.join(pub, 'blog', slug), dst)
    print('پوشه به پشتیبان رفت: %d' % len(live))
    # ۳) کارت‌ها و لینک‌های داخلی بقیه‌ی صفحه‌ها
    files = cards = links = 0
    skip = {'_data', 'wp-content', 'wp-includes', 'wp-admin', '_update', 'assets', 'node_modules'}
    for d, dirs, fs in os.walk(pub):
        dirs[:] = [x for x in dirs if x not in skip and not x.startswith('.')]
        for f in fs:
            if not f.endswith('.html'): continue
            p = os.path.join(d, f)
            h = read(p)
            h2, c, l = relink(h, live)
            if h2 != h:
                save(pub, p, h2); files += 1; cards += c; links += l
    print('صفحه‌های عوض‌شده: %d (کارت برداشته‌شده: %d، لینک رفته به مقصد تازه: %d)' % (files, cards, links))
    # ۴) نقشه‌های سایت: برداشتن نشانی‌های ادغامی
    gone = 0
    for d in (pub, os.path.join(pub, 'blog')):
        for f in sorted(os.listdir(d)):
            p = os.path.join(d, f)
            if not (f.endswith('.xml') and os.path.isfile(p)): continue
            x = read(p)
            if '<urlset' not in x: continue
            x2 = x
            for slug in MERGE:
                x2, n = re.subn(r'\s*<url>\s*<loc>%s</loc>.*?</url>' % url_re(slug), '', x2, flags=re.S); gone += n
            if x2 != x: save(pub, p, x2)
    print('نشانی برداشته‌شده از نقشه‌های سایت: %d' % gone)
    # ۵) آنچه هنوز مانده (باید صفر باشد)
    left = 0
    for d, dirs, fs in os.walk(pub):
        dirs[:] = [x for x in dirs if x not in skip and not x.startswith('.')]
        for f in fs:
            if f.endswith(('.html', '.xml')):
                t = read(os.path.join(d, f))
                left += sum(len(re.findall(r'["/>]%s["<#?]' % url_re(s), t)) for s in MERGE)
    print('لینک باقی‌مانده به مقاله‌های ادغامی: %d' % left)
    print('\nتمام شد.')
    return True

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
