#!/usr/bin/env python3
"""Checks a draft JSON against the Nik-Negar 2 standard (plus the rules the server enforces).
Usage: python3 tools/check.py drafts/2026-12-12-some-slug.json   -> exit 0 if OK, prints problems otherwise.

Nik-Negar 2 (owner's decisions of 18 Azar 1405, «طرح نیک‌نگار ۲»): a short answer box, sources for every clinical or
statistical claim (at least 2, ranked), a numbered source list that the server opens, the editorial byline, length by
question type, no keyword stuffing, no stock headings."""
import json, re, sys, html, pathlib, glob, os

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALLOWED = {"p", "h2", "h3", "h4", "ul", "ol", "li", "strong", "em", "b", "i", "a", "blockquote", "br", "table", "thead", "tbody", "tr", "th", "td"}
BANNED = {
    "fa": ["در دنیای امروز", "به بررسی", "می‌پردازیم", "با ما همراه باشید", "در نهایت می‌توان گفت", "لازم به ذکر است", "حائز اهمیت",
           "نقش کلیدی", "سفر مهاجرت", "یکی از مراجعانم", "مراجعانم", "در جلسه‌هایم", "در جلساتم",
           # names the clinic does not use (site names, 1405-09): the free first talk is «مسیریابی درمان»
           "پیش‌مشاوره", "پیش مشاوره", "تعیین مسیر درمان", "جلسه‌ی انتخاب درمانگر", "جلسه انتخاب درمانگر"],
    "en": ["in today's fast-paced", "delve", "navigate the complexities", "it's important to note", "it is important to note",
           "tapestry", "embark", "in conclusion", "game-changer", "unlock", "one of my clients", "my clients", "in my sessions",
           "pre-consultation", "preconsultation", "therapy-path session"],
}
# English is always American spelling (site-wide decision, 24 Azar 1405). Lowercase British forms are errors; capitalized ones are
# only warned, because real names keep their spelling (British Association for Counselling…, Centre for Addiction and Mental Health).
BRITISH = {"licence": "license", "licences": "licenses", "licenced": "licensed", "counselling": "counseling", "counsellor": "counselor",
           "counsellors": "counselors", "centre": "center", "centres": "centers", "organisation": "organization", "organisations": "organizations",
           "behaviour": "behavior", "behaviours": "behaviors", "behavioural": "behavioral", "neighbour": "neighbor", "neighbours": "neighbors",
           "neighbourhood": "neighborhood", "neighbourhoods": "neighborhoods", "programme": "program", "programmes": "programs",
           "recognise": "recognize", "recognised": "recognized", "recognises": "recognizes", "realise": "realize", "realised": "realized",
           "analyse": "analyze", "analysed": "analyzed", "organise": "organize", "organised": "organized", "specialise": "specialize",
           "specialised": "specialized", "specialises": "specializes", "practise": "practice", "practised": "practiced", "practising": "practicing",
           "travelling": "traveling", "travelled": "traveled", "ageing": "aging", "enrolment": "enrollment", "grey": "gray",
           "colour": "color", "colours": "colors", "defence": "defense", "whilst": "while", "mum": "mom", "mums": "moms",
           "apologise": "apologize", "emphasise": "emphasize", "prioritise": "prioritize", "normalise": "normalize", "minimise": "minimize",
           "favour": "favor", "favourite": "favorite", "honour": "honor", "labour": "labor", "judgement": "judgment", "paediatric": "pediatric",
           "anaesthesia": "anesthesia", "oestrogen": "estrogen", "fulfil": "fulfill"}
BRITISH_NAMES = ["British Association for Counselling and Psychotherapy", "Counselling Connect", "CMHA Edmonton Counselling",
                 "Centre for Addiction and Mental Health"]
