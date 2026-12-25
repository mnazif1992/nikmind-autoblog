# -*- coding: utf-8 -*-
# ادغام ۱۶ مقاله‌ی هم‌پرسش در بلاگ سایت داخلی nikmindclinic.com  (تصمیم ۴ دی ۱۴۰۵، نیک‌نگار ۳)
#
# اجرا با یوزر meysam روی هاست ایران:  python3 merge-16.py
#
# نسخه‌ی ۲: وب‌سرور این هاست خط‌های تازه‌ی .htaccess را فوری نمی‌خواند (بار اول هر ۱۶ نشانی ۴۰۴ داد و همه‌چیز برگشت).
# برای همین جای هر مقاله یک صفحه‌ی کوچک انتقال می‌نشیند که همان لحظه به مقصد می‌برد. قاعده‌ی ۳۰۱ هم در .htaccess هست
# و از اولین بارگذاری دوباره‌ی وب‌سرور جای آن را می‌گیرد (در ادغام ۴۴ مقاله همین‌طور شد).
#
# کارش به ترتیب:
#   ۱) اول فقط می‌شمارد. اگر یکی از صفحه‌ها سر جایش نباشد، متوقف می‌شود و به هیچ فایلی دست نمی‌زند.
#   ۲) از هر فایلی که عوض می‌شود نسخه‌ی پشتیبان می‌گیرد. هیچ چیزی پاک نمی‌شود.
#   ۳) پوشه‌ی ۱۶ مقاله را به پشتیبان می‌برد و نشانی هر کدام را با ریدایرکت دائمی به مقصدش می‌فرستد.
#   ۴) کارت‌ها و لینک‌های این مقاله‌ها را در بقیه‌ی سایت درست می‌کند و نقشه‌ی سایت و llms.txt را مرتب می‌کند.
#   ۵) هر ۱۶ نشانی را روی سایت زنده امتحان می‌کند. اگر حتی یکی به مقصدش نرسد، همه‌چیز را خودش به حالت قبل برمی‌گرداند.
import collections, io, os, re, shutil, subprocess, sys, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', line_buffering=True)

SITE = 'https://nikmindclinic.com'
HOME = os.path.expanduser('~')
PUB = os.environ.get('NN_PUB')
BK = os.path.join(os.environ.get('NN_BK') or os.path.join(HOME, 'nikmind-backups'), 'merge-16-' + time.strftime('%Y%m%d-%H%M%S'))

# مقاله -> (مقصد، نام مقصد برای لینک‌های «بخوانید»؛ خالی یعنی از آن فهرست برداشته شود)
MERGE = {
    # از ۲۷ مقاله‌ی نیک‌نگار
    'online-psychologist-consultation':       ('/online-therapy/', 'مشاوره آنلاین'),
    'teen-counseling-tehran':                 ('/services/teen-counseling/', 'مشاوره نوجوان'),
    'marriage-counseling-west-tehran':        ('/blog/family-counseling-west-tehran/', 'مشاوره خانواده در غرب تهران'),
    'anxiety-therapist-tehran':               ('/blog/psychology-clinic-west-tehran/', 'کلینیک روانشناسی در غرب تهران'),
    # مقاله‌های قدیمی سایت
    'counseling-center-ekbatan':              ('/blog/psychology-clinic-west-tehran/', 'کلینیک روانشناسی در غرب تهران'),
    'improving-marital-relationships':        ('/blog/couple-communication-skills/', 'مهارت‌های ارتباطی زوجین'),
    'child-drawing-interpretation-guide':     ('/blog/children-drawings-psychology/', 'تفسیر نقاشی کودکان از نظر روانشناسی'),
    'reduce-stress-in-10-minutes':            ('/blog/relaxation-techniques/', 'تکنیک‌های ریلکسیشن'),
    '7-stress-reduction-techniques':          ('/blog/relaxation-techniques/', 'تکنیک‌های ریلکسیشن'),
    'generalized-anxiety-disorder-treatment': ('/blog/anxiety-disorders/', 'اختلال اضطرابی'),
    'rebuilding-the-mind-after-war':          ('/blog/effects-of-war-on-mental-health/', 'اثرات جنگ بر سلامت روان'),
    'coping-with-negative-news-in-crisis':    ('/blog/news-anxiety/', 'اضطراب اخبار'),
    'achieving-new-year-goals':               ('/blog/psychology-of-achieving-goals/', 'راهکار روانشناسی برای رسیدن به اهداف'),
    'exercise-and-stress-in-children':        ('/blog/school-stress-in-children/', 'استرس کودکان در مدرسه'),
    'personal-development-approaches':        ('/services/individual-counseling/', ''),
    'what-is-mentoring':                      ('/services/individual-counseling/', ''),
}
SELF = [('/blog/news-anxiety/', 'اگر می‌خواهید بدانید در روزهای پرتنش', 'coping-with-negative-news-in-crisis'),
        ('/blog/couple-communication-skills/', 'برای ایده‌های بیشتر، مطلب', 'improving-marital-relationships')]
