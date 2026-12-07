#!/usr/bin/env python3
"""nikmindclinic.com — step 1 of the open items from the plan documents (1405-09-16).

Usage:  python3 nik-fix-2.py ~/domains/nikmindclinic.com/public_html ~/backups

What it does (every change is backed up first; running it again changes nothing):
  1. Session length: «بین ۴۵ تا ۶۰ دقیقه» -> «۴۵ دقیقه».
  2. Google reviews: only the rating stays («۴.۹ در گوگل»), the review count is removed.
  3. Dr. Nikdanesh's schema @id becomes the same as on iranian.nikmindclinic.com, and his
     Doctoreto and Nobat profiles are added to sameAs.
  4. Therapist carousels and the /therapists/ list follow the same order as iranian.nikmindclinic.com.
  5. New page /privacy/ (made from the /rules/ page), a footer link to it on every page, and a sitemap entry.
  6. .htaccess: llms.txt is served as UTF-8, and two articles for Iranians abroad go (301) to iranian.nikmindclinic.com.
  7. New file llms-full.txt (llms.txt plus the full text of the main pages).
  8. Prints a short check of the server (image tools for the WebP step, Nik-Negar templates).
"""
import html, io, json, os, re, shutil, subprocess, sys, tarfile, time
from html.parser import HTMLParser

if len(sys.argv) != 3:
    sys.exit("usage: python3 nik-fix-2.py /path/to/public_html /path/to/backups")
DOC, BK = sys.argv[1].rstrip("/"), sys.argv[2].rstrip("/")
if not os.path.isfile(os.path.join(DOC, "therapists", "meysam-nikdanesh", "index.html")) or os.path.isdir(os.path.join(DOC, "afghan")):
    sys.exit(f"STOP: {DOC} doesn't look like the nikmindclinic.com folder. Nothing was changed.")
os.makedirs(BK, exist_ok=True)
SITE = "https://nikmindclinic.com"
ZW = "‌"

ORDER = ["meysam-nikdanesh", "saeedeh-izadi", "mahsa-naseri", "zahra-rezazadeh", "arman-khazaei", "sareh-askari",
         "mohammad-ghazanfari", "sadaf-mafhoom", "mina-ansari", "ali-nazemzadeh", "zeinab-nikdanesh", "fatemeh-shabani",
         "negin-milani", "aliakbar-askari", "fatemeh-abazari", "mohammad-farhoudimanesh", "fariba-kamali", "yousef-asmari",
         "zahra-asl-soleimani", "hani-rahimi", "hadis-negahdari", "farnaz-sharifi", "mohammadreza-mohseni", "azin-fathi",
         "farimah-farhangi", "nazanin-mirzakhani", "nima-khazri", "mohammadhossein-farvardin", "atefeh-mohammadi",
         "mohammadreza-daroonparvar", "elham-shariati", "mahsa-gholizadeh", "farimah-zare", "maryam-fadaei",
         "zahra-ghasemi", "parinaz-ebrahimi", "arya-amini"]
RANK = {s: i for i, s in enumerate(ORDER)}

OLD_PID = SITE + "/therapists/meysam-nikdanesh/#person"
NEW_PID = "https://iranian.nikmindclinic.com/en/therapists/meysam-nikdanesh/#person"
NIK_SAMEAS = ["https://doctoreto.com/doctor/meysam-nikdanesh/ZxAzEN",
              "https://nobat.ir/doctor/%D8%AF%DA%A9%D8%AA%D8%B1-%D9%85%DB%8C%D8%AB%D9%85-%D9%86%DB%8C%DA%A9-%D8%AF%D8%A7%D9%86%D8%B4-%D8%AA%D9%87%D8%B1%D8%A7%D9%86/dr-nikmindclinic/"]

