#!/usr/bin/env python3
"""Checks a draft JSON against the same rules the server enforces (plus style rules).
Usage: python3 tools/check.py drafts/2026-11-09-some-slug.json   -> exit 0 if OK, prints problems otherwise."""
import json, re, sys, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALLOWED = {"p", "h2", "h3", "h4", "ul", "ol", "li", "strong", "em", "b", "i", "a", "blockquote", "br", "table", "thead", "tbody", "tr", "th", "td"}
BANNED = {
    "fa": ["در دنیای امروز", "به بررسی", "می‌پردازیم", "با ما همراه باشید", "در نهایت می‌توان گفت", "لازم به ذکر است", "حائز اهمیت",
           "نقش کلیدی", "سفر مهاجرت", "یکی از مراجعانم", "مراجعانم", "در جلسه‌هایم", "در جلساتم"],
    "en": ["in today's fast-paced", "delve", "navigate the complexities", "it's important to note", "it is important to note",
           "tapestry", "embark", "in conclusion", "game-changer", "unlock", "one of my clients", "my clients", "in my sessions"],
}
CTA = {"fa": "/#precounsel", "en": "/en/#precounsel"}
IMAGE_PROMPT_BAD = ["text", "words", "letters", "sign", "signboard", "caption", "logo", "brand", "crying", "tears", "blood", "bloody", "wound",
                    "hospital", "syringe", "pills", "nude", "naked", "suicide", "self-harm", "weapon", "gun", "cartoon", "illustration", "painting", "anime"]

LGBTQ_HUBS = {"/lgbtq/", "/lgbtq/coming-out-to-family/", "/lgbtq/same-sex-couples/", "/lgbtq/gender-identity/",
              "/lgbtq/shame-and-faith/", "/lgbtq/mixed-orientation-marriage/", "/lgbtq/loneliness-abroad/", "/lgbtq/for-parents/"}
# Words the LGBTQ+ articles must never use: slurs, pathologising terms, and endorsing language (caution line of the plan, 1405-09-16).
LGBTQ_BANNED = {
    "fa": ["همجنس باز", "همجنسباز", "انحراف", "اختلال هویت جنسی", "تاییدگر", "تأییدگر", "همان قدر جدی", "ازدواج همجنس", "ثبت رابطه", "بچه دار شدن"],
    "en": ["affirming", "affirmative", "pride", "same-sex marriage", "gay marriage", "marriage equality", "conversion therapy works"],
}
LGBTQ_IMAGE_BAD = ["rainbow", "flag", "flags", "pride", "kiss", "kissing", "protest", "parade", "banner"]

POLITICS_BYLINE = "zeynab"
POLITICS_AUTHOR_PAGE = {"fa": "/therapists/zeinab-nikdanesh/", "en": "/en/therapists/zeinab-nikdanesh/"}
POLITICS_IMAGE_BAD = ["flag", "flags", "protest", "protests", "protester", "rally", "march", "banner", "placard", "slogan", "map",
                      "television", "tv", "newspaper", "headline", "ballot", "vote", "parliament", "soldier", "police", "riot"]

def text(h): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(h))).strip()
def norm(s): return s.replace("‌", " ").lower()

# Answer first: the opening paragraph answers the title's question; no stock scene openings.
BANNED_OPENINGS = {"fa": ["فرض کن", "فرض کنید", "تصور کن", "تصور کنید"], "en": ["imagine", "picture", "let's say", "let us say", "say you"]}
# Clock-and-scene openings ("It's 2 a.m.", «ساعت سه نصف شب است»): a scene, not an answer.
SCENE_OPENING = {
    "fa": re.compile(r"^(ساعت|نیمه ?شب|نصف شب|صبح|ظهر|عصر|غروب|شب|آخر ماه|اول ماه|جمعه|شنبه|یکشنبه|دوشنبه|سه ?شنبه|چهارشنبه|پنج ?شنبه)[^.؟!،]{0,20} است[.،\s]"),
    "en": re.compile(r"^(it'?s|it is)\s+(\d|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|midnight|noon|early|late|the end|the start|friday|saturday|sunday|monday|tuesday|wednesday|thursday|morning|evening|night)\b"),
}
# The text must not introduce itself ("this article looks at…", «این نوشته درباره‌ی…»): signposting reads as machine-written.
SIGNPOST = {
    "fa": re.compile(r"این نوشته(?! ?ها)|این مقاله|در این نوشته|این جا می بینیم|اینجا می بینیم|در ادامه می (خوانی|خوانید|بینیم|بینی|گوییم)"),
    "en": re.compile(r"\bthis (article|guide|post|piece)\b|\bin this (article|guide|post)\b|\bwe'?ll (look|explore|walk)\b|\bbelow,? we\b|\bread on\b"),
}
FIRST_P_MAX_WORDS = 90
RECENT_OPENINGS = 10   # compare the opening with this many of the latest drafts