BRITISH_RE = re.compile(r"\b(" + "|".join(sorted(BRITISH, key=len, reverse=True)) + r")\b", re.I)
# Stock headings that say nothing about the topic (plan, section 6)
STOCK_HEADINGS = {
    "fa": ["از کجا شروع کنی", "از کجا شروع کنیم", "کی وقت کمک گرفتن است", "کی کمک بگیری", "کی کمک بگیرم", "حرف آخر", "سخن آخر", "سخن پایانی",
           "جمع بندی", "جمع‌بندی", "نتیجه گیری", "نتیجه‌گیری", "کلام آخر"],
    "en": ["where to start", "where to begin", "when to get support", "when to get help", "when to seek help", "a last word", "final thoughts",
           "conclusion", "the bottom line", "wrapping up", "key takeaways"],
}
CTA = {"fa": "/#precounsel", "en": "/en/#precounsel"}
IMAGE_PROMPT_BAD = ["text", "words", "letters", "sign", "signboard", "caption", "logo", "brand", "crying", "tears", "blood", "bloody", "wound",
                    "hospital", "syringe", "pills", "nude", "naked", "suicide", "self-harm", "weapon", "gun", "cartoon", "illustration", "painting", "anime"]
# No drug names or doses (content rules). Generic names in both scripts; classes are an open decision, so they are only warned.
DRUGS = ["sertraline", "fluoxetine", "escitalopram", "citalopram", "paroxetine", "venlafaxine", "duloxetine", "bupropion", "mirtazapine",
         "lorazepam", "alprazolam", "diazepam", "clonazepam", "quetiapine", "olanzapine", "risperidone", "aripiprazole", "lithium", "lamotrigine",
         "methylphenidate", "zolpidem", "سرترالین", "فلوکستین", "اس‌سیتالوپرام", "اسیتالوپرام", "سیتالوپرام", "پاروکستین", "ونلافاکسین",
         "دولوکستین", "بوپروپیون", "میرتازاپین", "لورازپام", "آلپرازولام", "دیازپام", "کلونازپام", "کوئتیاپین", "الانزاپین", "ریسپریدون",
         "آریپیپرازول", "لیتیوم", "لاموتریژین", "متیل‌فنیدیت", "ریتالین", "زولپیدم"]
DRUG_CLASSES = ["ssri", "snri", "benzodiazepine", "بنزودیازپین", "ضدافسردگی", "ضد افسردگی", "antidepressant"]
# Clinical words: an article that uses them is clinical («در تردید، بالینی»)
CLINICAL_WORDS = {
    "fa": ["اضطراب", "افسردگی", "پانیک", "حمله‌ی هراس", "حمله هراس", "وسواس", "سوگ", "تروما", "بی‌خوابی", "بی خوابی", "فرسودگی", "درمان", "روان‌درمانی",
           "اختلال", "نشانه", "علائم", "دلگرفتگی", "استرس"],
    "en": ["anxiety", "depression", "panic", "ocd", "grief", "trauma", "insomnia", "burnout", "therapy", "disorder", "symptom", "stress"],
}
# High-risk topics need the emergency paragraph with a real number
HIGH_RISK = {"fa": ["افسردگی", "خودکشی", "آسیب به خود", "پانیک", "حمله‌ی هراس", "سوگ", "اضطراب شدید", "ناامیدی", "تروما"],
             "en": ["depression", "suicid", "self-harm", "panic", "grief", "hopeless", "trauma"]}
EMERGENCY = re.compile(r"(۱۱۲|۹۱۱|۹۹۹|۰۰۰|۱۱۱|۹۸۸|۱۱۳|\b112\b|\b911\b|\b999\b|\b000\b|\b111\b|\b988\b|\b113\b|13 ?11 ?14|۱۳ ?۱۱ ?۱۴|116 ?123|۱۱۶ ?۱۲۳|اورژانس|emergency)", re.I)
TYPE_WORDS = {"definition": (900, 1300), "place": (900, 1400), "pillar": (2500, 4000)}
WORD_SLACK = 150      # the English version and edge cases: a warning inside the slack, an error beyond it