BEGIN, END = '# BEGIN merged articles (2026-12-25, nik-negar 3)', '# END merged articles (nik-negar 3)'
SKIP = {'_data', 'wp-content', 'wp-includes', 'wp-admin', '_update', 'assets', 'node_modules'}


def find_pub():
    for p in (PUB, os.path.join(HOME, 'domains', 'nikmindclinic.com', 'public_html'), '/home/nikda2/domains/nikmindclinic.com/public_html'):
        if p and os.path.isfile(os.path.join(p, 'index.html')) and os.path.isdir(os.path.join(p, 'blog')):
            return os.path.realpath(p)

def read(p): return open(p, encoding='utf-8', errors='surrogateescape', newline='').read()

def save(pub, p, text):
    """اول پشتیبان، بعد نوشتن؛ دسترسی فایل همان می‌ماند"""
    dst = os.path.join(BK, 'files', os.path.relpath(p, pub))
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(p, dst)
    mode = os.stat(p).st_mode; tmp = p + '.nmtmp'
    with open(tmp, 'w', encoding='utf-8', errors='surrogateescape', newline='') as f: f.write(text)
    os.chmod(tmp, mode); os.replace(tmp, p)

def undo(pub):
    """همه‌چیز را از پشتیبان به جای قبلی برمی‌گرداند"""
    base = os.path.join(BK, 'files')
    for d, _, fs in os.walk(base):
        for f in fs:
            s = os.path.join(d, f); shutil.copy2(s, os.path.join(pub, os.path.relpath(s, base)))
    for s in MERGE:
        src, dst = os.path.join(BK, 'merged', s), os.path.join(pub, 'blog', s)
        if not os.path.isdir(src): continue
        f = os.path.join(dst, 'index.html')
        if os.path.isfile(f) and MARK in read(f):                          # صفحه‌ی انتقالی که خودمان گذاشتیم کنار می‌رود
            os.makedirs(os.path.join(BK, 'stubs', s), exist_ok=True); shutil.move(f, os.path.join(BK, 'stubs', s, 'index.html'))
        if os.path.isdir(dst) and not os.listdir(dst): os.rmdir(dst)
        if not os.path.exists(dst): shutil.copytree(src, dst, symlinks=True)

MARK = '<!-- nikmind merge-16 -->'
def stub(new):
    u = SITE + new
    return ('<!DOCTYPE html><html lang="fa" dir="rtl"><head><meta charset="utf-8">%s<title>انتقال…</title>'
            '<link rel="canonical" href="%s"><meta http-equiv="refresh" content="0; url=%s">'
            '<script>location.replace("%s")</script></head>'
            '<body><p>این مطلب به <a href="%s">این صفحه</a> منتقل شده است.</p></body></html>\n') % (MARK, u, u, new, new)

def is_stub(h): return len(h) < 3000 and 'http-equiv="refresh"' in h

def restub(h):
    """صفحه‌ی انتقال ادغام قبلی که مقصدش یکی از این ۱۶ مقاله بود، مستقیم به مقصد تازه برود"""
    for s, (new, _) in MERGE.items(): h = re.sub(r'/blog/%s/?(?![a-z0-9-])' % re.escape(s), new, h)
    return h

def href(slug): return r'(?:%s)?/blog/%s/?' % (re.escape(SITE), re.escape(slug))

