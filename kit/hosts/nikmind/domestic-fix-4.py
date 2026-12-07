#!/usr/bin/env python3
"""nikmindclinic.com, step 3: the 301 for the two articles for Iranians abroad.

The server is LiteSpeed and the blog folder has its own .htaccess, so rules in the
site's root .htaccess are not applied to /blog/ addresses. This puts the redirect
at the top of blog/.htaccess itself.

Usage: python3 domestic-fix-4.py <site folder> <backup folder>
"""
import os, sys, tarfile, time

DOC = os.path.abspath(os.path.expanduser(sys.argv[1]))
BK = os.path.abspath(os.path.expanduser(sys.argv[2]))
HOME = os.path.expanduser("~")
os.makedirs(BK, exist_ok=True)

BHT = os.path.join(DOC, "blog", ".htaccess")
BEGIN, END = "# BEGIN nikmind-fix-4", "# END nikmind-fix-4"
BLOCK = "\n".join([
    BEGIN,
    "RewriteEngine On",
    "RewriteRule ^online-therapy-(turkey|europe)/?$ https://iranian.nikmindclinic.com/blog/online-therapy-$1/ [R=301,L,NE]",
    END,
]) + "\n\n"

if not os.path.isdir(os.path.join(DOC, "blog")):
    sys.exit("! blog folder not found: " + os.path.join(DOC, "blog"))

old = open(BHT, encoding="utf-8").read() if os.path.exists(BHT) else ""

stamp = time.strftime("%Y-%m-%d-%H%M%S")
if os.path.exists(BHT):
    tp = os.path.join(BK, f"before-fix4-{stamp}.tar.gz")
    with tarfile.open(tp, "w:gz") as tf:
        tf.add(BHT, arcname=os.path.relpath(BHT, HOME))
    print("Backup:", tp)
else:
    print("blog/.htaccess did not exist; it is created (delete it to undo)")

body = old
if BEGIN in body and END in body:
    a = body.index(BEGIN)
    b = body.index(END) + len(END)
    body = (body[:a] + body[b:]).lstrip("\n")
new = BLOCK + body

if new != old:
    with open(BHT, "w", encoding="utf-8") as f:
        f.write(new)
    print("blog/.htaccess: updated")
else:
    print("blog/.htaccess: already done")

print("\nFirst lines of blog/.htaccess now:")
for i, line in enumerate(new.splitlines()[:14], 1):
    print(f"  {i:2} {line}")
print("\nDone.")