def sentences(t):
    return [x for x in re.split(r"(?<=[.!?؟])\s+", t) if x.strip()]

def check_opening(lang, a, P, errs, warns):
    m = re.search(r"<p>(.*?)</p>", a["body_html"], re.S)
    if not m or not a["body_html"].lstrip().startswith("<p>"):
        errs.append(P + "body must start with a short answer paragraph <p>…</p>"); return
    first = text(m.group(1))
    start = norm(first)[:40]
    for b in BANNED_OPENINGS[lang]:
        if start.startswith(norm(b)): errs.append(P + f"first paragraph starts with «{b}» — start with the direct answer"); break
    if SCENE_OPENING[lang].search(norm(first)):
        errs.append(P + "first paragraph opens with a clock/scene line — open with the direct answer; scenes go in paragraph 2+")
    n = len(first.split())
    n <= FIRST_P_MAX_WORDS or errs.append(P + f"first paragraph has {n} words — keep it to a 2–3 sentence answer (max {FIRST_P_MAX_WORDS})")
    two = " ".join(sentences(first)[:2])
    norm(a["primary_keyword"]) in norm(two) or errs.append(
        P + "primary keyword not in the first two sentences — the first two sentences must answer the title's question")

def check_signpost(lang, a, P, errs):
    found = SIGNPOST[lang].search(norm(text(a["body_html"])))
    if found: errs.append(P + f"the text introduces itself («{found.group(0)}») — cut it; end the first paragraph on something real about the topic")

def opening_shape(a, k=3):
    """First words of the opening; the primary keyword counts as one word "<kw>" so "<kw> یعنی …" is caught as one template."""
    m = re.search(r"<p>(.*?)</p>", (a or {}).get("body_html") or "", re.S)
    if not m: return ()
    t = re.sub(r"[^\w\s]", " ", norm(text(m.group(1))))
    kw = re.sub(r"[^\w\s]", " ", norm((a or {}).get("primary_keyword") or "")).split()
    words = t.split()
    if kw and words[:len(kw)] == kw: words = ["<kw>"] + words[len(kw):]
    return tuple(words[:k])

def check_variety(path, d, errs, warns):
    """Same opening template as one of the latest drafts (same first three words, or "<keyword> + same word")."""
    me = pathlib.Path(path).resolve()
    recent = [f for f in sorted((ROOT / "drafts").glob("*.json")) if f.resolve() != me][-RECENT_OPENINGS:]
    others = []
    for f in recent:
        try: others.append((f.name, json.load(open(f, encoding="utf-8"))))
        except Exception: pass
    for lang in [k for k in ("fa", "en", "ar") if isinstance(d.get(k), dict)]:
        mine = opening_shape(d[lang])
        if len(mine) < 2: continue
        L = lang.upper() + ": "
        if mine[0] == "<kw>" and others and opening_shape(others[-1][1].get(lang))[:1] == ("<kw>",):
            errs.append(L + f"opens with the keyword, like the previous article {others[-1][0]} — pick another opening shape (guide: «شکل شروع را عوض کن»)")
        shapes = [(name, opening_shape(o.get(lang))) for name, o in others]
        same = [n for n, t in shapes if mine[:2] == t[:2] and (mine[0] == "<kw>" or mine == t)]
        if same:
            errs.append(L + f"same opening template as {same[-1]} («{' '.join(mine[:2])} …») — pick another opening shape (guide: «شکل شروع را عوض کن»)")
        elif mine[0] != "<kw>":
            first = [n for n, t in shapes if mine[:1] == t[:1]]
            if first: warns.append(L + f"first word is the same as in {first[-1]} — vary the opening")
