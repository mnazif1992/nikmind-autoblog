# -*- coding: utf-8 -*-
# نام و عنوان دو درمانگر روی هر دو سایت نیک‌مایند (تصمیم ۴ دی ۱۴۰۵)
#   ۱) آرمان خزائی کاندیدای دکتراست: «دکتر» و «Dr.» از جلوی نامش برداشته می‌شود و سطر مدرکش روشن می‌شود.
#   ۲) دکتر صدف مفهوم زوج‌درمانگر هم هست: این عنوان و تخصص به پروفایل، کارت‌ها و داده‌های صفحه اضافه می‌شود.
#
# سرور آلمان:  sudo python3 names.py        هاست ایران:  python3 names.py
# خودش می‌فهمد روی کدام سرور است. اول همه‌چیز را در حافظه درست و بررسی می‌کند؛ اگر چیزی نخواند، به هیچ فایلی دست نمی‌زند.
# نسخه‌ی قبلی هر فایل در یک پشتیبان می‌ماند. اجرای دوباره چیزی را عوض نمی‌کند.
import glob, io, os, re, sys, tarfile, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', line_buffering=True)
Z = '\u200c'
ZOJ = 'زوج%sدرمانگر' % Z; ZT = 'زوج%sدرمانی' % Z
GER = '/home/mrnazif/domains/iranian.nikmindclinic.com/public_html'
HOME = os.path.expanduser('~')
IRN = [os.path.join(HOME, 'domains', 'nikmindclinic.com', 'public_html'), '/home/nikda2/domains/nikmindclinic.com/public_html']
EXT = ('.html', '.htm', '.js', '.json', '.txt')

def place():
    if os.environ.get('NN_PUB'): return os.environ['NN_PUB'], os.environ['NN_BK'], os.environ['NN_SITE'], []
    if os.path.isdir(GER): return GER, '/home/%s/nikmind-backups' % (os.environ.get('SUDO_USER') or 'meysam'), 'iranian', glob.glob('/home/mrnazif/*/templates')
    for p in IRN:
        if os.path.isdir(p): return os.path.realpath(p), os.path.join(HOME, 'nikmind-backups'), 'domestic', [os.path.join(HOME, 'niknegar', 'templates'), os.path.join(HOME, 'nm-dom')]
    return None, None, None, None

def role(m):
    """عنوان دکتر مفهوم: بعد از نامش و فقط اگر بینشان نام کس دیگری نباشد"""
    name, gap, r = m.groups()
    if 'ouples' in gap or 'hold a' in gap or '</a>' in gap: return m.group(0)
    en = r.startswith('PhD'); inline = gap in (' — ', ' (', '، ', ', ') or re.search(r'"r"\s*:', gap) or 'jobTitle' in gap
    return name + gap + r + ((', ' if en else '، ') if inline else ' · ') + ('Couples Therapist' if en else ZOJ)

def fix(t):
    if not re.search(r'خزائی|Khazaei|مفهوم|Mafhoom', t): return t
    # ---------- آرمان خزائی ----------
    t = re.sub(r'دکتر[ \u00a0%s]+آرمان[ \u00a0]+خزائی' % Z, 'آرمان خزائی', t)
    t = re.sub(r'\bDr\.?(?: |&nbsp;)Arman Khazaei', 'Arman Khazaei', t)
    t = t.replace('دکتری دانشجوی استعداد درخشان مقطع دکترای تخصصی روانشناسی بالینی دانشگاه آزاد',
                  'کاندیدای دکترای تخصصی روانشناسی بالینی (استعداد درخشان)، دانشگاه آزاد')
    # ---------- دکتر صدف مفهوم ----------
    t = t.replace('من دکتر صدف مفهوم هستم؛ دکترای روان%sشناسی سلامت. ' % Z, 'من دکتر صدف مفهوم هستم؛ دکترای روان%sشناسی سلامت و %s. ' % (Z, ZOJ))
    t = t.replace('I am Dr. Sadaf Mafhoom, and I hold a PhD in Health Psychology.', 'I am Dr. Sadaf Mafhoom, a couples therapist with a PhD in Health Psychology.')
    t = re.sub(r'(صدف مفهوم)(، |[^\u0621-\u064a\u066e-\u06d3]{0,500}?)(دکترای روانشناسی سلامت)(?!\s*[·،]\s*زوج)', role, t)
    t = re.sub(r'(Sadaf Mafhoom)((?:(?!Dr\.|</a>|</script>|slug:)[\s\S]){0,500}?)(PhD in Health Psychology)(?!\s*[·,]\s*Couples)', role, t)
    # برچسب‌های تخصص
    t = re.sub(r'(<h3>دکتر صدف مفهوم</h3>\s*<p class="role">[^<]*</p>\s*<div class="dir-specialties">)(?!<span>%s)' % ZT, r'\1<span>%s</span>' % ZT, t)
    t = re.sub(r'(<h3>Dr\. Sadaf Mafhoom</h3>\s*<p class="role">[^<]*</p>\s*<div class="dir-specialties">)(?!<span>Couples)', r'\1<span>Couples Therapy</span>', t)
    t = re.sub(r'(slug:\s*"sadaf-mafhoom"[^}]*?spec:\s*\[)(?="استرس)', r'\1"%s", ' % ZT, t)
    t = re.sub(r'(slug:\s*"sadaf-mafhoom"[^}]*?spec:\s*\[)(?="Stress)', r'\1"Couples Therapy", ', t)
    t = t.replace('<a class="dir-card" href="/therapists/sadaf-mafhoom/" data-groups="درمان فردی">', '<a class="dir-card" href="/therapists/sadaf-mafhoom/" data-groups="%s|درمان فردی">' % ZT)
    t = re.sub(r'(<h1>دکتر صدف مفهوم</h1>(?:(?!</section>|<h1)[\s\S]){0,900}?<div class="profile-meta">\s*<span class="chip">روانشناس سلامت</span>)(?!\s*<span class="chip">%s)' % ZOJ, r'\1<span class="chip">%s</span>' % ZOJ, t)
    t = re.sub(r'(<h1>Dr\. Sadaf Mafhoom</h1>(?:(?!</section>|<h1)[\s\S]){0,900}?<div class="profile-meta">\s*<span class="chip">Health Psychologist</span>)(?!\s*<span class="chip">Couples)', r'\1<span class="chip">Couples Therapist</span>', t)
    t = re.sub(r'(#### دکتر صدف مفهوم\s+[^\n]*\n\s*)(?=استرس و سلامت)', r'\1%s ' % ZT, t)
    return t