N = r"[0-9۰-۹](?:[0-9۰-۹]|[,٬](?=[0-9۰-۹]{3}))*"
R = r"[0-5۰-۵][.٫][0-9۰-۹]"
RULES = [
    ("مدت جلسه ۴۵ دقیقه", re.compile(r"بین\s*(?:45|۴۵)\s*تا\s*(?:60|۶۰)\s*دقیقه"), "۴۵ دقیقه"),
    ("تعداد نظرها: «۴.۹ · ۱۵۶ نظر در گوگل»", re.compile(r"(" + R + r")\s*·\s*" + N + r"\s*نظر(?:\s+واقعی)?\s+در\s+گوگل"), r"\1 در گوگل"),
    ("تعداد نظرها: «از ۱۵۶ نظر واقعی در گوگل»", re.compile(r"از\s*" + N + r"\s*نظر(?:\s+واقعی)?\s+در\s+گوگل"), "در گوگل"),
    ("تعداد نظرها: «۱۵۶ نظر در گوگل»", re.compile(r"(?<![0-9۰-۹.٫])" + N + r"\s*\+?\s*نظر(?:\s+واقعی)?\s+در\s+گوگل"), "در گوگل"),
    ("شناسه‌ی دکتر نیک‌دانش در اسکیما", re.compile(re.escape(OLD_PID)), NEW_PID),
]
counts = {l: [0, 0] for l, _, _ in RULES}
for extra in ["پیوند حریم خصوصی در فوتر", "ترتیب درمانگرها", "ترتیب فهرست درمانگرها در اسکیما", "پروفایل‌های دکترتو و نوبت"]:
    counts[extra] = [0, 0]

def bump(label, k=1):
    counts[label][0] += k
    counts[label][1] += 1

# ---------- read the site ----------
EXTS = (".html", ".htm", ".js", ".json", ".txt", ".xml")
files = {}
for root, dirs, fns in os.walk(DOC):
    dirs[:] = [d for d in dirs if "backup" not in d.lower() and not (root == DOC and d == "_data")]
    for fn in fns:
        if fn.endswith(EXTS):
            p = os.path.join(root, fn)
            try:
                with open(p, encoding="utf-8") as f:
                    files[p] = f.read()
            except (UnicodeDecodeError, OSError):
                pass
orig = dict(files)

# ---------- 1-3: text rules ----------
for p, t in files.items():
    for label, rx, rep in RULES:
        t, k = rx.subn(rep, t)
        if k:
            bump(label, k)
    files[p] = t

# ---------- 5a: footer link ----------
RULES_LI = '<li><a href="/rules/">آیین' + ZW + 'نامه' + ZW + 'ی کلینیک</a></li>'
PRIV_LI = '<li><a href="/privacy/">حریم خصوصی</a></li>'
for p, t in files.items():
    if p.endswith((".html", ".htm")) and RULES_LI in t and 'href="/privacy/"' not in t:
        files[p] = t.replace(RULES_LI, RULES_LI + "\n        " + PRIV_LI, 1)
        bump("پیوند حریم خصوصی در فوتر")

# ---------- 4: therapist order ----------
CARD = re.compile(r'<a class="dir-card" href="/therapists/([^/"]+)/"[\s\S]*?</a>')
def reorder_runs(t):
    cards = list(CARD.finditer(t))
    runs, cur = [], []
    for m in cards:
        if cur and t[cur[-1].end():m.start()].strip() == "":
            cur.append(m)
        else:
            if cur: runs.append(cur)
            cur = [m]
    if cur: runs.append(cur)
    changed = 0
    for run in reversed(runs):
        if len(run) < 10:
            continue
        seps = [t[run[i].end():run[i + 1].start()] for i in range(len(run) - 1)]
        blocks = [m.group(0) for m in run]
        slugs = [m.group(1) for m in run]
        order = sorted(range(len(run)), key=lambda i: (RANK.get(slugs[i], 10_000), i))
        if order == list(range(len(run))):
            continue
        new = blocks[order[0]] + "".join(seps[i] + blocks[order[i + 1]] for i in range(len(run) - 1))
        t = t[:run[0].start()] + new + t[run[-1].end():]
        changed += 1
    return t, changed

for p, t in files.items():
    if p.endswith((".html", ".htm")) and 'class="dir-card"' in t:
        t2, k = reorder_runs(t)
        if k:
            files[p] = t2
            bump("ترتیب درمانگرها", k)