# Repeat check: same slug once place names and filler words are removed = same topic in another place.
FILLER = {"in", "from", "for", "the", "to", "of", "a", "an", "and", "with", "after", "when", "as", "on", "at", "your", "you",
          "iranian", "iranians", "persian", "farsi", "us", "uk", "usa", "australia", "australian", "canada", "canadian",
          "germany", "german", "europe", "european", "american", "british", "dutch", "swedish", "turkish"}

def place_words(links):
    words = set()
    for l in links.get("en", []) + links.get("fa", []):
        m = re.match(r"(?:/en)?/(?:cities|countries)/([a-z0-9-]+)/$", l["url"])
        if m: words |= set(m.group(1).split("-"))
    return words

def topic_core(slug, places):
    return frozenset(w for w in slug.split("-") if w not in places and w not in FILLER)

def check_repeat(slug, arts, links, errs, warns):
    places = place_words(links)
    core = topic_core(slug, places)
    if len(core) < 2: return
    for x in arts:
        s = x.get("slug", "")
        if s == slug or x.get("lang") != "fa": continue
        c = topic_core(s, places)
        if not c: continue
        if c == core:
            errs.append(f"same topic as /blog/{s}/ with only a different place — pick another topic (mark this one \"duplicate\")"); return
        if len(core & c) / len(core | c) >= 0.75:
            warns.append(f"very close to /blog/{s}/ — make sure it answers a different question")

def check_lang(lang, a, slug, links, arts, errs, warns):
    P = lang.upper() + ": "
    missing = [k for k in ["title", "seo_title", "meta_description", "excerpt", "body_html", "primary_keyword"]
               if not isinstance(a.get(k), str) or not a[k].strip()]
    for k in missing: errs.append(P + f"missing {k}")
    if missing: return
    if lang == "fa" and re.search("[يك]", json.dumps(a, ensure_ascii=False)): errs.append(P + "Arabic ي/ك found")
    n = len(a["seo_title"]);       (30 <= n <= 60) or errs.append(P + f"seo_title {n} chars (30–60)")
    n = len(a["meta_description"]); (120 <= n <= 160) or errs.append(P + f"meta_description {n} chars (120–160)")
    len(a["excerpt"]) <= 200 or errs.append(P + "excerpt too long")
    kw = norm(a["primary_keyword"])
    kw in norm(a["title"] + " " + a["seo_title"]) or errs.append(P + "keyword not in title/seo_title")
    body = a["body_html"]
    tags = {t.lower() for t in re.findall(r"<\s*([a-zA-Z0-9]+)", body)}
    bad = tags - ALLOWED
    if bad: errs.append(P + f"disallowed tags {sorted(bad)}")
    if re.search(r"<(?!a\s)[a-z0-9]+\s+[^>]*=", body, re.I): errs.append(P + "attributes on non-<a> tags")
    t = text(body)
    wc = len(t.split())
    lo = 1100 if lang == "fa" else 1000
    if wc < 900 or wc > 2800: errs.append(P + f"{wc} words (server min 900)")
    elif wc < lo: warns.append(P + f"{wc} words (target {lo}+)")
    kw in norm(" ".join(t.split()[:110])) or errs.append(P + "keyword not in first ~100 words")
    check_opening(lang, a, P, errs, warns)
    check_signpost(lang, a, P, errs)
    h2 = re.findall(r"<h2>(.*?)</h2>", body, re.S)
    len(h2) >= 3 or errs.append(P + f"only {len(h2)} H2")
    any(kw in norm(text(x)) for x in h2) or warns.append(P + "keyword not in any H2")
    hrefs = re.findall(r'<a href="([^"]+)">', body)
    allowed = {l["url"] for l in links[lang]} | {a2["url"] for a2 in arts if a2.get("lang") == lang}
    internal = [h for h in hrefs if h.startswith("/")]
    for h in internal:
        if h not in allowed: errs.append(P + f"internal link not allowed: {h}")
        if h.rstrip("/").endswith(slug): errs.append(P + "self link")
    for h in hrefs:
        if not h.startswith("/") and not h.startswith("https://"): errs.append(P + f"bad href {h}")
    3 <= len(internal) <= 6 or errs.append(P + f"{len(internal)} internal links (3–6)")
    CTA[lang] in hrefs or errs.append(P + f"CTA {CTA[lang]} missing")
    external = [h for h in hrefs if h.startswith("https://")]
    bad = [h for h in external if re.search(r"wikipedia\.org", h)]
    for h in bad: errs.append(P + f"external source not allowed: {h}")
    len(external) >= 2 or errs.append(P + f"{len(external)} external source link(s) — need at least 2 real pages you opened in this run")
    len(external) <= 4 or warns.append(P + f"{len(external)} external links; keep it to 2-3")
    faq = a.get("faq") or []
    (len(faq) == 0 or 3 <= len(faq) <= 5) or errs.append(P + "FAQ needs 3–5 items")
    low = norm(json.dumps(a, ensure_ascii=False))
    for b in BANNED[lang]:
        if norm(b) in low: errs.append(P + f"banned phrase: {b}")
    if re.search(r"\d+(\.\d+)?\s?%|[۰-۹]+\s?٪|درصد", t): warns.append(P + "contains a percentage — make sure the source is real and named")

