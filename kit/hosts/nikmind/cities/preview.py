"""python3 preview.py <group>.json <snapshot-root> <out.html> "<title>" [<untouched-root>]

One self-contained HTML page that previews a group's new content (hero lines, city sections, chosen therapists,
chosen reviews, FAQ, final CTA) with the site's own CSS and icon sprite taken from a snapshot page.
Used for the preview link the user sees before a server run. Links point to the live site; buttons are inert.
The Google review count is never shown (live shows the rating only).
"""
import html as H, json, re, sys

grp, root, out, title = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
review_root = sys.argv[5] if len(sys.argv) > 5 else root  # a copy of the snapshot no group has run on: all 5 reviews
pages = json.load(open(grp, encoding="utf-8"))
SITE = "https://iranian.nikmindclinic.com"
EXTRA_TH = {  # therapists newer than the snapshot
    "aliakbar-askari": ("علی‌اکبر عسکری", "روان‌درمانگر و زوج‌درمانگر", "Aliakbar Askari", "Psychotherapist & Couples Therapist"),
}

base = open(f"{root}/{pages[0]['path']}", encoding="utf-8").read()
css = "\n".join(re.findall(r"<style[^>]*>([\s\S]*?)</style>", base))
s0 = base.find('<svg class="sprite"'); sprite = base[s0:base.find("</svg>", s0) + 6]


def team(lang):
    f = f"{root}/{'en/' if lang == 'en' else ''}cities/dallas/index.html"
    h = open(f, encoding="utf-8").read()
    t = {}
    for m in re.finditer(r'data-profile="([a-z\-]+)">[\s\S]*?<h3>([^<]*)</h3>[\s\S]*?<p class="role">([^<]*)</p>', h):
        t.setdefault(m.group(1), (H.unescape(m.group(2)), H.unescape(m.group(3))))
    for k, v in EXTRA_TH.items():
        t.setdefault(k, (v[0], v[1]) if lang == "fa" else (v[2], v[3]))
    return t


TEAM = {"fa": team("fa"), "en": team("en")}
untouched = open(f"{review_root}/cities/istanbul/index.html", encoding="utf-8").read()  # untrimmed: all 5 reviews
i = untouched.find("reviews:"); arr = untouched[i:untouched.find("]", i)]
REVIEWS = [(H.unescape(a), H.unescape(t)) for a, t in re.findall(r'author:\s*"([^"]+)"[^}]*?text:\s*"((?:[^"\\]|\\.)*)"', arr)]


def absolute(x):
    return re.sub(r'href="/', f'href="{SITE}/', x)


def name(p):
    return p["path"].replace("/index.html", "")


nav = "".join(f'<a href="#{name(p).replace("/", "-")}">{name(p)}</a>' for p in pages)
arts = []
for p in pages:
    lang = "en" if p["path"].startswith("en/") else "fa"
    d = "ltr" if lang == "en" else "rtl"
    th = p["therapists"]
    lis = "".join(f'<li><b>{H.escape(TEAM[lang][s][0])}</b><span>{H.escape(TEAM[lang][s][1])}</span></li>' for s in th["pick"] if s in TEAM[lang])
    rv = "".join(f'<blockquote><p>{H.escape(REVIEWS[k][1])}</p><cite>{H.escape(REVIEWS[k][0])}</cite></blockquote>' for k in p["reviews"])
    fq = "".join(f'<details><summary>{H.escape(f["q"])}</summary><p>{H.escape(f["a"])}</p></details>' for f in p["faqs"])
    lab_rv = "نظرهای گوگل (۳ از ۵)" if lang == "fa" else "Google reviews (3 of 5)"
    arts.append(
        f'<article class="pv" id="{name(p).replace("/", "-")}" dir="{d}" lang="{lang}">'
        f'<header class="hero"><p class="meta">{H.escape(p["description"])}</p><h1>{p["h1_sub"]}</h1>'
        f'<p class="tag">{p["tagline"]}</p><p class="sub">{p["subtitle"]}</p><p class="url">{SITE}/{name(p)}/</p></header>\n'
        + absolute(p["sections_html"]) +
        f'<section class="section"><div class="container" style="max-width:52rem"><div class="section-head"><span class="eyebrow">{th["eyebrow"]}</span>'
        f'<h2>{th["h2"]}</h2><p>{th["p"]}</p></div><ul class="th">{lis}</ul>'
        f'<h3 class="lab">{lab_rv}</h3><div class="rv">{rv}</div>'
        f'<div class="section-head" style="margin-top:2rem"><h2>{p["faq_h2"]}</h2></div><div class="fq">{fq}</div>'
        f'<div class="cta"><span>{p["cta"]["eb"]}</span><h2>{p["cta"]["h2"]}</h2><p>{p["cta"]["p"]}</p></div></div></section></article>')