def reorder_itemlist(t):
    def fix(m):
        try:
            j = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        objs = j.get("@graph", [j]) if isinstance(j, dict) else []
        done = False
        for o in objs:
            if isinstance(o, dict) and o.get("@type") == "ItemList" and isinstance(o.get("itemListElement"), list):
                items = o["itemListElement"]
                slug = lambda it: (re.search(r"/therapists/([^/]+)/", str(it.get("url") or it.get("item") or "")) or [None, ""])[1]
                if not all(slug(it) for it in items):
                    continue
                new = sorted(items, key=lambda it: (RANK.get(slug(it), 10_000), it.get("position", 0)))
                if [slug(x) for x in new] != [slug(x) for x in items]:
                    for i, it in enumerate(new, 1):
                        it["position"] = i
                    o["itemListElement"] = new
                    done = True
        if not done:
            return m.group(0)
        return m.group(1) + json.dumps(j, ensure_ascii=False, separators=(",", ":")) + m.group(3)
    return re.subn(r'(<script type="application/ld\+json">)((?:(?!</script>)[\s\S])*?"ItemList"(?:(?!</script>)[\s\S])*?)(</script>)', fix, t)

tp = os.path.join(DOC, "therapists", "index.html")
if tp in files:
    t2, k = reorder_itemlist(files[tp])
    if t2 != files[tp]:
        files[tp] = t2
        bump("ترتیب فهرست درمانگرها در اسکیما")

# ---------- 3b: Doctoreto and Nobat in Dr. Nikdanesh's sameAs ----------
np_ = os.path.join(DOC, "therapists", "meysam-nikdanesh", "index.html")
t = files[np_]
if "doctoreto.com/doctor/meysam-nikdanesh" not in t:
    i = t.find('"@id":"' + NEW_PID + '"')
    if i < 0:
        i = t.find('"@type":"Person"')
    j = t.find('"sameAs":[', i) if i >= 0 else -1
    if i >= 0 and 0 <= j - i < 6000:
        ins = "".join('"' + u + '",' for u in NIK_SAMEAS)
        files[np_] = t[:j + 10] + ins + t[j + 10:]
        bump("پروفایل‌های دکترتو و نوبت")
    else:
        print("  ! Dr. Nikdanesh's sameAs list was not found; Doctoreto and Nobat were not added")