def problems(t):
    out = []
    if re.search(r'دکتر[ \u00a0%s]+آرمان|Dr\.?(?: |&nbsp;)Arman' % Z, t): out.append('«دکتر» هنوز جلوی نام آرمان خزائی هست')
    if fix(t) != t: out.append('اجرای دوباره باز چیزی را عوض می‌کند')
    if re.search(r'زوج%sدرمانگر\s*[·،]\s*زوج%sدرمانگر|Couples Therapist\s*[·,]\s*Couples Therapist' % (Z, Z), t): out.append('عنوان دو بار آمده')
    return out

def main():
    pub, bk, site, extra = place()
    if not pub: print('پوشه‌ی سایت پیدا نشد؛ به هیچ فایلی دست نزدم.'); return False
    print('سایت:', pub)
    todo, asis, bad = {}, [], []
    for base in [pub] + [x for x in extra if os.path.isdir(x)]:
        for d, dirs, fs in os.walk(base):
            dirs[:] = [x for x in dirs if 'backup' not in x.lower() and not x.startswith('.') and x not in ('_data', 'node_modules')]
            for f in fs:
                p = os.path.join(d, f)
                if not f.endswith(EXT + ('.php',)) or os.path.islink(p): continue
                try: old = open(p, encoding='utf-8', newline='').read()
                except (UnicodeDecodeError, OSError): continue
                new = fix(old)
                if new == old: continue
                if f.endswith('.php'): asis.append(os.path.relpath(p, base)); continue
                for w in problems(new): bad.append('%s: %s' % (os.path.relpath(p, base), w))
                try:
                    if f.endswith('.json'): import json; json.loads(new)
                    for m in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', new): import json; json.loads(m)
                except ValueError:
                    if all_ok(old): bad.append('%s: داده‌ی ساختاریافته خراب می‌شود' % os.path.relpath(p, base))
                todo[p] = (old, new)
    langs = [''] if site == 'domestic' else ['', 'en/']
    for l in langs:
        for s, want in (('arman-khazaei', None), ('sadaf-mafhoom', 'Couples Therapist' if l else ZOJ)):
            p = os.path.join(pub, l, 'therapists', s, 'index.html')
            if not os.path.isfile(p): bad.append('پروفایل پیدا نشد: /%stherapists/%s/' % (l, s)); continue
            t = todo[p][1] if p in todo else open(p, encoding='utf-8').read()
            if want:
                n = t[:t.find('</h1>') + 1500].count(want)
                if n < 4: bad.append('عنوان زوج‌درمانگر در پروفایل دکتر مفهوم کامل ننشست (/%s، %d)' % (l, n))
    if not todo and not bad: print('همه‌چیز از قبل درست است؛ کاری لازم نبود.'); return True
    if bad: print('\nمتوقف شد؛ هیچ فایلی عوض نشد:\n- ' + '\n- '.join(bad[:15])); return False
    os.makedirs(bk, exist_ok=True)
    tar = os.path.join(bk, 'before-names-%s.tar.gz' % time.strftime('%Y%m%d-%H%M%S'))
    with tarfile.open(tar, 'w:gz') as z:
        for p in todo: z.add(p)
    print('پشتیبان %d فایل: %s' % (len(todo), tar))
    for p, (_, new) in todo.items():
        with open(p, 'w', encoding='utf-8', newline='') as f: f.write(new)          # همان فایل: مالک و دسترسی عوض نمی‌شود
    both = lambda i, w: sum(x[i].count(w) for x in todo.values())
    print('فایل اصلاح‌شده: %d' % len(todo))
    print('«دکتر» از جلوی نام آرمان خزائی برداشته شد: %d فارسی، %d انگلیسی' % (both(0, 'دکتر آرمان خزائی'), both(0, 'Dr. Arman Khazaei')))
    print('عنوان زوج‌درمانگر برای دکتر مفهوم: %d فارسی، %d انگلیسی' % (both(1, ZOJ) - both(0, ZOJ), both(1, 'Couples Therapist') - both(0, 'Couples Therapist')))
    if asis: print('این فایل‌های برنامه هم این نام‌ها را دارند و دست نخوردند: ' + '، '.join(asis[:8]))
    print('\nتمام شد.')
    return True

def all_ok(t):
    import json
    try:
        for m in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', t): json.loads(m)
        return True
    except ValueError: return False

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
