#!/usr/bin/env python3
"""nikmindclinic.com, step 5: find out whether the server reads .htaccess changes, and
make the two articles for Iranians abroad go to iranian.nikmindclinic.com either way.

1. adds a test redirect next to the working nicemind_services one, checks it from the
   server, then takes it out again
2. if the server ignores new .htaccess lines, makes the two old addresses real pages that
   send the visitor (and Google) on to the new address at once (meta refresh 0 +
   canonical). The 301 lines already in .htaccess stay; once the host reloads the web
   server, they take over by themselves.
Usage: python3 domestic-fix-6.py <site folder> <backup folder>
"""
import os, sys, tarfile, time, subprocess

DOC = os.path.abspath(os.path.expanduser(sys.argv[1]))
BK = os.path.abspath(os.path.expanduser(sys.argv[2]))
HOME = os.path.expanduser("~")
os.makedirs(BK, exist_ok=True)
HT = os.path.join(DOC, ".htaccess")
SLUGS = {"turkey": "ترکیه", "europe": "اروپا"}
TARGET = "https://iranian.nikmindclinic.com/blog/online-therapy-{}/"


def check(path):
    try:
        return subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{redirect_url}",
                               "https://nikmindclinic.com" + path],
                              capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception as e:
        return "curl failed: %s" % e


stamp = time.strftime("%Y-%m-%d-%H%M%S")
tp = os.path.join(BK, f"before-fix6-{stamp}.tar.gz")
with tarfile.open(tp, "w:gz") as tf:
    tf.add(HT, arcname=os.path.relpath(HT, HOME))
print("Backup:", tp)

# 1. test
orig = open(HT, encoding="utf-8").read()
mtime = os.stat(HT).st_mtime
print("\n.htaccess last changed:", time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(mtime)))
TEST = "RewriteRule ^nm-test-301/?$ /privacy/ [R=301,L]"
lines = orig.split("\n")
at = next((i for i, l in enumerate(lines) if l.strip().startswith("RewriteRule ^nicemind_services")), None)
if at is None:
    at = next(i for i, l in enumerate(lines) if l.strip().lower() == "rewriteengine on") + 1
lines.insert(at, TEST)
open(HT, "w", encoding="utf-8").write("\n".join(lines))
time.sleep(4)
r1 = check("/nm-test-301/")
open(HT, "w", encoding="utf-8").write(orig)
print("Test redirect (should be 301 .../privacy/):", r1)
print("Old working redirect nicemind_services:", check("/nicemind_services/"))
reads = r1.startswith("301")
print("=> server reads new .htaccess lines:", "YES" if reads else "NO")

# 2. turkey / europe
now = {s: check(f"/blog/online-therapy-{s}/") for s in SLUGS}
print("\nNow:")
for s, r in now.items():
    print(f"  {s}: {r}")

made = []
if not all(r.startswith("301") for r in now.values()):
    for s, fa in SLUGS.items():
        d = os.path.join(DOC, "blog", f"online-therapy-{s}")
        f = os.path.join(d, "index.html")
        if os.path.exists(f):
            print("  exists already, not touched:", os.path.relpath(f, DOC))
            continue
        url = TARGET.format(s)
        html = f"""<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<title>این مقاله منتقل شده است | نیک‌مایند</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>location.replace("{url}");</script>
</head>
<body style="font-family:Tahoma,sans-serif;text-align:center;padding:60px 20px">
<p>مقاله‌ی روان‌درمانی آنلاین برای ایرانیان {fa} به سایت ایرانیان خارج از کشور نیک‌مایند منتقل شده است.</p>
<p><a href="{url}">رفتن به مقاله</a></p>
</body>
</html>
"""
        os.makedirs(d, exist_ok=True)
        open(f, "w", encoding="utf-8").write(html)
        made.append(os.path.relpath(f, HOME))
    if made:
        lst = os.path.join(BK, f"fix6-new-files-{stamp}.txt")
        open(lst, "w").write("\n".join(os.path.join(HOME, m) for m in made) + "\n")
        print("\nNew pages (list: %s):" % lst)
        for m in made:
            print("  ~/" + m)
        time.sleep(2)
        for s in SLUGS:
            print(f"  {s} now:", check(f"/blog/online-therapy-{s}/"))
else:
    print("  both already 301, nothing else to do")

print("\nDone.")