def main(path):
    d = json.load(open(path, encoding="utf-8"))
    links = json.load(open(ROOT / "site/links.json", encoding="utf-8"))
    arts = json.load(open(ROOT / "site/articles.json", encoding="utf-8"))
    errs, warns = [], []
    slug = d.get("slug", "")
    re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug) and len(slug) <= 60 or errs.append("bad slug")
    update = bool(d.get("update_of"))   # rewrite of a published article: same slug, the server keeps its address, cover, author and date
    if update:
        d["update_of"] == slug or errs.append('"update_of" must be the same as "slug"')
        for lang in ("fa", "en"):
            any(x.get("slug") == slug and x.get("lang") == lang for x in arts) or errs.append(f"update_of: no published {lang} article with slug {slug}")
        isinstance(d.get("update_note"), str) and d["update_note"].strip() or errs.append('update: add "update_note" — one Persian line saying what changed, shown to the approver')
    else:
        if any(x.get("slug") == slug for x in arts): errs.append("slug already drafted before")
        check_repeat(slug, arts, links, errs, warns)
    pathlib.Path(path).name.endswith(f"-{slug}.json") or errs.append("file name must be YYYY-MM-DD-<slug>.json")
    check_variety(path, d, errs, warns)
    iq = d.get("image_queries")
    if update: iq = d.get("image_queries") or ["kept cover", "kept cover"]
    if not (isinstance(iq, list) and 2 <= len(iq) <= 3 and all(isinstance(q, str) and 2 <= len(q.split()) <= 5 and q.isascii() for q in iq)):
        errs.append("image_queries must be 2–3 short English phrases")
    elif any(w in " ".join(iq).lower() for w in ["iranian", "persian", "anxiety", "depression", "therapy", "suicide", "crying"]):
        errs.append("image_queries: use concrete visual scenes, not abstract/sensitive words")
    ip = d.get("image_prompt")
    if update and not ip: ip = None   # the cover stays
    elif not isinstance(ip, str) or not ip.strip():
        errs.append("image_prompt missing: 1–3 English sentences describing this article's cover scene (see the guide)")
    else:
        n = len(ip.split())
        if not ip.isascii(): errs.append("image_prompt must be English")
        elif n < 15 or n > 80: errs.append(f"image_prompt has {n} words (15–80)")
        low = ip.lower()
        bad = [w for w in IMAGE_PROMPT_BAD if re.search(r"\b" + re.escape(w) + r"\b", low)]
        if bad: errs.append("image_prompt: remove " + ", ".join(bad) + " (no readable text, brands, distress, medical or explicit scenes)")
        words = set(re.findall(r"[a-z]{4,}", low))
        for x in arts:
            pw = set(re.findall(r"[a-z]{4,}", (x.get("image_prompt") or "").lower()))
            if words and pw and len(words & pw) / len(words) > 0.6:
                warns.append(f"image_prompt is very close to the cover of {x.get('slug')} — make the scene specific to this article"); break
    # monthly political-psychology article: always under Ms. Nikdanesh's byline, no political imagery; no byline anywhere else
    topic = next((x for x in json.load(open(ROOT / "topics.json", encoding="utf-8")) if x.get("id") == d.get("topic_id")), {})
    political = d.get("track") == "political-psychology" or topic.get("cluster") == "politics"
    if political:
        d.get("track") == "political-psychology" or errs.append('politics topic: add "track": "political-psychology" at the top level')
        d.get("byline") == POLITICS_BYLINE or errs.append(f'politics topic: add "byline": "{POLITICS_BYLINE}" at the top level')
        if isinstance(ip, str):
            pol = [w for w in POLITICS_IMAGE_BAD if re.search(r"\b" + re.escape(w) + r"\b", ip.lower())]
            if pol: errs.append("image_prompt: no political imagery (" + ", ".join(pol) + ")")
    elif "byline" in d:
        errs.append('only political-psychology articles carry a "byline"; remove it')
    # LGBTQ+ articles: own track, slug prefix the home page filters on, the hub page linked, no banned wording
    lgbtq = d.get("track") == "lgbtq" or topic.get("cluster") == "lgbtq"
    if lgbtq:
        d.get("track") == "lgbtq" or errs.append('lgbtq topic: add "track": "lgbtq" at the top level')
        slug.startswith("lgbtq-") or errs.append('lgbtq topic: slug must start with "lgbtq-" (the home page hides these cards)')
        if isinstance(ip, str):
            bad = [w for w in LGBTQ_IMAGE_BAD if re.search(r"\b" + re.escape(w) + r"\b", ip.lower())]
            if bad: errs.append("image_prompt: no flags, rainbows, kisses or group symbols (" + ", ".join(bad) + ")")
        hub = topic.get("hub", "")
        for lang in ["fa", "en"]:
            a = d.get(lang)
            if not isinstance(a, dict) or not isinstance(a.get("body_html"), str): continue
            body = a["body_html"]
            want = [hub if lang == "fa" else "/en" + hub] if hub else []
            if hub and hub != "/lgbtq/": want.append("/lgbtq/" if lang == "fa" else "/en/lgbtq/")
            for h in want:
                f'href="{h}"' in body or errs.append(f"{lang.upper()}: lgbtq article must link {h}")
            if not hub or hub not in LGBTQ_HUBS: errs.append("lgbtq topic: hub must be /lgbtq/ or one of its topic pages")
            all_text = norm(text(body) + " " + " ".join(str(a.get(k, "")) for k in ("title", "seo_title", "meta_description", "excerpt"))
                            + " " + " ".join(str(x.get("q", "")) + " " + str(x.get("a", "")) for x in a.get("faq", []) if isinstance(x, dict)))
            hit = [w for w in LGBTQ_BANNED[lang] if norm(w) in all_text]
            if hit: errs.append(f"{lang.upper()}: lgbtq article uses banned wording: " + ", ".join(hit))
    for lang in ["fa", "en"]:
        if not isinstance(d.get(lang), dict): errs.append(f"{lang} version missing"); continue
        check_lang(lang, d[lang], slug, links, arts, errs, warns)
        if political and isinstance(d[lang].get("body_html"), str):
            href = POLITICS_AUTHOR_PAGE[lang]
            href in d[lang]["body_html"] or warns.append(f"{lang.upper()}: link to Ms. Nikdanesh's page ({href})")
    for w in warns: print("WARN ", w)
    for e in errs: print("ERROR", e)
    print("OK" if not errs else f"{len(errs)} error(s)")
    sys.exit(1 if errs else 0)

if __name__ == "__main__":
    main(sys.argv[1])
