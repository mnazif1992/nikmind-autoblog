#!/usr/bin/env python3
"""GEO fixes, part 4, for iranian.nikmindclinic.com (13 Azar 1405).

    python3 geo-iranian-4.py          -> dry run: shows what would change, writes nothing
    python3 geo-iranian-4.py apply    -> backs up every changed file, then writes

What it changes, only inside <script type="application/ld+json"> blocks of index.html files:
  1. Clinic id: https://nikmindclinic.com/#clinic -> https://nikmindclinic.com/#organization
     (the same id the domestic site nikmindclinic.com uses, so both sites describe ONE clinic).
  2. On the full clinic record: full name, alternate names (incl. the Google Maps name),
     foundingDate 2020, opening hours Sat-Thu 09:30-22:30 (Friday closed), and a
     disambiguatingDescription that separates the clinic from the unrelated nikmind.com academy.
Visible page text is never touched. A block that is not valid JSON is skipped and reported.
Run it as the site's own user (sudo -u mrnazif) so file owners stay the same.
"""
import json, os, re, shutil, sys, time

PUB = "/home/mrnazif/domains/iranian.nikmindclinic.com/public_html"
OLD_ID = "https://nikmindclinic.com/#clinic"
NEW_ID = "https://nikmindclinic.com/#organization"
APPLY = "apply" in sys.argv[1:]
BK = os.path.expanduser("~/geo-backup-4-" + time.strftime("%Y%m%d-%H%M%S"))

HOURS = {"@type": "OpeningHoursSpecification",
         "dayOfWeek": ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"],
         "opens": "09:30", "closes": "22:30"}
MAPS_NAME = "کلینیک روانشناسی و روانپزشکی نیک مایند"
CLINIC = {
    "fa": {"name": "کلینیک تخصصی روانشناسی، روانپزشکی و مشاوره نیک‌مایند",
           "alternateName": ["کلینیک نیک‌مایند", "نیک‌مایند", "NikMind Clinic", MAPS_NAME],
           "disambiguatingDescription": "کلینیک روانشناسی، روانپزشکی و مشاوره در شهرک اکباتان تهران، به مدیریت دکتر میثم نیک‌دانش. فقط خدمات درمانی ارائه می‌دهد و آکادمی آموزشی یا فروش نرم‌افزار و تجهیزات ندارد."},
    "en": {"name": "NikMind Psychology, Psychiatry and Counseling Clinic",
           "alternateName": ["NikMind Clinic", "NikMind", "کلینیک نیک‌مایند", MAPS_NAME],
           "disambiguatingDescription": "A psychology, psychiatry and counseling clinic in Ekbatan, Tehran, led by Dr. Meysam Nikdanesh. It provides clinical services only; it has no training academy and sells no software or equipment."},
}
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


def is_clinic_record(d):
    t = d.get("@type")
    types = t if isinstance(t, list) else [t]
    return "MedicalClinic" in types and ("address" in d or "telephone" in d)


def fix(node, lang, notes):
    """Walk one JSON-LD value; return True if anything changed."""
    changed = False
    if isinstance(node, list):
        for x in node:
            changed |= fix(x, lang, notes)
    elif isinstance(node, dict):
        if node.get("@id") == OLD_ID:
            node["@id"] = NEW_ID
            notes.append("id")
            changed = True
        if node.get("@id") == NEW_ID and is_clinic_record(node):
            c = CLINIC[lang]
            for k in ("name", "alternateName", "disambiguatingDescription"):
                if node.get(k) != c[k]:
                    node[k] = c[k]; notes.append(k); changed = True
            if node.get("foundingDate") != "2020":
                node["foundingDate"] = "2020"; notes.append("foundingDate"); changed = True
            if node.get("openingHoursSpecification") != HOURS:
                node["openingHoursSpecification"] = dict(HOURS); notes.append("openingHours"); changed = True
            cp = node.get("contactPoint")
            if isinstance(cp, dict) and "hoursAvailable" in cp and cp["hoursAvailable"] != HOURS:
                cp["hoursAvailable"] = dict(HOURS); notes.append("contactPoint.hours"); changed = True
        for k, v in list(node.items()):
            if isinstance(v, (dict, list)):
                changed |= fix(v, lang, notes)
    return changed


def main():
    files = changed_files = old_before = old_after = hours_text = 0
    counts, bad, samples = {}, [], []
    for root, _, names in os.walk(PUB):
        if "index.html" not in names:
            continue
        p = os.path.join(root, "index.html")
        rel = p[len(PUB):]
        lang = "en" if rel.startswith("/en/") else "fa"
        html = open(p, encoding="utf-8").read()
        files += 1
        notes = []

        def repl(m):
            raw = m.group(2)
            try:
                data = json.loads(raw)
            except ValueError:
                if OLD_ID in raw:
                    bad.append(rel)
                return m.group(0)
            n = []
            if not fix(data, lang, n):
                return m.group(0)
            out = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            json.loads(out)  # must still be valid
            notes.extend(n)
            return m.group(1) + out + m.group(3)

        new = LD.sub(repl, html)
        old_before += html.count(OLD_ID)
        old_after += new.count(OLD_ID)
        if re.search(r"22:30|۲۲:۳۰", LD.sub("", html)):
            hours_text += 1
        if new == html:
            continue
        changed_files += 1
        for n in set(notes):
            counts[n] = counts.get(n, 0) + 1
        if len(samples) < 3 and "name" in notes:
            samples.append(rel)
        if APPLY:
            dst = BK + rel
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(p, dst)
            st = os.stat(p)
            tmp = p + ".geo4tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(new)
            os.chmod(tmp, st.st_mode & 0o7777)
            try:
                os.chown(tmp, st.st_uid, st.st_gid)
            except PermissionError:
                pass
            os.replace(tmp, p)

    print(("APPLIED" if APPLY else "DRY RUN (nothing written)"))
    print(f"pages read: {files}   pages that change: {changed_files}")
    for k in sorted(counts):
        print(f"  {k}: {counts[k]} pages")
    print("pages with the full clinic record, e.g.: " + (", ".join(samples) or "-"))
    print("skipped (old id inside invalid JSON): " + (", ".join(bad) or "none"))
    print(f"old id occurrences: {old_before} now -> {old_after} after")
    print(f"pages that show opening hours as visible text (not changed here): {hours_text}")
    if APPLY:
        print("backup of every changed file: " + BK)


if __name__ == "__main__":
    main()