def fix_read_more(m, me):
    """پاراگراف «بیشتر بخوانید: الف، ب»: لینک به مقصد تازه با نام مقصد؛ لینک به خود صفحه یا تکراری برداشته می‌شود"""
    p = m.group(0)
    if 'بخوانید' not in p or not any('/blog/%s' % s in p for s in MERGE): return p
    anchors = list(re.finditer(r'<a\b[^>]*\bhref="([^"]*)"[^>]*>(.*?)</a>', p, re.S))
    label = re.search(r'بخوانید\s*:', p)
    # فقط وقتی که بعد از «بخوانید:» چیزی جز لینک و ویرگول نیست
    if not label or not anchors or anchors[0].start() < label.end(): return p
    tail = re.sub(r'</?(?:p|strong|b|em|span|br)\b[^>]*>', '', re.sub(r'<a\b[^>]*>.*?</a>', '', p[label.end():], flags=re.S))
    if re.sub(r'[\s،,.؛;|\-–‌‏‎]|&nbsp;', '', tail): return p
    out, seen = [], set()
    for a in anchors:
        url, html = a.group(1), a.group(0)
        for s, (new, name) in MERGE.items():
            if re.fullmatch(href(s) + r'(?:#.*)?', url):
                url = new; html = '<a href="%s">%s</a>' % (new, name) if name else ''
                break
        key = url.replace(SITE, '').split('#')[0].rstrip('/')
        if not html or key == me.rstrip('/') or key in seen: continue
        seen.add(key); out.append(html)
    if not out: return ''
    head = p[:anchors[0].start()]; opened = []
    for t in re.finditer(r'<(/?)(p|strong|b|em|span)\b[^>]*>', head):
        if not t.group(1): opened.append(t.group(2))
        elif t.group(2) in opened: opened.reverse(); opened.remove(t.group(2)); opened.reverse()
    return head + '، '.join(out) + ''.join('</%s>' % t for t in reversed(opened))

def relink(h, me):
    """me نشانی همین صفحه است، مثل /blog/news-anxiety/"""
    if not any('/blog/%s' % s in h for s in MERGE): return h, 0, 0
    cards = links = 0
    for s in MERGE:                                                        # کارت‌های مقاله (فقط <a class="post …">)
        h, n = re.subn(r'<a\b(?=[^>]*\bclass="post\b)(?=[^>]*\bhref="%s")[^>]*>(?:(?!</?a\b).)*?</a>\s*' % href(s), '', h, flags=re.S); cards += n
    before = h
    h = re.sub(r'<p\b[^>]*>(?:(?!</?p\b).)*?</p>', lambda m: fix_read_more(m, me), h, flags=re.S)
    for page, start, s in SELF:                                            # جمله‌ای که حالا خواننده را به همین صفحه می‌فرستد
        if me == page: h = re.sub(r'<p>%s(?:(?!</?p\b).)*?%s(?:(?!</?p\b).)*?</p>\s*' % (start, href(s)), '', h, flags=re.S)
    if me == '/blog/anxiety-disorders/':
        h = re.sub(r'\s*،\s*<a\b[^>]*\bhref="%s"[^>]*>(?:(?!</?a\b).)*?</a>(?=\s*</p>)' % href('generalized-anxiety-disorder-treatment'), '', h, flags=re.S)
    links += h != before
    for s, (new, _) in MERGE.items():
        if '/blog/%s' % s not in h: continue
        if new == me:                                                      # صفحه به خودش لینک نمی‌دهد: لینک باز می‌شود و متن می‌ماند
            h, n = re.subn(r'<a\b[^>]*\bhref="%s(?:#[^"]*)?"[^>]*>(.*?)</a>' % href(s), r'\1', h, flags=re.S); links += n
        h, n = re.subn(r'(\bhref=")%s(?:#[^"]*)?(")' % href(s), lambda m: m.group(1) + new + m.group(2), h); links += n
    return h, cards, links

def status(path):
    r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-m', '20', '-w', '%{http_code} %{redirect_url}', SITE + path + '?nm=%d' % time.time()], capture_output=True, text=True)
    return r.stdout.strip().split('?')[0]                                  # ?nm= برای رد شدن از حافظه‌ی موقت شبکه است

def body(path):
    r = subprocess.run(['curl', '-s', '-m', '20', SITE + path + '?nm=%d' % time.time()], stdout=subprocess.PIPE)
    return r.stdout.decode('utf-8', 'replace')

