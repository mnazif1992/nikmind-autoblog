# ریدایرکت‌های ادغام ۴۴ مقاله روی nikmindclinic.com هنوز ۴۰۴ می‌دهند. این اسکریپت:
# ۱) علت را می‌سنجد (سرور، شبکه‌ی توزیع محتوا، کار کردن یا نکردن .htaccess) و چاپ می‌کند؛
# ۲) اگر خود سرور هم ۴۰۴ بدهد، برای هر مقاله یک صفحه‌ی کوچک انتقال می‌گذارد که فوراً به مقصد می‌برد
#    (meta refresh صفر ثانیه + canonical به مقصد + noindex)؛ گوگل این را مثل ریدایرکت دائمی دنبال می‌کند؛
# ۳) دوباره هر ۴۴ نشانی را امتحان می‌کند.
# با یوزر meysam:  python3 merge-44-stub.py      فایلی پاک نمی‌شود.
import json, os, re, socket, subprocess, sys, time
SITE = 'https://nikmindclinic.com'
HOST = 'nikmindclinic.com'
HOME = os.path.expanduser('~')
MERGE = json.loads(r'''{"adhd-in-children": "/blog/iva-2-attention-test/", "bipolar-disorder": "/services/psychiatry/", "coping-with-war-news": "/blog/coping-with-negative-news-in-crisis/", "depression": "/blog/hidden-depression-signs/", "dyslexia": "/blog/learning-disorders/", "eating-disorders-guide": "/services/individual-counseling/", "internet-overuse": "/blog/teen-phone-addiction/", "keys-to-achieving-goals": "/blog/psychology-of-achieving-goals/", "lessons-from-1403": "/blog/achieving-new-year-goals/", "life-skills": "/blog/personal-development-approaches/", "new-year-resolutions-mental-health": "/blog/achieving-new-year-goals/", "psychologist-vs-psychiatrist": "/services/psychiatry/", "schema-therapy": "/blog/therapy-approaches-in-psychology/", "talking-to-children-about-war": "/blog/effects-of-war-on-children-and-teens/", "war-stress-insomnia": "/blog/resilience-and-stress-in-wartime/", "preparing-mentally-for-immigration": "/services/immigration-psychology/", "vaginismus": "/services/sex-therapy/", "konkur-stress": "/blog/exam-stress/", "feeling-empty": "/blog/hidden-depression-signs/", "positive-parenting": "/blog/how-to-say-no-to-your-child/", "insomnia-and-anxiety": "/blog/anxiety-disorders/", "in-person-vs-online-therapy": "/blog/online-psychologist-consultation/", "dealing-with-teenage-lying": "/blog/parenting-teenagers/", "couples-therapy-sessions": "/services/couples-therapy/", "self-harm-in-teens-parents-guide": "/services/teen-counseling/", "health-anxiety": "/blog/anxiety-disorders/", "child-tantrums": "/blog/stubborn-child/", "sibling-rivalry": "/services/child-counseling/", "study-motivation": "/services/academic-counseling/", "midlife-crisis": "/services/individual-counseling/", "marital-boredom": "/blog/emotional-divorce/", "teen-depression": "/services/teen-counseling/", "psychological-erectile-dysfunction": "/services/sex-therapy/", "online-psychiatrist-visit": "/services/psychiatry/", "depression-therapist-west-tehran": "/blog/psychology-clinic-west-tehran/", "homesickness-after-immigration": "/services/immigration-psychology/", "loneliness": "/services/individual-counseling/", "blended-family": "/services/family-counseling/", "choosing-high-school-major": "/services/academic-counseling/", "phobias": "/blog/anxiety-disorders/", "tics-in-children": "/services/child-counseling/", "divorce-counseling": "/blog/life-after-divorce/", "mmpi-test": "/blog/psychological-tests/", "shy-teenager": "/blog/social-anxiety/"}''')

def pub():
    for p in (os.path.join(HOME, 'domains', HOST, 'public_html'), '/home/nikda2/domains/nikmindclinic.com/public_html'):
        if os.path.isdir(os.path.join(p, 'blog')): return os.path.realpath(p)

