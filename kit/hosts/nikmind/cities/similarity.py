"""python3 similarity.py <root> fa|en city1,city2  -> template share and closest page (5-word shingles over visible text of all city pages)"""
import re, os, sys, glob, html
root = sys.argv[1]; lang = sys.argv[2]; focus = sys.argv[3].split(',')
pre = '' if lang == 'fa' else 'en/'
pages = sorted(glob.glob(f'{root}/{pre}cities/*/index.html'))
def vis(f):
    h = open(f, encoding='utf-8').read()
    h = re.sub(r'<script\b[\s\S]*?</script>|<style\b[\s\S]*?</style>|<svg\b[\s\S]*?</svg>', ' ', h)
    h = re.sub(r'<section[^>]*data-page="off"[\s\S]*?</section>', ' ', h)
    h = re.sub(r'<(header|footer|nav)\b[\s\S]*?</\1>', ' ', h)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', h))
    return re.findall(r'\w+', t)
def sh(ws): return {' '.join(ws[i:i+5]) for i in range(len(ws)-4)}
S = {os.path.basename(os.path.dirname(f)): sh(vis(f)) for f in pages}
from collections import Counter
cnt = Counter(x for s in S.values() for x in s)
N = len(S); tpl = {x for x, c in cnt.items() if c >= 0.8 * N}
print(N, 'pages', lang)
for k in focus:
    s = S[k]
    best = max((len(s & S[o]) / len(s), o) for o in S if o != k)
    print(f'{k:15s} template {len(s & tpl)/len(s):.0%}  closest {best[0]:.0%} ({best[1]})')