# ---------- 5b: /privacy/ page ----------
PRIV_DIR = os.path.join(DOC, "privacy")
PRIV = os.path.join(PRIV_DIR, "index.html")
new_files = {}
if not os.path.exists(PRIV):
    tpl = files.get(os.path.join(DOC, "rules", "index.html"))
    if not tpl:
        print("  ! /rules/ page not found; /privacy/ was not made")
    else:
        ti = "حریم خصوصی و رازداری | نیک" + ZW + "مایند"
        de = ("حریم خصوصی در کلینیک نیک" + ZW + "مایند: جلسه" + ZW + "ها ضبط نمی" + ZW + "شوند، یادداشت" + ZW
              + "ها فقط در اختیار درمانگر خودتان است، و رازداری فقط در موارد خطر جدی شکسته می" + ZW + "شود.")
        P = lambda s: "<p>" + s + "</p>"
        UL = lambda items: "<ul>" + "".join("<li>" + x + "</li>" for x in items) + "</ul>"
        body = "".join([
            '<p><small>آخرین به' + ZW + 'روزرسانی: آذر ۱۴۰۵</small></p>',
            P("آنچه در جلسه می" + ZW + "گویید بین شما و درمانگرتان می" + ZW + "ماند. این صفحه توضیح می" + ZW + "دهد چه اطلاعاتی از شما داریم، کجا می" + ZW + "ماند و چه کسی آن را می" + ZW + "بیند."),
            '<h2 id="sessions">جلسه' + ZW + 'ها</h2>',
            UL(["جلسه" + ZW + "ها ضبط نمی" + ZW + "شوند؛ نه صدا، نه تصویر.",
                "جلسه" + ZW + "های آنلاین روی Google Meet و با لینکی برگزار می" + ZW + "شوند که فقط برای شما و درمانگرتان فرستاده می" + ZW + "شود. بهتر است از جایی وصل شوید که کسی صدایتان را نشنود."]),
            '<h2 id="records">پرونده و یادداشت' + ZW + 'ها</h2>',
            UL(["درمانگر برای پیگیری درمان یادداشت برمی" + ZW + "دارد. این یادداشت" + ZW + "ها محرمانه نگه داشته می" + ZW + "شوند و فقط در اختیار درمانگر خودتان است.",
                "اگر مسیریابی درمان داشته" + ZW + "اید، خلاصه" + ZW + "ی آن فقط به درمانگری داده می" + ZW + "شود که به او ارجاع شده" + ZW + "اید.",
                "پرونده تا ۱ سال بعد از آخرین جلسه نگه داشته و بعد از بین برده می" + ZW + "شود. اگر بخواهید زودتر پاک شود، به ما پیام بدهید تا پاکش کنیم؛ مگر اینکه برای پاسخ به یک شکایت یا الزام قانونی لازم باشد بماند، که در این صورت دلیلش را به شما می" + ZW + "گوییم."]),
            '<h2 id="limits">چه وقت رازداری شکسته می' + ZW + 'شود</h2>',
            P("طبق اصول اخلاق حرفه" + ZW + "ای سازمان نظام روانشناسی، بدون اجازه" + ZW + "ی شما چیزی به کسی گفته نمی" + ZW + "شود، جز در این موارد:"),
            UL(["خطر جدی و فوری برای جان خودتان یا دیگران. در این حالت فقط همان" + ZW + "قدر که برای حفظ امنیت لازم است، با کسانی که می" + ZW + "توانند کمک کنند در میان گذاشته می" + ZW + "شود.",
                "نشانه" + ZW + "ی آزار یا آسیب جدی به یک کودک.",
                "دستور کتبی مرجع قضایی."]),
            '<h2 id="minors">مراجعان زیر ۱۸ سال</h2>',
            P("والدین در جریان کلیات روند درمان و هر موضوعی که به امنیت فرزندشان مربوط است قرار می" + ZW + "گیرند. جزئیات حرف" + ZW + "های نوجوان در جلسه، جز در موارد خطر، بدون رضایت خودش به والدین گفته نمی" + ZW + "شود. این قاعده در جلسه" + ZW + "ی اول برای هر دو طرف توضیح داده می" + ZW + "شود."),
            '<h2 id="reception">پذیرش، پیام' + ZW + 'ها و پرداخت</h2>',
            UL(["تیم پذیرش فقط نام، راه تماس، نوبت" + ZW + "ها و وضعیت پرداخت شما را می" + ZW + "بیند و به یادداشت" + ZW + "های جلسه دسترسی ندارد.",
                "پیام" + ZW + "های واتس" + ZW + "اپ و تلگرام فقط برای هماهنگی نوبت و ارجاع به درمانگر مناسب استفاده می" + ZW + "شوند.",
                "ما شماره" + ZW + "ی کارت یا اطلاعات حساب بانکی شما را نگه نمی" + ZW + "داریم. پرداخت" + ZW + "های آنلاین را خود سرویس پرداخت انجام می" + ZW + "دهد."]),
            '<h2 id="site">سایت</h2>',
            P("سایت برای شمارش بازدیدها از ابزار آماری گوگل استفاده می" + ZW + "کند. اطلاعاتی که در فرم رزرو می" + ZW + "نویسید فقط برای تماس با شما، هماهنگی جلسه و پیدا کردن درمانگر مناسب به کار می" + ZW + "رود."),
            P('پرسش یا درخواست پاک' + ZW + 'کردن اطلاعات: <a href="mailto:info@nikmindclinic.com">info@nikmindclinic.com</a>'),
            P('قاعده' + ZW + 'های رزرو، پرداخت و لغو جلسه در <a href="/rules/">آیین' + ZW + 'نامه' + ZW + 'ی کلینیک</a> آمده است.'),
        ])
        t = tpl
        old_title = re.search(r"<title>([^<]*)</title>", t).group(1)
        old_desc = re.search(r'<meta name="description" content="([^"]*)"', t).group(1)
        t = t.replace(old_title, ti).replace(old_desc, de)
        t = t.replace(SITE + "/rules/", SITE + "/privacy/")
        t = t.replace('"name":"آیین' + ZW + 'نامه"}', '"name":"حریم خصوصی"}')
        t = t.replace('<span aria-current="page">آیین' + ZW + 'نامه</span>', '<span aria-current="page">حریم خصوصی</span>')
        t = re.sub(r"<h1>[^<]*</h1>", "<h1>حریم خصوصی و رازداری</h1>", t, count=1)
        a = t.find('<div class="container svc-layout">')
        b = t.find('<aside class="svc-aside">', a)
        if a < 0 or b < 0:
            print("  ! /rules/ layout not as expected; /privacy/ was not made")
        else:
            a += len('<div class="container svc-layout">')
            t = t[:a] + '\n    <div>\n        <div class="prose">\n' + body + '\n        </div>\n    </div>\n    ' + t[b:]
            new_files[PRIV] = t
            files[PRIV] = t