def curl(path, ip=None, head=False):
    cmd = ['curl', '-s', '-m', '20', '-o', '/dev/null', '-w', '%{http_code} %{redirect_url}']
    if head: cmd = ['curl', '-s', '-m', '20', '-I']
    if ip: cmd += ['-k', '--resolve', '%s:443:%s' % (HOST, ip)]
    r = subprocess.run(cmd + [SITE + path], capture_output=True, text=True)
    return r.stdout.strip()

def main():
    P = pub()
    if not P: print('پوشه‌ی سایت پیدا نشد'); return
    print('سایت:', P)
    # ---------- ۱) سنجش ----------
    h = curl('/blog/depression/', head=True)
    print('سرآیندهای پاسخ /blog/depression/:')
    for line in h.splitlines():
        if re.match(r'(HTTP/|server|x-cache|cf-|ar-|x-sid|via|age|cache-control|location)', line, re.I): print('   ', line)
    ips = set()
    try: ips.add(socket.gethostbyname(HOST))
    except Exception: pass
    try: ips |= set(subprocess.run(['hostname', '-I'], capture_output=True, text=True).stdout.split())
    except Exception: pass
    ips.add('127.0.0.1')
    origin = None
    for ip in sorted(ips):
        r = curl('/blog/depression/', ip)
        home = curl('/', ip)
        print('  مستقیم از %s: /blog/depression/ → %s  (صفحه‌ی اصلی: %s)' % (ip, r or '-', (home or '-')[:3]))
        if home.startswith('200') and origin is None: origin = (ip, r)
    ht = os.path.join(P, '.htaccess'); bt = os.path.join(P, 'blog', '.htaccess')
    print('  blog/.htaccess:', 'هست' if os.path.isfile(bt) else 'نیست')
    if os.path.isfile(bt):
        for i, l in enumerate(open(bt, encoding='utf-8', errors='replace').read().splitlines()[:12], 1): print('     %2d| %s' % (i, l))
    old = re.search(r'^RewriteRule \^([^\s/]+)/\?\$ (/blog/[a-z0-9-]+/) \[R=301', open(ht, encoding='utf-8').read(), re.M) if os.path.isfile(ht) else None
    if old:
        from urllib.parse import quote
        u = '/' + quote(old.group(1).replace('\\', '')) + '/'
        print('  یک ریدایرکت قدیمی وردپرس (%s): %s' % (old.group(2), curl(u)))
    if origin and origin[1].startswith('301'):
        print('\nخود سرور درست ریدایرکت می‌کند و ۴۰۴ از کش شبکه‌ی توزیع محتواست. صفحه‌ی انتقال لازم نیست؛ کش را باید پاک کرد.')
        return
    # ---------- ۲) صفحه‌ی انتقال ----------
    made = 0
    for s, d in MERGE.items():
        dirp = os.path.join(P, 'blog', s)
        f = os.path.join(dirp, 'index.html')
        if os.path.exists(f): continue
        os.makedirs(dirp, exist_ok=True)
        url = SITE + d
        open(f, 'w', encoding='utf-8').write(
            '<!DOCTYPE html><html lang="fa" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="robots" content="noindex, follow"><link rel="canonical" href="%s">'
            '<meta http-equiv="refresh" content="0; url=%s"><title>انتقال…</title>'
            '<script>location.replace("%s")</script></head>'
            '<body><p>این مطلب به <a href="%s">%s</a> منتقل شده است.</p></body></html>\n' % (url, d, d, d, url))
        made += 1
    print('\nصفحه‌ی انتقال ساخته شد: %d' % made)
    # ---------- ۳) امتحان دوباره ----------
    time.sleep(2)
    res = {}
    for s in MERGE:
        r = curl('/blog/%s/' % s)
        res[r[:3]] = res.get(r[:3], 0) + 1
    print('پاسخ ۴۴ نشانی حالا: ' + '، '.join('%s: %d' % kv for kv in sorted(res.items())))
    print('\nتمام شد.')

if __name__ == '__main__':
    main()
