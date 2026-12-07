#!/usr/bin/env python3
"""Make therapist names and titles the same everywhere on nikmindclinic.com (the clinic's domestic site),
the same table that was applied to iranian.nikmindclinic.com on 1405-09-16.

Usage:  python3 fix-names-domestic.py ~/domains/nikmindclinic.com/public_html ~/backups

- Looks at every .html .htm .js .json .txt .xml file under the site folder,
  except the /_data/ folder and PHP files (those are only reported, never changed).
- Before changing anything it puts the original of every file it will change into
  one backup archive. Running it a second time changes nothing.
"""
import io, os, re, sys, tarfile, time

if len(sys.argv) != 3:
    sys.exit("usage: python3 fix-names-domestic.py /path/to/public_html /path/to/backups")
DOC, BK = sys.argv[1].rstrip("/"), sys.argv[2].rstrip("/")
if not os.path.isfile(os.path.join(DOC, "therapists", "meysam-nikdanesh", "index.html")) or os.path.isdir(os.path.join(DOC, "afghan")):
    sys.exit(f"STOP: {DOC} doesn't look like the site folder. Nothing was changed.")
os.makedirs(BK, exist_ok=True)

ZW = "‌"  # half-space
RULES = [
    # (label, pattern, replacement)
    ("محمدرضا محسنی بدون «دکتر»", r"دکتر\s+محمدرضا\s+محسنی", "محمدرضا محسنی"),
    ("محسنی بدون «دکتر»", r"دکتر\s+محسنی", "محسنی"),
    ("Mohammadreza Mohseni without Dr.", r"Dr\.? Mohammadreza Mohseni", "Mohammadreza Mohseni"),
    ("Dr. Mahsa Naseri", r"(?<!Dr\. )(?<!Dr )Mahsa Naseri", "Dr. Mahsa Naseri"),
    ("دکتر مهسا ناصری", r"(?<!دکتر )مهسا ناصری", "دکتر مهسا ناصری"),
    ("دکتر سعیده ایزدی", r"(?<!دکتر )سعیده ایزدی", "دکتر سعیده ایزدی"),
    ("Dr. Saeedeh Izadi", r"(?<!Dr\. )(?<!Dr )Saeedeh Izadi", "Dr. Saeedeh Izadi"),
    ("Nikdanesh English title", r"PhD in Clinical Psychology · Couples Therapist", "Clinical Psychologist · Couples Therapist"),
    ("institute name (en, order)", r"Iran University of Medical Sciences \(Tehran Psychiatric Institute\)",
     "Tehran Institute of Psychiatry, Iran University of Medical Sciences"),
    ("institute name (en)", r"Tehran Psychiatric Institute", "Tehran Institute of Psychiatry"),
    ("institute order (en)", r"Iran University of Medical Sciences, Tehran Institute of Psychiatry",
     "Tehran Institute of Psychiatry, Iran University of Medical Sciences"),
    ("ترتیب نام انستیتو", "دانشگاه علوم پزشکی ایران\\s*،\\s*انستیتو روان" + ZW + "?پزشکی تهران",
     "انستیتو روانپزشکی تهران، دانشگاه علوم پزشکی ایران"),
    ("انستیتو روانپزشکی بدون نیم‌فاصله", "انستیتو روان" + ZW + "پزشکی", "انستیتو روانپزشکی"),
    ("روانشناسی مهاجرت بدون نیم‌فاصله", "روان" + ZW + "شناسی مهاجرت", "روانشناسی مهاجرت"),
    # sex therapy on Dr. Nikdanesh's profile: the chip on the page and the same list in the page data
    ("سکس‌تراپی (برچسب پروفایل)",
     r'(<span class="chip">زوج' + ZW + r'درمانگر</span>)(\s*)(<span class="chip">۱۲ سال تجربه' + ZW + r'ی بالینی</span>)',
     r'\1\2<span class="chip">سکس' + ZW + r'تراپی</span>\2\3'),
    ("سکس‌تراپی (داده‌ی پروفایل)",
     r'"زوج' + ZW + r'درمانگر", "۱۲ سال تجربه' + ZW + r'ی بالینی"',
     '"زوج' + ZW + 'درمانگر", "سکس' + ZW + 'تراپی", "۱۲ سال تجربه' + ZW + 'ی بالینی"'),
    ("Sex therapy (profile chip)",
     r'(<span class="chip">Couples therapist</span>)(\s*)(<span class="chip">12 years of clinical experience</span>)',
     r'\1\2<span class="chip">Sex therapy</span>\2\3'),
    ("Sex therapy (profile data)",
     r'"Couples therapist", "12 years of clinical experience"',
     '"Couples therapist", "Sex therapy", "12 years of clinical experience"'),
]
RULES = [(l, re.compile(p), r) for l, p, r in RULES]

PROFILE_LINKS = {}  # the domestic site gets no links to the LGBTQ+ section

EXTS = (".html", ".htm", ".js", ".json", ".txt", ".xml")
changes, counts, report_only = {}, {l: [0, 0] for l, _, _ in RULES}, []
for root, dirs, files in os.walk(DOC):
    rel_root = os.path.relpath(root, DOC)
    dirs[:] = [d for d in dirs if "backup" not in d.lower()]  # old copies are left as they are
    skip_data = rel_root.split(os.sep)[0] == "_data"
    for fn in files:
        p = os.path.join(root, fn)
        rel = os.path.relpath(p, DOC)
        if not (fn.endswith(EXTS) or fn.endswith(".php")):
            continue
        try:
            with open(p, encoding="utf-8") as f:
                old = f.read()
        except (UnicodeDecodeError, OSError):
            continue
        if skip_data or fn.endswith(".php"):
            n = sum(len(rx.findall(old)) for _, rx, _ in RULES)
            if n:
                report_only.append((rel, n))
            continue
        new = old
        for label, rx, rep in RULES:
            new, k = rx.subn(rep, new)
            if k:
                counts[label][0] += k
                counts[label][1] += 1
        if rel in PROFILE_LINKS and 'data-lgbtq="profile"' not in new:
            anchor, para = PROFILE_LINKS[rel]
            if new.count(anchor) == 1:
                new = new.replace(anchor, anchor + para)
            else:
                print(f"  ! {rel}: profile link not added (anchor found {new.count(anchor)} times)")
        if new != old:
            changes[p] = (old, new)

if not changes:
    print("Nothing to change: everything is already consistent.")
    sys.exit(0)

stamp = time.strftime("%Y-%m-%d-%H%M")
bk_path = os.path.join(BK, f"before-names-{stamp}.tar.gz")
with tarfile.open(bk_path, "w:gz") as tar:
    for p, (old, _) in changes.items():
        data = old.encode("utf-8")
        info = tarfile.TarInfo(os.path.relpath(p, DOC))
        info.size, info.mtime = len(data), int(os.path.getmtime(p))
        tar.addfile(info, io.BytesIO(data))
print(f"Backup of {len(changes)} files: {bk_path}")

for p, (_, new) in changes.items():
    with open(p, "w", encoding="utf-8") as f:  # in place: owner and permissions stay the same
        f.write(new)

print("\nChanges (replacements / files):")
for label, (k, nf) in counts.items():
    print(f"  {k:5d} / {nf:3d}  {label}")
print(f"\nFiles changed: {len(changes)}")
if report_only:
    print("\nNOT changed (data/PHP files that also contain these names; tell Claude):")
    for rel, n in report_only:
        print(f"  {n:5d}  {rel}")
print("\nDone.")