LGBTQ_HUBS = {"/lgbtq/", "/lgbtq/coming-out-to-family/", "/lgbtq/relationships/", "/lgbtq/gender-identity/",
              "/lgbtq/shame-and-guilt/", "/lgbtq/mixed-orientation-marriage/", "/lgbtq/loneliness-abroad/", "/lgbtq/for-parents/"}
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
def words(s): return len(s.split())
def sentences(t): return [x for x in re.split(r"(?<=[.!?؟])\s+", t) if x.strip()]

BANNED_OPENINGS = {"fa": ["فرض کن", "فرض کنید", "تصور کن", "تصور کنید"], "en": ["imagine", "picture", "let's say", "let us say", "say you"]}
SCENE_OPENING = {
    "fa": re.compile(r"^(ساعت|نیمه ?شب|نصف شب|صبح|ظهر|عصر|غروب|شب|آخر ماه|اول ماه|جمعه|شنبه|یکشنبه|دوشنبه|سه ?شنبه|چهارشنبه|پنج ?شنبه)[^.؟!،]{0,20} است[.،\s]"),
    "en": re.compile(r"^(it'?s|it is)\s+(\d|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|midnight|noon|early|late|the end|the start|friday|saturday|sunday|monday|tuesday|wednesday|thursday|morning|evening|night)\b"),
}
SIGNPOST = {
    "fa": re.compile(r"این نوشته(?! ?ها)|این مقاله|در این نوشته|این جا می بینیم|اینجا می بینیم|در ادامه می (خوانی|خوانید|بینیم|بینی|گوییم)"),
    "en": re.compile(r"\bthis (article|guide|post|piece)\b|\bin this (article|guide|post)\b|\bwe'?ll (look|explore|walk)\b|\bbelow,? we\b|\bread on\b"),
}

def load_domains():
    try: return json.load(open(ROOT / "site/source-domains.json", encoding="utf-8"))
    except Exception: return {}

def host_of(url): return (re.match(r"https://([^/:?#]+)", url) or [None, ""])[1].lower()

def domain_type(url, dom):
    h = host_of(url)
    for t in ("guideline", "review", "official", "study"):
        for d in dom.get(t, []):
            if h == d or h.endswith("." + d): return t
    return None

def shingles(t, k=3):
    w = re.sub(r"[^\w\s]", " ", norm(t)).split()
    return {tuple(w[i:i + k]) for i in range(max(0, len(w) - k + 1))}

def check_sources(lang, a, clinical, qtype, P, errs, warns):
    dom = load_domains()
    src = a.get("sources")
    if not isinstance(src, list) or not src:
        errs.append(P + 'no "sources" list — every article needs its sources (guide: «منبع»)'); return []
    urls = []
    tiers = {"guideline": 0, "review": 0, "official": 0, "study": 0}
    for i, x in enumerate(src, 1):
        Q = P + f"sources[{i}]: "
        if not isinstance(x, dict): errs.append(Q + "must be an object"); continue
        u = str(x.get("url", "")).strip()
        if not re.fullmatch(r"https://[^\s\"<>]+", u): errs.append(Q + "url must start with https://"); continue
        if u in urls: errs.append(Q + "listed twice"); continue
        urls.append(u)
        for k in ("title", "publisher"):
            if not str(x.get(k, "")).strip(): errs.append(Q + f"{k} missing")
        y = str(x.get("year", "")).strip()
        if not re.fullmatch(r"(19|20)\d\d", y): errs.append(Q + "year missing (4 digits, the year of the page or paper)")
        ev = str(x.get("evidence", "")).strip()
        if not ev: errs.append(Q + 'evidence missing: copy one sentence from the source page (max 25 words) that supports your text')
        elif words(ev) > 30: errs.append(Q + f"evidence has {words(ev)} words (max 25)")
        t = str(x.get("type", "")).strip()
        if t not in tiers: errs.append(Q + 'type must be guideline, review, official or study'); continue
        dt = domain_type(u, dom)
        if re.search(r"wikipedia\.org", u): errs.append(Q + "Wikipedia is never a source"); continue
        if dom and dt is None: errs.append(Q + f"{host_of(u)} is not in site/source-domains.json (news, magazines, clinic blogs and competitors are not sources)"); continue
        # a page of a journal or PubMed can be a review or a single study; a guideline needs a guideline body, "official" a public body
        ok = {"guideline": dt == "guideline", "official": dt in ("official", "guideline"),
              "review": dt in ("review", "study", "guideline"), "study": dt in ("review", "study")}[t]
        if dom and not ok: errs.append(Q + f'type "{t}" does not fit {host_of(u)} (that domain is a "{dt}" source)')
        tiers[t] += 1
    n = len(urls)
    n >= 2 or errs.append(P + f"{n} source(s) — at least 2")
    top = tiers["guideline"] + tiers["review"]
    if clinical:
        need = 2 if qtype == "pillar" else 1
        top >= need or errs.append(P + f"needs at least {need} source(s) of type guideline or review (a clinical guideline, classification or systematic review)")
    if qtype == "place" and tiers["official"] < 1:
        errs.append(P + 'a place article needs at least 1 "official" source of that country (government or public health body)')
    return urls

