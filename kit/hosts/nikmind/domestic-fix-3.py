#!/usr/bin/env python3
"""nikmindclinic.com — step 2 of the open items (1405-09-16).

Usage:  python3 nik-fix-3.py ~/domains/nikmindclinic.com/public_html ~/backups

  1. Dr. Nikdanesh's Person schema gets the same @id as on iranian.nikmindclinic.com, plus his Doctoreto and Nobat profiles.
  2. .htaccess: the two articles for Iranians abroad are redirected with RedirectMatch (the blog folder has its own
     rewrite rules, so the RewriteRule from step 1 never ran there).
  3. Nik-Negar's article template and the page sources in ~/nm-dom get the same changes as the site
     (privacy link in the footer, no review count, 45-minute sessions, Dr. Nikdanesh's @id), so new articles match.
  4. Every JPG/PNG the site uses becomes WebP (same name, .webp next to the original; originals are kept),
     and every reference to it is switched. Favicons and the apple-touch icon stay PNG.
Everything it changes is backed up first; the new .webp files are listed in a file next to the backup.
Running it again changes nothing.
"""
import io, json, os, re, site, subprocess, sys, tarfile, time, importlib
from urllib.parse import unquote

if len(sys.argv) != 3:
    sys.exit("usage: python3 nik-fix-3.py /path/to/public_html /path/to/backups")
DOC, BK = sys.argv[1].rstrip("/"), sys.argv[2].rstrip("/")
if not os.path.isfile(os.path.join(DOC, "therapists", "meysam-nikdanesh", "index.html")) or os.path.isdir(os.path.join(DOC, "afghan")):
    sys.exit(f"STOP: {DOC} doesn't look like the nikmindclinic.com folder. Nothing was changed.")
os.makedirs(BK, exist_ok=True)
HOME = os.path.expanduser("~")
ZW = "‌"
NEW_PID = "https://iranian.nikmindclinic.com/en/therapists/meysam-nikdanesh/#person"
OLD_PID = "https://nikmindclinic.com/therapists/meysam-nikdanesh/#person"
NIK_SAMEAS = ["https://doctoreto.com/doctor/meysam-nikdanesh/ZxAzEN",
              "https://nobat.ir/doctor/%D8%AF%DA%A9%D8%AA%D8%B1-%D9%85%DB%8C%D8%AB%D9%85-%D9%86%DB%8C%DA%A9-%D8%AF%D8%A7%D9%86%D8%B4-%D8%AA%D9%87%D8%B1%D8%A7%D9%86/dr-nikmindclinic/"]
counts = {}
def bump(label, k=1, files=1):
    c = counts.setdefault(label, [0, 0]); c[0] += k; c[1] += files

