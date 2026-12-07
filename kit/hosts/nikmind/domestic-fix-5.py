#!/usr/bin/env python3
"""nikmindclinic.com, step 4: 301 for the two articles for Iranians abroad, done the same
way as the old WordPress redirects that already work on this server.

- removes blog/.htaccess made by step 3 (a new .htaccess there can switch off the root
  rules for every /blog/ address)
- finds how the working /teamperson_/ redirect is written in the root .htaccess and adds
  the two redirects in the same form, right before it
- tests both addresses from the server and prints the result
Usage: python3 domestic-fix-5.py <site folder> <backup folder>
"""
import os, re, sys, tarfile, time, subprocess

DOC = os.path.abspath(os.path.expanduser(sys.argv[1]))
BK = os.path.abspath(os.path.expanduser(sys.argv[2]))
HOME = os.path.expanduser("~")
os.makedirs(BK, exist_ok=True)
HT = os.path.join(DOC, ".htaccess")
BHT = os.path.join(DOC, "blog", ".htaccess")
TARGET = "https://iranian.nikmindclinic.com/blog/online-therapy-{}/"
SLUGS = ("turkey", "europe")

stamp = time.strftime("%Y-%m-%d-%H%M%S")
tp = os.path.join(BK, f"before-fix5-{stamp}.tar.gz")
with tarfile.open(tp, "w:gz") as tf:
    for p in (HT, BHT):
        if os.path.exists(p):
            tf.add(p, arcname=os.path.relpath(p, HOME))
print("Backup:", tp)

# 1. blog/.htaccess from step 3
if os.path.exists(BHT):
    body = open(BHT, encoding="utf-8").read()
    rest = re.sub(r"# BEGIN nikmind-fix-4.*?# END nikmind-fix-4\n*", "", body, flags=re.S)
    if rest.strip():
        open(BHT, "w", encoding="utf-8").write(rest)
        print("blog/.htaccess: step-3 block removed (other lines kept)")
    else:
        os.remove(BHT)
        print("blog/.htaccess: removed")

# 2. root .htaccess
ht = open(HT, encoding="utf-8").read()
lines = ht.split("\n")
# drop the RedirectMatch line added by steps 1-2
lines = [l for l in lines if "online-therapy-(turkey|europe)" not in l
         and not re.search(r"blog/online-therapy-(turkey|europe).*iranian\.nikmindclinic\.com", l)]

def is_redirect(l):
    s = l.strip()
    return (not s.startswith("#")) and (
        ("RewriteRule" in s and re.search(r"R=30[12]", s)) or re.match(r"(Redirect|RedirectMatch|RedirectPermanent)\b", s))

anchor = None
for i, l in enumerate(lines):
    if is_redirect(l) and ("teamperson" in l or "%D8" in l.upper() or "nicemind_services" in l):
        anchor = i
        break
if anchor is None:
    for i, l in enumerate(lines):
        if is_redirect(l):
            anchor = i
            break

new = []
if anchor is not None:
    a = lines[anchor].strip()
    print("\nWorking redirect found (line %d):\n  %s" % (anchor + 1, a[:220]))
    if a.startswith("RewriteRule"):
        pre = re.match(r"RewriteRule\s+\^?(/?)", a).group(1)
        flags = re.search(r"\[[^\]]*\]\s*$", a)
        flags = flags.group(0) if flags else "[R=301,L]"
        for s in SLUGS:
            new.append(f"RewriteRule ^{pre}blog/online-therapy-{s}/?$ {TARGET.format(s)} {flags}")
    elif a.startswith("RedirectMatch"):
        for s in SLUGS:
            new.append(f"RedirectMatch 301 ^/blog/online-therapy-{s}/?$ {TARGET.format(s)}")
    else:
        for s in SLUGS:
            new.append(f"Redirect 301 /blog/online-therapy-{s}/ {TARGET.format(s)}")
            new.append(f"Redirect 301 /blog/online-therapy-{s} {TARGET.format(s)}")
    at = anchor
    while at > 0 and lines[at - 1].strip().startswith("RewriteCond"):
        at -= 1  # never put our rule between a RewriteCond and its rule
    lines[at:at] = new
else:
    print("\n! no working redirect found in .htaccess; adding RewriteRules after the first RewriteEngine On")
    idx = next((i for i, l in enumerate(lines) if l.strip().lower() == "rewriteengine on"), -1)
    for s in SLUGS:
        new.append(f"RewriteRule ^blog/online-therapy-{s}/?$ {TARGET.format(s)} [R=301,L]")
    lines[idx + 1:idx + 1] = new

out = "\n".join(lines)
if out != ht:
    open(HT, "w", encoding="utf-8").write(out)
print("Added:\n  " + "\n  ".join(new))

# 3. test from the server
print("\nTest:")
time.sleep(3)
for s in SLUGS:
    url = f"https://nikmindclinic.com/blog/online-therapy-{s}/"
    try:
        r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{redirect_url}", url],
                           capture_output=True, text=True, timeout=30).stdout
    except Exception as e:
        r = "curl failed: %s" % e
    print(f"  {s}: {r}")

print("\nFor checking (not changed):")
print("  .htaccess lines:", len(lines))
for i, l in enumerate(lines[:12], 1):
    print(f"  {i:3} {l[:160]}")
for s in SLUGS:
    d = os.path.join(DOC, "blog", f"online-therapy-{s}")
    print(f"  folder blog/online-therapy-{s}:", ("exists: " + ", ".join(os.listdir(d))) if os.path.isdir(d) else "none")
print("\nDone.")