EXTRA_CSS = """
.reveal{opacity:1!important;transform:none!important}
body{margin:0;font-family:Vazirmatn,system-ui,sans-serif;background:var(--background);color:var(--foreground)}
.pvnav{position:sticky;top:0;z-index:9;display:flex;gap:.4rem;overflow-x:auto;padding:.6rem;background:#fff;border-bottom:1px solid var(--border);direction:ltr}
.pvnav a{white-space:nowrap;font-size:.78rem;padding:.3rem .6rem;border-radius:999px;background:var(--secondary);color:var(--secondary-foreground);text-decoration:none}
.pv{border-bottom:8px solid var(--muted);padding-bottom:2rem}
.hero{max-width:52rem;margin:0 auto;padding:2rem 1.5rem 0;text-align:center}
.hero .meta{font-size:.78rem;color:var(--muted-foreground);background:var(--muted);padding:.6rem .8rem;border-radius:.6rem;text-align:start}
.hero h1{font-size:1.6rem;margin:1rem 0 .4rem}.hero .tag{font-weight:700;color:var(--primary)}.hero .sub{color:var(--muted-foreground);font-size:.92rem}
.hero .url{font-size:.72rem;color:var(--muted-foreground);direction:ltr}
.th{list-style:none;padding:0;display:grid;gap:.5rem;margin-top:1.25rem}.th li{background:#fff;border:1px solid var(--border);border-radius:.8rem;padding:.7rem 1rem}
.th li span{display:block;font-size:.82rem;color:var(--muted-foreground)}
.lab{margin-top:2rem;font-size:1rem}.rv{display:grid;gap:.6rem}.rv blockquote{margin:0;background:#fff;border:1px solid var(--border);border-radius:.8rem;padding:.8rem 1rem;direction:ltr;text-align:left;font-size:.85rem}
.rv cite{font-weight:700;font-style:normal}
.fq details{background:#fff;border:1px solid var(--border);border-radius:.8rem;padding:.7rem 1rem;margin-top:.5rem}.fq summary{font-weight:700;cursor:pointer}.fq p{color:var(--muted-foreground);font-size:.9rem;line-height:1.9}
.cta{margin-top:2rem;text-align:center;background:var(--secondary);border-radius:1.2rem;padding:1.5rem}.cta span{font-size:.85rem;font-weight:700;color:var(--primary)}
"""
CLOCK = """<script>
function tick(){document.querySelectorAll('[data-city-clock]').forEach(function(c){var l=c.dataset.locale||'fa-IR';
var f=function(z){return new Intl.DateTimeFormat(l,{hour:'2-digit',minute:'2-digit',hour12:false,timeZone:z}).format(new Date())};
c.querySelector('[data-a]').textContent=f(c.dataset.tzA);c.querySelector('[data-b]').textContent=f(c.dataset.tzB);});}
tick();setInterval(tick,30000);
document.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();});});
</script>"""
doc = (f'<!DOCTYPE html><html lang="fa"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
       f'<title>{H.escape(title)}</title>'
       f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;700;800&display=swap">'
       f'<style>{css}\n{EXTRA_CSS}</style></head><body>{sprite}<nav class="pvnav">{nav}</nav>\n' + "\n".join(arts) + CLOCK + "</body></html>")
open(out, "w", encoding="utf-8").write(doc)
print(out, len(doc) // 1024, "KB,", len(pages), "pages; reviews parsed:", len(REVIEWS))