sm = os.path.join(DOC, "sitemap.xml")
if sm in files and SITE + "/privacy/" not in files[sm]:
    files[sm] = files[sm].replace("</urlset>", "<url><loc>" + SITE + "/privacy/</loc><lastmod>" + time.strftime("%Y-%m-%d")
                                  + "</lastmod><priority>0.3</priority></url>\n</urlset>", 1)

ll = os.path.join(DOC, "llms.txt")
if ll in files and SITE + "/privacy/" not in files[ll]:
    files[ll] = files[ll].rstrip("\n") + ("\n\n## حریم خصوصی\n- [حریم خصوصی و رازداری](" + SITE + "/privacy/): جلسه" + ZW
                                         + "ها ضبط نمی" + ZW + "شوند، یادداشت" + ZW + "ها فقط در اختیار درمانگر است، و نگهداری پرونده تا ۱ سال بعد از آخرین جلسه.\n"
                                         + "- متن کامل صفحه" + ZW + "های اصلی: " + SITE + "/llms-full.txt\n")

# ---------- 6: .htaccess ----------
HT = os.path.join(DOC, ".htaccess")
ht_old = open(HT, encoding="utf-8").read() if os.path.exists(HT) else ""
ht_new = ht_old
if "# BEGIN nikmind-fix-2" not in ht_old:
    block = "\n".join([
        "# BEGIN nikmind-fix-2",
        "<IfModule mod_mime.c>",
        "AddCharset UTF-8 .txt",
        "</IfModule>",
        "<IfModule mod_rewrite.c>",
        "RewriteEngine On",
        "RewriteRule ^blog/online-therapy-turkey/?$ https://iranian.nikmindclinic.com/blog/online-therapy-turkey/ [R=301,L]",
        "RewriteRule ^blog/online-therapy-europe/?$ https://iranian.nikmindclinic.com/blog/online-therapy-europe/ [R=301,L]",
        "</IfModule>",
        "# END nikmind-fix-2",
        ""])
    ht_new = block + "\n" + ht_old

# ---------- 7: llms-full.txt ----------
class Text(HTMLParser):
    SKIP = {"script", "style", "svg", "nav", "form", "noscript", "button", "header", "footer", "aside"}
    BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "br", "tr", "div", "section"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip, self.inmain = [], 0, False
    def handle_starttag(self, tag, attrs):
        if tag == "main": self.inmain = True
        if tag in self.SKIP: self.skip += 1
        if tag in self.BLOCK: self.out.append("\n")
        if tag in ("h1", "h2", "h3") and not self.skip and self.inmain: self.out.append("#" * (int(tag[1]) + 1) + " ")
        if tag == "li" and not self.skip and self.inmain: self.out.append("- ")
    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip: self.skip -= 1
        if tag == "main": self.inmain = False
        if tag in self.BLOCK: self.out.append("\n")
        elif tag in ("span", "a", "b", "strong", "small", "em"): self.out.append(" ")
    def handle_data(self, d):
        if self.inmain and not self.skip: self.out.append(d)

def page_text(t):
    x = Text(); x.feed(t)
    s = "".join(x.out)
    s = re.sub(r"[ \t ]+", " ", s)
    s = re.sub(r"\n\s*\n+", "\n\n", s)
    return "\n".join(line.strip() for line in s.splitlines()).strip()

full_paths = ["", "therapy-matching/", "about/", "services/", "online-therapy/", "contact/", "licenses/", "rules/", "privacy/", "therapists/"]
full_paths += ["services/" + d + "/" for d in sorted(os.listdir(os.path.join(DOC, "services"))) if os.path.isfile(os.path.join(DOC, "services", d, "index.html"))] if os.path.isdir(os.path.join(DOC, "services")) else []
full_paths += ["therapists/" + s + "/" for s in ORDER if os.path.isfile(os.path.join(DOC, "therapists", s, "index.html"))]
parts = ["# کلینیک روانشناسی نیک" + ZW + "مایند — متن کامل صفحه" + ZW + "های اصلی",
         "", "> نسخه" + ZW + "ی کوتاه: " + SITE + "/llms.txt · ساخته" + ZW + "شده: " + time.strftime("%Y-%m-%d"), ""]
