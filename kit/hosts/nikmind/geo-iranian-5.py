#!/usr/bin/env python3
"""GEO fixes, part 5, for iranian.nikmindclinic.com (13 Azar 1405).

    python3 geo-iranian-5.py          -> dry run: counts what would change, writes nothing
    python3 geo-iranian-5.py apply    -> backs up every changed file, then writes

1. The last clinic ids that part 4 could not reach (licence pages): #clinic -> #organization.
2. Online hours in visible text, FAQ answers and llms.txt: "every day 9:00 to 22:30" becomes
   "every day 9:30 to 22:30" (online sessions run every day, Friday included), and the schema's
   contactPoint hours become every day 09:30-22:30. The clinic's own openingHoursSpecification
   (in person, Sat-Thu, set in part 4) is left as is.
Exact phrases only; anything else is left alone and reported. JSON-LD blocks that were valid
before must still be valid after, or the file is not written. Run as: sudo -u mrnazif python3 ...
"""
import json, os, re, shutil, sys, time

PUB = "/home/mrnazif/domains/iranian.nikmindclinic.com/public_html"
APPLY = "apply" in sys.argv[1:]
BK = os.path.expanduser("~/geo-backup-5-" + time.strftime("%Y%m%d-%H%M%S"))

REPLACE = [  # (old, new), applied in this order
    ("https://nikmindclinic.com/#clinic", "https://nikmindclinic.com/#organization"),
    ("every day from 9:00 to 22:30 Tehran time", "every day from 9:30 to 22:30 Tehran time"),
    ("every day 09:00–22:30 Tehran time", "every day 09:30–22:30 Tehran time"),
    ("هر روز از ساعت ۹ صبح تا ۲۲:۳۰ به وقت تهران", "هر روز از ساعت ۹:۳۰ صبح تا ۲۲:۳۰ به وقت تهران"),
    ("هر روز از ۹ صبح تا ۲۲:۳۰ به وقت تهران", "هر روز از ۹:۳۰ صبح تا ۲۲:۳۰ به وقت تهران"),
    ("هر روز از ۹ تا ۲۲:۳۰ به وقت تهران", "هر روز از ۹:۳۰ تا ۲۲:۳۰ به وقت تهران"),
    # undo an earlier draft of this script that wrote Sat-Thu (online sessions do run on Fridays)
    ("Saturday to Thursday from 9:30 to 22:30 Tehran time", "every day from 9:30 to 22:30 Tehran time"),
    ("Saturday to Thursday 09:30–22:30 Tehran time", "every day 09:30–22:30 Tehran time"),
    ("شنبه تا پنجشنبه از ساعت ۹:۳۰ صبح تا ۲۲:۳۰ به وقت تهران", "هر روز از ساعت ۹:۳۰ صبح تا ۲۲:۳۰ به وقت تهران"),
    ("شنبه تا پنجشنبه از ۹:۳۰ صبح تا ۲۲:۳۰ به وقت تهران", "هر روز از ۹:۳۰ صبح تا ۲۲:۳۰ به وقت تهران"),
    ("شنبه تا پنجشنبه از ۹:۳۰ تا ۲۲:۳۰ به وقت تهران", "هر روز از ۹:۳۰ تا ۲۲:۳۰ به وقت تهران"),
]
LD = re.compile(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', re.S)
LEFT = re.compile(r"(9:00|09:00|۹ صبح|از ۹ تا|ساعت ۹ تا)[^<\"]{0,15}(22:30|۲۲:۳۰)")
# Online sessions and replies run every day, Friday included; the clinic itself (in person) is Sat-Thu.
ONLINE = {"@type": "OpeningHoursSpecification",
          "dayOfWeek": ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
          "opens": "09:30", "closes": "22:30"}


def online_hours(node):
    """contactPoint.hoursAvailable -> every day 09:30-22:30. Returns True if changed."""
    ch = False
    if isinstance(node, list):
        for x in node:
            ch |= online_hours(x)
    elif isinstance(node, dict):
        cp = node.get("contactPoint")
        if isinstance(cp, dict) and "hoursAvailable" in cp and cp["hoursAvailable"] != ONLINE:
            cp["hoursAvailable"] = dict(ONLINE); ch = True
        for v in node.values():
            if isinstance(v, (dict, list)):
                ch |= online_hours(v)
    return ch


def fix_ld(html, counter):
    def repl(m):
        try:
            data = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        if not online_hours(data):
            return m.group(0)
        counter[0] += 1
        return m.group(1) + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + m.group(3)
    return LDFULL.sub(repl, html)


LDFULL = re.compile(r'(<script[^>]*type="application/ld\+json"[^>]*>)(.*?)(</script>)', re.S)


def valid_blocks(html):
    ok = []
    for raw in LD.findall(html):
        try:
            json.loads(raw); ok.append(True)
        except ValueError:
            ok.append(False)
    return ok


def targets():
    for root, _, names in os.walk(PUB):
        if "index.html" in names:
            yield os.path.join(root, "index.html")
    for n in ("llms.txt", "llms-full.txt"):
        p = os.path.join(PUB, n)
        if os.path.exists(p):
            yield p


def main():
    seen = changed = 0
    per_rule = [0] * len(REPLACE)
    cp_fixed = [0]
    refused, left = [], []
    for p in targets():
        rel = p[len(PUB):]
        text = open(p, encoding="utf-8").read()
        seen += 1
        new = text
        for i, (a, b) in enumerate(REPLACE):
            n = new.count(a)
            if n:
                per_rule[i] += n
                new = new.replace(a, b)
        if p.endswith(".html"):
            new = fix_ld(new, cp_fixed)
        for m in LEFT.finditer(new):
            left.append(f"{rel}: …{m.group(0)}…")
        if new == text:
            continue
        before, after = valid_blocks(text), valid_blocks(new)
        if len(before) != len(after) or any(b and not a for b, a in zip(before, after)):
            refused.append(rel)
            continue
        changed += 1
        if APPLY:
            dst = BK + rel
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(p, dst)
            st = os.stat(p)
            tmp = p + ".geo5tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(new)
            os.chmod(tmp, st.st_mode & 0o7777)
            try:
                os.chown(tmp, st.st_uid, st.st_gid)
            except PermissionError:
                pass
            os.replace(tmp, p)

    print("APPLIED" if APPLY else "DRY RUN (nothing written)")
    print(f"files read: {seen}   files that change: {changed}")
    for (a, _), n in zip(REPLACE, per_rule):
        print(f"  {n:4d} x  {a}")
    print(f"  {cp_fixed[0]:4d} x  contactPoint hours -> every day 09:30-22:30 (online)")
    print("not written (would break JSON-LD): " + (", ".join(refused) or "none"))
    print(f"old '9:00 … 22:30' phrases still left: {len(left)}")
    for x in left[:8]:
        print("   " + x)
    if APPLY:
        print("backup of every changed file: " + BK)


if __name__ == "__main__":
    main()