# ---------- Pillow (for WebP) ----------
def get_pil():
    try:
        from PIL import Image, features
        return Image if features.check("webp") else None
    except Exception:
        pass
    print("Installing Pillow for WebP (one time, in your own user folder)...")
    cmd = [sys.executable, "-m", "pip", "install", "--user", "--quiet", "--disable-pip-version-check", "Pillow"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 and "No module named pip" in (r.stderr or ""):
        subprocess.run([sys.executable, "-m", "ensurepip", "--user"], capture_output=True, text=True)
        r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("  ! Pillow could not be installed:", (r.stderr or r.stdout).strip().splitlines()[-1:] or "unknown error")
        return None
    site.addsitedir(site.getusersitepackages()); importlib.invalidate_caches()
    try:
        from PIL import Image, features
        return Image if features.check("webp") else None
    except Exception as e:
        print("  ! Pillow installed but could not be loaded:", e)
        return None

# ---------- read ----------
TEXT_EXT = (".html", ".htm", ".js", ".json", ".txt", ".xml", ".css")
def read_tree(root, skip_backup=True):
    out = {}
    for r, dirs, fns in os.walk(root):
        dirs[:] = [d for d in dirs if not (skip_backup and "backup" in d.lower()) and not (r == DOC and d == "_data")]
        for fn in fns:
            if fn.endswith(TEXT_EXT):
                p = os.path.join(r, fn)
                try:
                    with open(p, encoding="utf-8") as f:
                        out[p] = f.read()
                except (UnicodeDecodeError, OSError):
                    pass
    return out

files = read_tree(DOC)
for extra in [os.path.join(HOME, "niknegar", "templates"), os.path.join(HOME, "nm-dom")]:
    if os.path.isdir(extra):
        files.update(read_tree(extra))
orig = dict(files)

# ---------- 1: Person schema ----------
np_ = os.path.join(DOC, "therapists", "meysam-nikdanesh", "index.html")
def fix_person(m):
    body = m.group(2)
    try:
        j = json.loads(body)
    except ValueError:
        return m.group(0)
    if not (isinstance(j, dict) and j.get("@type") == "Person"):
        return m.group(0)
    ch = False
    if j.get("@id") != NEW_PID:
        j = {k: v for k, v in [("@context", j.get("@context")), ("@type", "Person"), ("@id", NEW_PID)] if v} | {k: v for k, v in j.items() if k not in ("@context", "@type", "@id")}
        ch = True
    sa = j.get("sameAs") or []
    add = [u for u in NIK_SAMEAS if u not in sa]
    if add:
        j["sameAs"] = sa + add; ch = True
    if not ch:
        return m.group(0)
    bump("اسکیمای دکتر نیک" + ZW + "دانش (@id و دکترتو و نوبت)")
    return m.group(1) + json.dumps(j, ensure_ascii=False, separators=(",", ":")) + m.group(3)
files[np_] = re.sub(r'(<script type="application/ld\+json">)((?:(?!</script>)[\s\S])*?"@type":"Person"(?:(?!</script>)[\s\S])*?)(</script>)', fix_person, files[np_])

# ---------- 3: templates and page sources ----------
N = r"[0-9۰-۹](?:[0-9۰-۹]|[,٬](?=[0-9۰-۹]{3}))*"
R = r"[0-5۰-۵][.٫][0-9۰-۹]"
RULES = [(re.compile(r"بین\s*(?:45|۴۵)\s*تا\s*(?:60|۶۰)\s*دقیقه"), "۴۵ دقیقه"),
         (re.compile(r"(" + R + r")\s*·\s*" + N + r"\s*نظر(?:\s+واقعی)?\s+در\s+گوگل"), r"\1 در گوگل"),
         (re.compile(r"از\s*" + N + r"\s*نظر(?:\s+واقعی)?\s+در\s+گوگل"), "در گوگل"),
         (re.compile(r"(?<![0-9۰-۹.٫])" + N + r"\s*\+?\s*نظر(?:\s+واقعی)?\s+در\s+گوگل"), "در گوگل"),
         (re.compile(re.escape(OLD_PID)), NEW_PID)]
RULES_LI = '<li><a href="/rules/">آیین' + ZW + 'نامه' + ZW + 'ی کلینیک</a></li>'
PRIV_LI = '<li><a href="/privacy/">حریم خصوصی</a></li>'
for p in list(files):
    if p.startswith(DOC + os.sep):
        continue
    t = files[p]
    for rx, rep in RULES:
        t = rx.sub(rep, t)
    if p.endswith((".html", ".htm")) and RULES_LI in t and 'href="/privacy/"' not in t:
        t = t.replace(RULES_LI, RULES_LI + "\n        " + PRIV_LI, 1)
    if t != files[p]:
        files[p] = t
        bump("قالب نیک" + ZW + "نگار و منبع صفحه" + ZW + "ها")

# ---------- 2: .htaccess ----------
HT = os.path.join(DOC, ".htaccess")
ht_old = open(HT, encoding="utf-8").read() if os.path.exists(HT) else ""
ht_new = ht_old
RM = "RedirectMatch 301 ^/blog/online-therapy-(turkey|europe)/?$ https://iranian.nikmindclinic.com/blog/online-therapy-$1/"
if RM not in ht_old:
    ht_new = re.sub(r"RewriteRule \^blog/online-therapy-(?:turkey|europe)/\?\$ [^\n]*\n", "", ht_new)
    if "# END nikmind-fix-2" in ht_new:
        ht_new = ht_new.replace("# END nikmind-fix-2", RM + "\n# END nikmind-fix-2", 1)
    else:
        ht_new = "# BEGIN nikmind-fix-3\n" + RM + "\n# END nikmind-fix-3\n\n" + ht_new

# ---------- 4: WebP ----------
REF = re.compile(r"""(?:https?:)?(?://(?:www\.)?nikmindclinic\.com)?(/(?!/)[^"'()\s<>]+?\.(?:jpe?g|png))(?=[?#"'()\s<>,&\\])""", re.I)
ICON = re.compile(r"""<link[^>]+rel=["'](?:shortcut icon|icon|apple-touch-icon(?:-precomposed)?)["'][^>]*>|<meta[^>]+msapplication[^>]*>""", re.I)
new_webp, failed = [], []
Image = get_pil()
if Image is None:
    print("  ! WebP step skipped: no image library. Everything else was done.")
else:
    targets = {}
    for p, t in files.items():
        for m in REF.finditer(t):
            path = m.group(1)
            fs = os.path.join(DOC, unquote(path.split("?")[0]).lstrip("/"))
            if os.path.isfile(fs):
                targets[path] = fs
    print(f"Converting {len(targets)} images to WebP...")
    ok = {}
    for path, fs in sorted(targets.items()):
        out = os.path.splitext(fs)[0] + ".webp"
        if os.path.exists(out):
            ok[path] = True
            continue
        try:
            with Image.open(fs) as im:
                im.load()
                if im.mode not in ("RGB", "RGBA"):
                    im = im.convert("RGBA" if ("A" in im.mode or "transparency" in im.info) else "RGB")
                im.save(out, "WEBP", quality=82, method=4)
            os.chmod(out, os.stat(fs).st_mode & 0o777)
            new_webp.append(out)
            ok[path] = True
        except Exception as e:
            failed.append(f"{path}: {e}")
    def swap(t):
        keep = {}
        def hide(m):
            k = f"\x00{len(keep)}\x00"; keep[k] = m.group(0); return k
        t2 = ICON.sub(hide, t)
        n = 0
        def rep(m):
            nonlocal n
            if not ok.get(m.group(1)):
                return m.group(0)
            n += 1
            return re.sub(r"\.(?:jpe?g|png)$", ".webp", m.group(0), flags=re.I)
        t2 = REF.sub(rep, t2)
        for k, v in keep.items():
            t2 = t2.replace(k, v)
        return t2, n
    for p in list(files):
        t2, n = swap(files[p])
        if n:
            files[p] = t2
            bump("ارجاع عکس به WebP", n)

# ---------- write ----------
changed = [p for p in files if files[p] != orig.get(p)]
if not changed and ht_new == ht_old and not new_webp:
    print("Nothing to change: everything is already done.")
else:
    stamp = time.strftime("%Y-%m-%d-%H%M%S")
    bk_path = os.path.join(BK, f"before-fix3-{stamp}.tar.gz")
    with tarfile.open(bk_path, "w:gz") as tar:
        def add(name, data):
            info = tarfile.TarInfo(name); b = data.encode("utf-8"); info.size = len(b); info.mtime = int(time.time())
            tar.addfile(info, io.BytesIO(b))
        for p in changed:
            add(os.path.relpath(p, HOME), orig[p])          # paths are relative to your home folder
        if ht_new != ht_old:
            add(os.path.relpath(HT, HOME), ht_old)
    with open(os.path.join(BK, f"fix3-new-webp-{stamp}.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(new_webp) + ("\n" if new_webp else ""))
    for p in changed:
        with open(p, "w", encoding="utf-8") as f:
            f.write(files[p])
    if ht_new != ht_old:
        with open(HT, "w", encoding="utf-8") as f:
            f.write(ht_new)
    print(f"Backup of {len(changed) + (ht_new != ht_old)} files: {bk_path}")
    print(f"New WebP files: {len(new_webp)} (list: {os.path.join(BK, f'fix3-new-webp-{stamp}.txt')})")
    print("\nChanges (replacements / files):")
    for label, (k, nf) in counts.items():
        print(f"  {k:5d} / {nf:3d}  {label}")
    print(f"  .htaccess: {'updated' if ht_new != ht_old else 'already done'}")
    print(f"\nFiles changed: {len(changed)}")
if failed:
    print(f"\nImages that could not be converted ({len(failed)}), references left as they were:")
    for x in failed[:20]:
        print("  ", x)
left = sum(len([m for m in REF.finditer(ICON.sub("", t))]) for p, t in files.items() if p.startswith(DOC + os.sep))
print(f"\nJPG/PNG references still in the site (missing files or icons excluded): {left}")
print("Done.")