def check_lang(lang, a, d, slug, links, arts, retired, errs, warns):
    P = lang.upper() + ": "
    req = ["title", "seo_title", "meta_description", "excerpt", "body_html", "primary_keyword", "short_answer"]
    missing = [k for k in req if not isinstance(a.get(k), str) or not a[k].strip()]
    for k in missing: errs.append(P + f"missing {k}")
    if missing: return
    if lang == "fa" and re.search("[يك]", json.dumps(a, ensure_ascii=False)): errs.append(P + "Arabic ي/ك found")
    n = len(a["seo_title"]);        (30 <= n <= 60) or errs.append(P + f"seo_title {n} chars (30–60)")
    n = len(a["meta_description"]); (120 <= n <= 160) or errs.append(P + f"meta_description {n} chars (120–160)")
    len(a["excerpt"]) <= 200 or errs.append(P + "excerpt too long")
    kw = norm(a["primary_keyword"])
    kw in norm(a["title"] + " " + a["seo_title"]) or errs.append(P + "keyword not in title/seo_title")

    # short answer box: a complete answer on its own, 40–60 words, keyword in its first two sentences
    sa = text(a["short_answer"])
    n = words(sa)
    if n < 35 or n > 65: errs.append(P + f"short_answer has {n} words (40–60)")
    elif not 40 <= n <= 60: warns.append(P + f"short_answer has {n} words (aim for 40–60)")
    kw in norm(" ".join(sentences(sa)[:2])) or errs.append(P + "primary keyword not in the first two sentences of short_answer")
    for b in BANNED_OPENINGS[lang]:
        if norm(sa).startswith(norm(b)): errs.append(P + f"short_answer starts with «{b}»")

    body = a["body_html"]
    tags = {t.lower() for t in re.findall(r"<\s*([a-zA-Z0-9]+)", body)}
    bad = tags - ALLOWED
    if bad: errs.append(P + f"disallowed tags {sorted(bad)}")
    if re.search(r"<(?!a\s)[a-z0-9]+\s+[^>]*=", body, re.I): errs.append(P + "attributes on non-<a> tags")
    body.lstrip().startswith("<p>") or errs.append(P + "body must start with a paragraph <p>…</p> (no heading on top)")
    t = text(body)
    wc = words(t)
    lo, hi = TYPE_WORDS.get(d.get("question_type"), (900, 1400))
    if wc < 900 or wc > hi + WORD_SLACK * (3 if d.get("question_type") == "pillar" else 1): errs.append(P + f"{wc} words ({lo}–{hi} for {d.get('question_type')}; server min 900)")
    elif not lo <= wc <= hi: warns.append(P + f"{wc} words (aim for {lo}–{hi} for {d.get('question_type')})")

    # first paragraph: no stock scene, no signposting, and it does not repeat the short answer
    m = re.search(r"<p>(.*?)</p>", body, re.S)
    first = text(m.group(1)) if m else ""
    for b in BANNED_OPENINGS[lang]:
        if norm(first).startswith(norm(b)): errs.append(P + f"first paragraph starts with «{b}»"); break
    if SCENE_OPENING[lang].search(norm(first)): errs.append(P + "first paragraph opens with a clock/scene line")
    s1, s2 = shingles(sa), shingles(first)
    if s1 and s2 and len(s1 & s2) / max(1, min(len(s1), len(s2))) > 0.35:
        errs.append(P + "the first paragraph repeats the short answer — go on from it instead")
    found = SIGNPOST[lang].search(norm(t))
    if found: errs.append(P + f"the text introduces itself («{found.group(0)}») — cut it")

    h2 = [text(x) for x in re.findall(r"<h2>(.*?)</h2>", body, re.S)]
    h23 = h2 + [text(x) for x in re.findall(r"<h3>(.*?)</h3>", body, re.S)]
    len(h2) >= 3 or errs.append(P + f"only {len(h2)} H2")
    for h in h23:
        if norm(h).strip(" ؟?.:!") in [norm(x) for x in STOCK_HEADINGS[lang]]: errs.append(P + f"stock heading «{h}» — say something specific about this topic")

    clinical = bool(d.get("clinical"))
    if clinical:
        hh = str(a.get("help_heading", "")).strip()
        if not hh: errs.append(P + 'clinical article: add "help_heading" — the exact H2/H3 of the section on when to get help (and when it is urgent)')
        elif norm(hh) not in [norm(x) for x in h23]: errs.append(P + f'help_heading «{hh}» is not one of the article\'s H2/H3 headings')
    if any(norm(w) in norm(t) for w in HIGH_RISK[lang]) and not EMERGENCY.search(t):
        errs.append(P + "high-risk topic: add the short emergency paragraph with the local emergency number")

    hrefs = re.findall(r'<a href="([^"]+)">', body)
    dead = {("/en" if lang == "en" else "") + f"/blog/{x}/" for x in retired.get(lang, [])}
    allowed = ({l["url"] for l in links[lang]} | {a2["url"] for a2 in arts if a2.get("lang") == lang}) - dead
    internal = [h for h in hrefs if h.startswith("/")]
    for h in internal:
        if h in dead: errs.append(P + f"link to an article that is out of Google's index or merged: {h}")
        elif h not in allowed: errs.append(P + f"internal link not allowed: {h}")
        if h.rstrip("/").endswith("/" + slug): errs.append(P + "self link")
    for h in hrefs:
        if not h.startswith("/") and not h.startswith("https://"): errs.append(P + f"bad href {h}")
    most = 40 if d.get("question_type") == "pillar" else 6       # a pillar page links every article of its cluster
    3 <= len(internal) <= most or errs.append(P + f"{len(internal)} internal links (3–{most})")
    CTA[lang] in hrefs or errs.append(P + f"CTA {CTA[lang]} missing")
    if "/cities/perth/" in " ".join(hrefs) and lang == "fa" and re.search(r"(?<![\w‌])پرت(?![\w‌])(?! استرالیا)", t):
        errs.append(P + "write «پرت استرالیا», never «پرت» alone")

    urls = check_sources(lang, a, clinical, d.get("question_type"), P, errs, warns)
    external = sorted({h for h in hrefs if h.startswith("https://")})
    for h in external:
        if h not in urls: errs.append(P + f"outside link {h} is not in sources")
    for u in urls:
        if u not in external: errs.append(P + f"source {u} is not linked on the sentence it supports")
    # a number in a paragraph needs a source in that paragraph
    for blk in re.findall(r"<(p|li|td)>(.*?)</\1>", body, re.S):
        bt = text(blk[1])
        if re.search(r"\d+(\.\d+)?\s?%|[۰-۹]+(٫[۰-۹]+)?\s?٪|درصد|\bper ?cent\b|\bpercent\b", bt) and "https://" not in blk[1]:
            errs.append(P + f"a percentage without a source in the same paragraph: «{bt[:60]}…»")

    faq = a.get("faq") or []
    (len(faq) == 0 or 3 <= len(faq) <= 5) or errs.append(P + "FAQ needs 3–5 items")
    if lang == "en":
        prose = " ".join([a["title"], a["seo_title"], a["meta_description"], a["excerpt"], sa, t]
                         + [str(x.get("q", "")) + " " + str(x.get("a", "")) for x in faq if isinstance(x, dict)])
        for nm in BRITISH_NAMES: prose = prose.replace(nm, " ")
        low_hits, cap_hits = set(), set()
        for m in BRITISH_RE.finditer(prose):
            (low_hits if m.group(0).islower() else cap_hits).add(m.group(0))
        for w in sorted(low_hits): errs.append(P + f"British spelling «{w}» — write «{BRITISH[w.lower()]}» (American spelling only)")
        for w in sorted(cap_hits): warns.append(P + f"«{w}»: American spelling is «{BRITISH[w.lower()]}» — keep it only if it is part of a real name")
    low = norm(json.dumps(a, ensure_ascii=False))
    for b in BANNED[lang]:
        if norm(b) in low: errs.append(P + f"banned phrase: {b}")
    for b in DRUGS:
        if re.search(r"(?<![\w‌])" + re.escape(norm(b)) + r"(?![\w‌])", low): errs.append(P + f"no drug names: {b}")
    for b in DRUG_CLASSES:
        if norm(b) in low: warns.append(P + f"drug class «{b}» — allowed only in general terms, never with a dose (open decision)")
    if re.search(r"(\$|€|£|A\$|C\$)\s?\d|\d+\s?(دلار|یورو|پوند|تومان|ریال|dollars?|euros?|pounds?)\b", t, re.I):
        errs.append(P + "no prices in the text")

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