seen = set()
for rel in full_paths:
    if rel in seen: continue
    seen.add(rel)
    p = os.path.join(DOC, rel, "index.html")
    t = files.get(p)
    if not t: continue
    title = html.unescape((re.search(r"<title>([^<]*)</title>", t) or [None, rel])[1])
    parts += ["", "---", "", "## " + title, "آدرس: " + SITE + "/" + rel, "", page_text(t)]
full_txt = "\n".join(parts).strip() + "\n"
LF = os.path.join(DOC, "llms-full.txt")
old_full = open(LF, encoding="utf-8").read() if os.path.exists(LF) else None
# llms-full.txt is a generated file: it is rewritten on every run, but only counted as a change when its text changed
full_changed = old_full is None or re.sub(r"ساخته" + ZW + r"شده: [0-9-]+", "", old_full) != re.sub(r"ساخته" + ZW + r"شده: [0-9-]+", "", full_txt)

# ---------- write ----------
changed = [p for p in files if p not in new_files and files[p] != orig.get(p)]
if not changed and not new_files and ht_new == ht_old and not full_changed:
    print("Nothing to change: everything is already done.")
else:
    stamp = time.strftime("%Y-%m-%d-%H%M")
    bk_path = os.path.join(BK, f"before-fix2-{stamp}.tar.gz")
    with tarfile.open(bk_path, "w:gz") as tar:
        def add(rel, data):
            info = tarfile.TarInfo(rel); b = data.encode("utf-8"); info.size = len(b); info.mtime = int(time.time())
            tar.addfile(info, io.BytesIO(b))
        for p in changed:
            add(os.path.relpath(p, DOC), orig[p])
        if ht_new != ht_old and ht_old:
            add(".htaccess", ht_old)
        if full_changed and old_full is not None:
            add("llms-full.txt", old_full)
    print(f"Backup of {len(changed)} files: {bk_path}")
    print("New files (delete them to undo):", ", ".join(os.path.relpath(p, DOC) for p in new_files) or "none")
    for p in changed:
        with open(p, "w", encoding="utf-8") as f:
            f.write(files[p])
    for p, t in new_files.items():
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(t)
        shutil.copymode(os.path.join(DOC, "rules", "index.html"), p)
    if ht_new != ht_old:
        with open(HT, "w", encoding="utf-8") as f:
            f.write(ht_new)
    if full_changed:
        with open(LF, "w", encoding="utf-8") as f:
            f.write(full_txt)
        shutil.copymode(ll, LF) if os.path.exists(ll) else None

    print("\nChanges (replacements / files):")
    for label, (k, nf) in counts.items():
        print(f"  {k:5d} / {nf:3d}  {label}")
    print(f"  /privacy/: {'made' if new_files else 'already there'} · .htaccess: {'updated' if ht_new != ht_old else 'already done'}"
          f" · llms-full.txt: {len(full_txt)//1024} KB, {'written' if full_changed else 'unchanged'}")
    print(f"\nFiles changed: {len(changed)}")

# ---------- 8: server check for the next step ----------
print("\nServer check:")
print("  cwebp:", shutil.which("cwebp") or "not found")
try:
    from PIL import features
    print("  Pillow:", "WebP OK" if features.check("webp") else "installed, no WebP")
except Exception:
    print("  Pillow: not installed")
print("  python:", sys.version.split()[0])
imgs = [os.path.join(r, f) for r, d, fs in os.walk(DOC) for f in fs if f.lower().endswith((".jpg", ".jpeg", ".png")) and "backup" not in r.lower()]
print(f"  jpg/png files in the site: {len(imgs)} ({sum(os.path.getsize(p) for p in imgs)//1048576} MB)")
home = os.path.expanduser("~")
tpls = []
for r, d, fs in os.walk(home):
    d[:] = [x for x in d if x not in ("domains", "backups", "mail", ".cache", "node_modules", ".git") and not x.startswith(".trash")]
    for f in fs:
        if f.endswith((".html", ".php")):
            p = os.path.join(r, f)
            try:
                if RULES_LI in open(p, encoding="utf-8", errors="ignore").read():
                    tpls.append(p)
            except OSError:
                pass
print("  footer templates outside the site folder:", ", ".join(tpls) if tpls else "none")
print("\nDone.")