def main():
    pub = find_pub()
    if not pub: print('پوشه‌ی سایت پیدا نشد؛ به هیچ فایلی دست نزدم.'); return False
    print('سایت:', pub)
    ht = os.path.join(pub, 'blog', '.htaccess')
    bad = []
    # ---------- قدم اول: فقط شمردن ----------
    for s, (new, _) in MERGE.items():
        if not os.path.isfile(os.path.join(pub, 'blog', s, 'index.html')): bad.append('مقاله سر جایش نیست: /blog/%s/' % s)
        if not os.path.isfile(os.path.join(pub, new.strip('/'), 'index.html')): bad.append('صفحه‌ی مقصد نیست: ' + new)
        if any(new == '/blog/%s/' % x for x in MERGE): bad.append('مقصد خودش ادغام می‌شود: ' + new)
    text = read(ht) if os.path.isfile(ht) else ''
    prefix = ''
    on = re.compile(r'^[ \t]*RewriteEngine[ \t]+On[ \t]*\r?$', re.M | re.I)
    if not on.search(text):                                                # اگر قاعده‌های این سایت در .htaccess ریشه باشد
        ht = os.path.join(pub, '.htaccess'); text = read(ht) if os.path.isfile(ht) else ''; prefix = 'blog/'
    if not on.search(text): bad.append('خط RewriteEngine On در .htaccess پیدا نشد')
    if BEGIN in text: bad.append('این ادغام قبلاً اجرا شده است')
    print('مقاله: %d، مقصد: %d' % (len(MERGE), len({v[0] for v in MERGE.values()})))
    if bad:
        print('\nمتوقف شد؛ هیچ فایلی عوض نشد:\n- ' + '\n- '.join(bad)); return False

    can_test = not os.environ.get('NN_OFFLINE') and status('/').startswith('200')
    os.makedirs(BK, exist_ok=True)
    print('پشتیبان:', BK)
    try:
        # ---------- ۱) ریدایرکت‌ها ----------
        direct = 0; lines = []
        for line in text.split('\n'):                                      # ریدایرکت‌های قدیمی که به این ۱۶ مقاله می‌رسیدند مستقیم به مقصد تازه بروند
            tok = line.split()
            if len(tok) >= 3 and tok[0] == 'RewriteRule':
                for s, (new, _) in MERGE.items():
                    if re.fullmatch(href(s), tok[2]): line = line.replace(tok[2], new, 1); direct += 1; break
            lines.append(line)
        text = '\n'.join(lines); m = on.search(text)
        rules = [BEGIN] + ['RewriteRule ^%s%s/?$ %s [R=301,L]' % (prefix, s, new) for s, (new, _) in MERGE.items()] + [END]
        save(pub, ht, text[:m.end()] + '\n' + '\n'.join(rules) + text[m.end():])
        print('ریدایرکت دائمی: %d تازه، %d قدیمی مستقیم شد' % (len(MERGE), direct))
        root = os.path.join(pub, '.htaccess')
        if root != ht and os.path.isfile(root):
            r0 = read(root); r1 = r0
            for s, (new, _) in MERGE.items():
                r1 = re.sub(r'(?m)^([ \t]*(?:RewriteRule|Redirect\w*)[ \t]+.*?[ \t])%s(?=[ \t\r]|$)' % href(s), lambda k: k.group(1) + new, r1)
            if r1 != r0: save(pub, root, r1); print('ریدایرکت‌های قدیمی وردپرس هم مستقیم شد')
        # ---------- ۲) پوشه‌ها به پشتیبان ----------
        for s in MERGE:
            os.makedirs(os.path.join(BK, 'merged'), exist_ok=True)
            d = os.path.join(pub, 'blog', s); st = os.stat(d); fm = os.stat(os.path.join(d, 'index.html')).st_mode
            shutil.move(d, os.path.join(BK, 'merged', s))
            os.mkdir(d); os.chmod(d, st.st_mode)
            f = os.path.join(d, 'index.html'); open(f, 'w', encoding='utf-8').write(stub(MERGE[s][0])); os.chmod(f, fm)
        print('صفحه‌ی انتقال به‌جای مقاله: %d' % len(MERGE))
        # ---------- ۳) کارت‌ها و لینک‌ها ----------
        files = cards = links = 0; where = collections.Counter(); stubs = 0
        for d, dirs, fs in os.walk(pub):
            dirs[:] = [x for x in dirs if x not in SKIP and not x.startswith('.')]
            for f in fs:
                if not f.endswith('.html'): continue
                p = os.path.join(d, f); h = read(p)
                rel = os.path.relpath(d, pub).replace(os.sep, '/')
                if MARK in h: continue
                if is_stub(h):
                    h2 = restub(h)
                    if h2 != h: save(pub, p, h2); stubs += 1
                    continue
                h2, c, l = relink(h, '/' if rel == '.' else '/%s/' % rel)
                if h2 != h: save(pub, p, h2); files += 1; cards += c; links += l; where['/'.join(rel.split('/')[:2 if rel.startswith('blog/') and rel.count('/') > 1 else 1])] += 1
        print('صفحه‌ی اصلاح‌شده: %d (کارت برداشته‌شده: %d، لینک درست‌شده: %d)' % (files, cards, links))
        print('   در پوشه‌ها: ' + '، '.join('%s: %d' % ('صفحه‌ی اصلی' if k == '.' else k, n) for k, n in where.most_common(14)))
        if stubs: print('صفحه‌ی انتقال قدیمی که مستقیم به مقصد تازه رفت: %d' % stubs)
        # ---------- ۴) نقشه‌ی سایت و llms.txt ----------
        gone = 0
        for p in (os.path.join(pub, 'sitemap.xml'), os.path.join(pub, 'blog', 'sitemap-blog.xml')):
            if not os.path.isfile(p): continue
            x = x0 = read(p)
            for s in MERGE:
                x, n = re.subn(r'\s*<url>\s*<loc>%s</loc>(?:(?!</url>).)*</url>' % href(s), '', x, flags=re.S); gone += n
            if x != x0: save(pub, p, x)
        print('نشانی برداشته‌شده از نقشه‌ی سایت: %d' % gone)
        p = os.path.join(pub, 'llms.txt')
        if os.path.isfile(p):
            t = read(p); L = t.split('\n')
            def stale(ln):                                                 # سطرِ مقاله‌ای که دیگر صفحه‌ی خودش را ندارد
                k = re.match(r'\s*[-*]\s*\[[^\]]*\]\((?:%s)?/blog/([a-z0-9-]+)/?\)' % re.escape(SITE), ln)
                f = k and os.path.join(pub, 'blog', k.group(1), 'index.html')
                return k and (not os.path.isfile(f) or is_stub(read(f)))
            K = [ln for ln in L if not stale(ln)]
            if len(K) != len(L): save(pub, p, '\n'.join(K))
            print('سطر کهنه‌ی برداشته‌شده از llms.txt: %d' % (len(L) - len(K)))
        # ---------- ۵) شمردن دوباره ----------
        left = []
        for d, dirs, fs in os.walk(pub):
            dirs[:] = [x for x in dirs if x not in SKIP and not x.startswith('.')]
            for f in fs:
                if f.endswith('.html'):
                    t = read(os.path.join(d, f))
                    left += [(os.path.relpath(d, pub), s) for s in MERGE if re.search(r'href="%s["#]' % href(s), t)]
        print('لینک جامانده: %d' % len(left))
        # ---------- ۶) امتحان روی سایت زنده ----------
        if not can_test: print('\nتمام شد. سرور نتوانست سایت زنده را از داخل خودش باز کند؛ ریدایرکت‌ها از بیرون بررسی شود.'); return True
        time.sleep(2); wrong = []; perm = 0
        for s, (new, _) in MERGE.items():
            r = status('/blog/%s/' % s)
            if r.startswith('301') and r.endswith(new): perm += 1
            elif not (r.startswith('200') and 'url=%s%s"' % (SITE, new) in body('/blog/%s/' % s)): wrong.append('/blog/%s/ → %s' % (s, r or 'بی‌جواب'))
        for u in ['/', '/blog/'] + sorted({v[0] for v in MERGE.values()}):
            r = status(u)
            if not r.startswith('200'): wrong.append('%s → %s' % (u, r or 'بی‌جواب'))
        if wrong: raise RuntimeError('این نشانی‌ها درست جواب ندادند:\n- ' + '\n- '.join(wrong))
        print('امتحان سایت زنده: هر %d نشانی به مقصدش می‌رسد و همه‌ی صفحه‌های مقصد باز می‌شوند.' % len(MERGE))
        print('   با ریدایرکت ۳۰۱: %d، با صفحه‌ی انتقال (تا بارگذاری دوباره‌ی وب‌سرور): %d' % (perm, len(MERGE) - perm))
    except Exception as e:
        undo(pub)
        print('\nخطا: %s\n\nهمه‌چیز از پشتیبان به حالت قبل برگشت.' % e); return False
    print('\nتمام شد.')
    return True

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