# Copy check (owner's decision, 2 Dey 1405): two articles of the blog must not share sentences. On 23 Dec 2026 two rewrites
# shared 20-33% of their 8-word phrases with a sister article, while every other pair was under 8%.
OVERLAP_MAX, OVERLAP_WARN = 0.10, 0.07

def prose_grams(d, lang, k=8):
    a = d.get(lang) if isinstance(d.get(lang), dict) else {}
    parts = [text(str(a.get("short_answer") or "")), text(str(a.get("body_html") or ""))]
    parts += [text(str(x.get("q", "")) + " " + str(x.get("a", ""))) for x in (a.get("faq") or []) if isinstance(x, dict)]
    w = re.sub(r"[^\w\s]", " ", norm(" ".join(parts))).split()
    return {" ".join(w[i:i + k]) for i in range(len(w) - k + 1)}

def check_overlap(d, slug, retired, errs, warns):
    newest = {}
    for f in sorted(glob.glob(str(ROOT / "drafts" / "*.json"))):
        try: o = json.load(open(f, encoding="utf-8"))
        except Exception: continue
        if o.get("slug") and o["slug"] != slug: newest[o["slug"]] = o
    for lang in ("fa", "en"):
        mine = prose_grams(d, lang)
        if not mine: continue
        for s, o in newest.items():
            if s in retired.get("fa", []): continue
            g = prose_grams(o, lang)
            if not g: continue
            both = mine & g
            r = len(both) / min(len(mine), len(g))
            if r > OVERLAP_MAX:
                errs.append(f'{lang.upper()}: {r:.0%} of the phrases are the same as /blog/{s}/ (max {OVERLAP_MAX:.0%}) — change the angle and the order of sections, not only the words; e.g. «{sorted(both)[0]}»')
            elif r > OVERLAP_WARN: warns.append(f"{lang.upper()}: {r:.0%} of the phrases are the same as /blog/{s}/")


def main(path):
    d = json.load(open(path, encoding="utf-8"))
    links = json.load(open(ROOT / "site/links.json", encoding="utf-8"))
    arts = json.load(open(ROOT / "site/articles.json", encoding="utf-8"))
    try: retired = json.load(open(ROOT / "site/retired.json", encoding="utf-8")).get("noindex", {})
    except Exception: retired = {}
    errs, warns = [], []
    slug = d.get("slug", "")
    re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug) and len(slug) <= 60 or errs.append("bad slug")
    update = bool(d.get("update_of"))
    if update:
        d["update_of"] == slug or errs.append('"update_of" must be the same as "slug"')
        for lang in ("fa", "en"):
            any(x.get("slug") == slug and x.get("lang") == lang for x in arts) or errs.append(f"update_of: no published {lang} article with slug {slug}")
        isinstance(d.get("update_note"), str) and d["update_note"].strip() or errs.append('update: add "update_note" — one Persian line saying what changed')
        if slug in retired.get("fa", []): errs.append("this article is out of Google's index (site/retired.json); it is not updated")
    elif d.get("replace_legacy"):
        any(l["url"] == f"/blog/{slug}/" for l in links["fa"]) or errs.append("replace_legacy: /blog/<slug>/ must be an old page listed in site/links.json")
    else:
        if any(x.get("slug") == slug for x in arts): errs.append("slug already drafted before")
        check_repeat(slug, arts, links, errs, warns)
    pathlib.Path(path).name.endswith(f"-{slug}.json") or errs.append("file name must be YYYY-MM-DD-<slug>.json")

    d.get("question_type") in TYPE_WORDS or errs.append('question_type must be "definition", "place" or "pillar" (sets the length)')
    isinstance(d.get("clinical"), bool) or errs.append('clinical must be true or false (true for anything about symptoms, conditions, treatment or when to get help)')
    if d.get("clinical") is False:
        for lang in ("fa", "en"):
            a = d.get(lang) or {}
            hits = [w for w in CLINICAL_WORDS[lang] if norm(w) in norm(text(str(a.get("body_html", ""))))]
            if len(hits) >= 2: errs.append(f'{lang.upper()}: the text talks about {", ".join(hits[:3])} — "clinical" must be true (when in doubt, clinical)'); break

    iq = d.get("image_queries")
    new_cover = bool(d.get("new_cover"))
    if update and not new_cover: iq = d.get("image_queries") or ["kept cover", "kept cover"]
    if not (isinstance(iq, list) and 2 <= len(iq) <= 3 and all(isinstance(q, str) and 2 <= len(q.split()) <= 5 and q.isascii() for q in iq)):
        errs.append("image_queries must be 2–3 short English phrases")
    elif any(w in " ".join(iq).lower() for w in ["iranian", "persian", "anxiety", "depression", "therapy", "suicide", "crying"]):
        errs.append("image_queries: use concrete visual scenes, not abstract/sensitive words")
    ip = d.get("image_prompt")
    if update and not new_cover and not ip: ip = None
    elif not isinstance(ip, str) or not ip.strip():
        errs.append("image_prompt missing: 1–3 English sentences describing this article's cover scene")
    else:
        n = len(ip.split())
        if not ip.isascii(): errs.append("image_prompt must be English")
        elif n < 15 or n > 80: errs.append(f"image_prompt has {n} words (15–80)")
        low = ip.lower()
        bad = [w for w in IMAGE_PROMPT_BAD if re.search(r"\b" + re.escape(w) + r"\b", low)]
        if bad: errs.append("image_prompt: remove " + ", ".join(bad))
        # covers must show the subject: a person doing the thing the article is about, not a still life of symbolic objects
        if re.search(r"\b(estekan|tea glass(es)?|persian tea)\b", low):
            errs.append("image_prompt: no tea glass / estekan — it was on almost every cover; show the article's own situation instead")
        if not re.search(r"\b(man|men|woman|women|couple|father|mother|parents?|dad|mum|mom|teen(ager)?s?|girl|boy|child(ren)?|kids?|family|person|people|student|colleagues?|wife|husband|son|daughter|grandmother|grandfather|siblings?|friends?|hands?)\b", low):
            errs.append("image_prompt: show a person (or their hands) doing what the article is about; a still life of objects does not tell the topic")
        def grams(t):
            w = re.findall(r"[a-z]+", t.lower()); return {" ".join(w[i:i + 4]) for i in range(len(w) - 3)}
        mine = grams(ip)
        for f in sorted(glob.glob(str(ROOT / "drafts" / "*.json")))[-40:]:
            if os.path.basename(f) == os.path.basename(path): continue
            try: other = json.load(open(f, encoding="utf-8")).get("image_prompt") or ""
            except Exception: continue
            g = grams(other)
            if mine and g and len(mine & g) / min(len(mine), len(g)) > 0.3:
                errs.append("image_prompt is too close to the cover of " + os.path.basename(f) + "; describe a different scene"); break

    # byline: Nik-Negar articles are «تحریریه نیک‌مایند» (team); the doctor's own monthly articles and the political article keep a person
    topic = next((x for x in json.load(open(ROOT / "topics.json", encoding="utf-8")) if x.get("id") == d.get("topic_id")), {})
    political = d.get("track") == "political-psychology" or topic.get("cluster") == "politics"
    doctor = d.get("track") == "doctor"
    if political:
        d.get("track") == "political-psychology" or errs.append('politics topic: add "track": "political-psychology"')
        d.get("byline") == POLITICS_BYLINE or errs.append(f'politics topic: add "byline": "{POLITICS_BYLINE}"')
        if isinstance(ip, str):
            pol = [w for w in POLITICS_IMAGE_BAD if re.search(r"\b" + re.escape(w) + r"\b", ip.lower())]
            if pol: errs.append("image_prompt: no political imagery (" + ", ".join(pol) + ")")
    elif doctor:
        d.get("byline") == "main" or errs.append('a "track": "doctor" article carries "byline": "main"')
    else:
        d.get("byline") == "team" or errs.append('add "byline": "team" — Nik-Negar articles are published as «تحریریه نیک‌مایند»')

    lgbtq = d.get("track") == "lgbtq" or topic.get("cluster") == "lgbtq"
    if lgbtq:
        d.get("track") == "lgbtq" or errs.append('lgbtq topic: add "track": "lgbtq"')
        slug.startswith("lgbtq-") or errs.append('lgbtq topic: slug must start with "lgbtq-"')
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
            all_text = norm(text(body) + " " + " ".join(str(a.get(k, "")) for k in ("title", "seo_title", "meta_description", "excerpt", "short_answer"))
                            + " " + " ".join(str(x.get("q", "")) + " " + str(x.get("a", "")) for x in a.get("faq", []) if isinstance(x, dict)))
            hit = [w for w in LGBTQ_BANNED[lang] if norm(w) in all_text]
            if hit: errs.append(f"{lang.upper()}: lgbtq article uses banned wording: " + ", ".join(hit))
    hub = topic.get("hub", "")
    for lang in ["fa", "en"]:
        if not isinstance(d.get(lang), dict): errs.append(f"{lang} version missing"); continue
        check_lang(lang, d[lang], d, slug, links, arts, retired, errs, warns)
        body = d[lang].get("body_html") or ""
        if hub and hub.startswith(("/cities/", "/countries/", "/afghan/")) and not update:
            h = hub if lang == "fa" else "/en" + hub
            f'href="{h}"' in body or errs.append(f"{lang.upper()}: link the hub page {h}")
        if political:
            href = POLITICS_AUTHOR_PAGE[lang]
            href in body or warns.append(f"{lang.upper()}: link to Ms. Nikdanesh's page ({href})")
    check_overlap(d, slug, retired, errs, warns)
    for w in warns: print("WARN ", w)
    for e in errs: print("ERROR", e)
    print("OK" if not errs else f"{len(errs)} error(s)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main(sys.argv[1])
