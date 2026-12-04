#!/usr/bin/env python3
"""City and country pages of iranian.nikmindclinic.com: new local content, less shared template.

    sudo -u mrnazif python3 cities-pages.py <content.json>

<content.json> holds one entry per page (see kit/hosts/nikmind/cities/). For each page it:
  1. replaces the city block (from <section id="city"> up to <section id="how">) with the page's own sections;
  2. switches off the shared home-page blocks (how, precounsel, services, licensed, pricing, latest-articles):
     each becomes an empty, never-shown stub (data-page="off") that keeps every element id, so the
     site's script still finds them and nothing breaks;
  3. shows only the page's 4-6 therapists (data-pick on #homeTherapists; Dr. Nikdanesh first);
  4. keeps only the page's chosen Google reviews;
  5. replaces the FAQ in all three places (visible HTML, FAQPage JSON-LD, DATA.faqs in the script);
  6. rewrites hero lines, meta/og description, the therapists heading, the FAQ heading and the final call to action.
A page is written only if every step found its anchor and the result passes the checks (JSON-LD valid,
same FAQ count in HTML / JSON-LD / script, ends with </html>). Otherwise it is left as it is and reported.
Every written file is backed up first (/home/mrnazif/backup-cities-<time>/), and the sitemap's <lastmod> of
the written pages is set to today. Run it as the site's user (sudo -u mrnazif).
"""
import html as H, json, os, re, shutil, sys, time

PUB = "/home/mrnazif/domains/iranian.nikmindclinic.com/public_html"
BK = "/home/mrnazif/backup-cities-" + time.strftime("%Y%m%d-%H%M%S")
OFF = ["how", "precounsel", "services", "licensed", "pricing", "latest-articles"]
JS_OLD = '$("#homeTherapists").innerHTML = DATA.therapists.map(dirCardHTML).join("");'
JS_NEW = ('{ const hp = $("#homeTherapists"); const pk = (hp.dataset.pick || "").split(",").filter(Boolean); '
          'hp.innerHTML = (pk.length ? pk.map((s) => DATA.therapists.find((t) => t.slug === s)).filter(Boolean) '
          ': DATA.therapists).map(dirCardHTML).join(""); }')
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


class Skip(Exception):
    pass


def sections(h):
    """(start, end, tag) of every <section ...> block, nesting respected"""
    out = []
    for m in re.finditer(r'<section\b[^>]*>', h):
        depth = 0
        for t in re.finditer(r'<(/?)section\b[^>]*>', h[m.start():]):
            depth += -1 if t.group(1) else 1
            if depth == 0:
                out.append((m.start(), m.start() + t.end(), m.group(0)))
                break
    return out


def sec_by_id(h, sid):
    for s, e, tag in sections(h):
        if re.search(r'\bid="' + re.escape(sid) + '"', tag):
            return s, e, tag
    return None


def sec_containing(h, marker):
    i = h.find(marker)
    best = None
    for s, e, tag in sections(h):
        if s < i < e and (best is None or s > best[0]):
            best = (s, e, tag)
    return best


def stub(block):
    """keep the section tag (switched off) and every element with an id, empty"""
    head = re.match(r'<section\b[^>]*>', block).group(0)
    head2 = re.sub(r'data-page="[^"]*"', 'data-page="off"', head)
    if 'hidden' not in head2:
        head2 = head2[:-1] + ' hidden>'
    stubs = []
    for t in re.finditer(r'<(\w+)\b[^>]*\bid="[^"]+"[^>]*>', block[len(head):]):
        tag = t.group(1).lower()
        if tag == 'section':
            continue
        stubs.append(t.group(0) + ('' if tag in ('input', 'img', 'br', 'hr', 'source', 'meta', 'link') else '</' + tag + '>'))
    return head2 + ''.join(stubs) + '</section>'


def js_array(src, key):
    """(start, end) of the JS array literal after `key: [` (strings respected)"""
    m = re.search(r'\n(\s*)' + key + r':\s*\[', src)
    if not m:
        raise Skip(key + ' array not found')
    i = m.end() - 1
    depth = 0; q = None; j = i
    while j < len(src):
        c = src[j]
        if q:
            if c == '\\':
                j += 2; continue
            if c == q:
                q = None
        elif c in '"\'`':
            q = c
        elif c in '[{':
            depth += 1
        elif c in ']}':
            depth -= 1
            if depth == 0:
                return i, j + 1
        j += 1
    raise Skip(key + ' array not closed')


def split_top(arr):
    """top-level {...} items of a JS array literal"""
    out = []; depth = 0; q = None; st = None; j = 0
    while j < len(arr):
        c = arr[j]
        if q:
            if c == '\\':
                j += 2; continue
            if c == q:
                q = None
        elif c in '"\'`':
            q = c
        elif c == '{':
            if depth == 0:
                st = j
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                out.append(arr[st:j + 1])
        j += 1
    return out


def jstr(s):
    return json.dumps(s, ensure_ascii=False)


def set_meta(h, prop, attr, val):
    pat = re.compile(r'(<meta ' + attr + '="' + re.escape(prop) + r'" content=")[^"]*(")')
    if not pat.search(h):
        raise Skip('meta ' + prop)
    return pat.sub(lambda m: m.group(1) + H.escape(val, quote=True) + m.group(2), h, count=1)


def sub1(h, pat, repl, what, flags=0):
    n = len(re.findall(pat, h, flags))
    if n != 1:
        raise Skip(f'{what}: found {n}')
    return re.sub(pat, repl, h, count=1, flags=flags)


def transform(h, p):
    notes = []
    # 1. head
    h = set_meta(h, 'description', 'name', p['description'])
    h = set_meta(h, 'og:description', 'property', p['description'])
    # 2. hero
    top = sec_by_id(h, 'top')
    if not top:
        raise Skip('hero')
    s, e, _ = top
    blk = h[s:e]
    blk = sub1(blk, r'(<h1[^>]*>[\s\S]*?<span class="grad-text">)[\s\S]*?(</span>)', lambda m: m.group(1) + p['h1_sub'] + m.group(2), 'h1 line 2')
    blk = sub1(blk, r'(<p class="hero-tagline">)[\s\S]*?(</p>)', lambda m: m.group(1) + p['tagline'] + m.group(2), 'tagline')
    blk = sub1(blk, r'(<p class="hero-subtitle">)[\s\S]*?(</p>)', lambda m: m.group(1) + p['subtitle'] + m.group(2), 'subtitle')
    h = h[:s] + blk + h[e:]
    # 3. city block
    a = sec_by_id(h, 'city'); b = sec_by_id(h, 'how')
    if not a or not b or b[0] < a[0]:
        raise Skip('city block anchors')
    s0 = a[0]
    pre = re.search(r'(<!--[^>]*-->\s*)$', h[:s0])
    if pre:
        s0 = pre.start()
    e0 = b[0]
    pre = re.search(r'(<!--[^>]*-->\s*)$', h[:e0])
    if pre:
        e0 = pre.start()
    h = h[:s0] + p['sections_html'].strip() + '\n\n' + h[e0:]
    # 4. shared blocks off
    for sid in OFF:
        x = sec_by_id(h, sid)
        if not x:
            notes.append('no #' + sid); continue
        s, e, _ = x
        h = h[:s] + stub(h[s:e]) + h[e:]
    # 5. therapists
    x = sec_containing(h, 'id="homeTherapists"')
    if not x:
        raise Skip('therapists section')
    s, e, _ = x
    blk = h[s:e]
    th = p['therapists']
    blk = sub1(blk, r'(<span class="eyebrow reveal">)[\s\S]*?(</span>)', lambda m: m.group(1) + th['eyebrow'] + m.group(2), 'therapists eyebrow')
    blk = sub1(blk, r'(<h2 class="reveal">)[\s\S]*?(</h2>)', lambda m: m.group(1) + th['h2'] + m.group(2), 'therapists h2')
    blk = sub1(blk, r'(<div class="section-head"[^>]*>[\s\S]*?<p class="reveal">)[\s\S]*?(</p>)', lambda m: m.group(1) + th['p'] + m.group(2), 'therapists p')
    m = re.search(r'(<div class="dir-carousel" id="homeTherapists")([^>]*>)([\s\S]*?)(</div>\s*<button class="crsl-btn next")', blk)
    if not m:
        raise Skip('homeTherapists container')
    cards = {c.group(1): c.group(0) for c in re.finditer(r'<article class="dir-card" data-profile="([^"]+)">[\s\S]*?</article>', m.group(3))}
    miss = [sl for sl in th['pick'] if sl not in cards]
    if miss:   # the script still shows them; only the pre-rendered copy is missing
        notes.append('not pre-rendered: ' + ','.join(miss))
    inner = '\n' + '\n'.join(cards[sl] for sl in th['pick'] if sl in cards) + '\n'
    tail = re.sub(r'\s*data-pick="[^"]*"', '', m.group(2))
    blk = blk[:m.start()] + m.group(1) + ' data-pick="' + ','.join(th['pick']) + '"' + tail + inner + m.group(4) + blk[m.end():]
    h = h[:s] + blk + h[e:]
    if JS_OLD in h:
        h = h.replace(JS_OLD, JS_NEW, 1)
    elif JS_NEW not in h:
        raise Skip('therapist render line')
    # 6. reviews: keep the chosen ones (DATA.reviews and the pre-rendered cards).
    #    A page already trimmed by an earlier run (DATA.reviews has exactly len(keep) items) is left as it is,
    #    and in both cases the pre-rendered cards are matched to DATA.reviews by author name.
    i, j = js_array(h, 'reviews')
    revs = split_top(h[i:j])
    keep = p['reviews']
    if len(revs) == len(keep) and len(revs) < 5:
        kept = revs
    elif revs and max(keep) < len(revs):
        kept = [revs[k] for k in keep]
        h = h[:i] + '[' + ', '.join(kept) + ']' + h[j:]
    else:
        raise Skip('reviews')
    authors = [re.search(r'author:\s*"([^"]+)"', r).group(1) for r in kept]
    m = re.search(r'(id="reviewTrack"[^>]*>)([\s\S]*?)(</div>\s*<button class="carousel-btn next")', h)
    if m:
        items = re.findall(r'<div class="review">[\s\S]*?</article>\s*</div>', m.group(2))
        by = {}
        for it in items:
            a = re.search(r'<p class="review-author">([^<]+)</p>', it)
            if a:
                by.setdefault(a.group(1).strip(), it)
        if all(a in by for a in authors):
            h = h[:m.start(2)] + '\n' + '\n'.join(by[a] for a in authors) + '\n' + h[m.end(2):]
        else:
            notes.append('review cards not pre-rendered as expected (%d)' % len(items))
    h = re.sub(r'(id="reviewDots"[^>]*>)[\s\S]*?(</div>)', r'\1\2', h, count=1)
    # 7. FAQ, three places
    faqs = p['faqs']
    i, j = js_array(h, 'faqs')
    h = h[:i] + '[\n' + ',\n'.join('    { q: %s, a: %s }' % (jstr(f['q']), jstr(f['a'])) for f in faqs) + '\n  ]' + h[j:]
    m = re.search(r'(<div class="faq-list[^"]*" id="faqList"[^>]*>)([\s\S]*?)(</div>\s*</div>\s*</div>\s*</section>)', h)
    if not m:
        raise Skip('faqList')
    t = re.search(r'<div class="faq-item"[\s\S]*?<div class="faq-a"><div class="faq-a-inner">[\s\S]*?</div></div>\s*</div>', m.group(2))
    if not t:
        raise Skip('faq item template')
    tpl = t.group(0)
    items = []
    for f in faqs:
        it = re.sub(r'(<span class="lead"><svg[^>]*><use[^>]*></use></svg>)[\s\S]*?(</span>)', lambda x: x.group(1) + H.escape(f['q'], quote=False) + x.group(2), tpl, count=1)
        it = re.sub(r'(<div class="faq-a-inner">)[\s\S]*?(</div>)', lambda x: x.group(1) + H.escape(f['a'], quote=False) + x.group(2), it, count=1)
        items.append('    ' + it.strip())
    h = h[:m.start(2)] + '\n' + '\n'.join(items) + '\n' + h[m.end(2):]
    faq = sec_by_id(h, 'faq')
    s, e, _ = faq
    blk = sub1(h[s:e], r'(<h2 class="reveal"[^>]*>)[\s\S]*?(</h2>)', lambda x: x.group(1) + p['faq_h2'] + x.group(2), 'faq h2')
    h = h[:s] + blk + h[e:]
    done = 0
    def ld(mm):
        nonlocal done
        try:
            d = json.loads(mm.group(2))
        except Exception:
            raise Skip('JSON-LD not valid before the change')
        nodes = d['@graph'] if isinstance(d, dict) and '@graph' in d else (d if isinstance(d, list) else [d])
        for n in nodes:
            if isinstance(n, dict) and n.get('@type') == 'FAQPage':
                n['mainEntity'] = [{"@type": "Question", "name": f['q'], "acceptedAnswer": {"@type": "Answer", "text": f['a']}} for f in faqs]
                done += 1
        return mm.group(1) + json.dumps(d, ensure_ascii=False) + mm.group(3)
    h = LD.sub(ld, h)
    if done != 1:
        raise Skip('FAQPage blocks: %d' % done)
    # 8. final call to action
    x = sec_by_id(h, 'city-cta')
    if not x:
        raise Skip('city-cta')
    s, e, _ = x
    c = p['cta']
    blk = h[s:e]
    blk = sub1(blk, r'(<span class="eb">)[\s\S]*?(</span>)', lambda m: m.group(1) + c['eb'] + m.group(2), 'cta eb')
    blk = sub1(blk, r'(<h2>)[\s\S]*?(</h2>)', lambda m: m.group(1) + c['h2'] + m.group(2), 'cta h2')
    blk = sub1(blk, r'(<div class="box[^"]*">[\s\S]*?<p>)[\s\S]*?(</p>)', lambda m: m.group(1) + c['p'] + m.group(2), 'cta p')
    h = h[:s] + blk + h[e:]
    # checks
    if not h.rstrip().endswith('</html>'):
        raise Skip('page end')
    for mm in LD.finditer(h):
        json.loads(mm.group(2))
    body = re.sub(r'<script\b[\s\S]*?</script>', '', h)
    n_html = len(re.findall(r'<div class="faq-item"', body))
    if n_html != len(faqs):
        raise Skip(f'FAQ count html {n_html} != {len(faqs)}')
    ids = re.findall(r'\bid="([^"]+)"', h)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        raise Skip('duplicate ids: ' + ','.join(dup[:5]))
    return h, notes


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    pages = json.load(open(sys.argv[1], encoding='utf-8'))
    root = sys.argv[2] if len(sys.argv) > 2 else PUB
    ok, bad = [], []
    for p in pages:
        f = os.path.join(root, p['path'])
        if not os.path.isfile(f):
            bad.append(p['path'] + ' (missing)'); continue
        raw = open(f, encoding='utf-8').read()
        try:
            new, notes = transform(raw, p)
        except Skip as e:
            bad.append(f"{p['path']} ({e})"); continue
        if root == PUB:
            dst = os.path.join(BK, p['path']); os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(f, dst)
        tmp = f + '.tmp'
        open(tmp, 'w', encoding='utf-8').write(new)
        shutil.copymode(f, tmp)
        os.replace(tmp, f)
        ok.append(f"{p['path']}  {len(raw)//1024}KB -> {len(new)//1024}KB" + (('  [' + '; '.join(notes) + ']') if notes else ''))
    print('WRITTEN (%d):' % len(ok)); print('\n'.join('  ' + x for x in ok))
    print('LEFT AS IS (%d):' % len(bad)); print('\n'.join('  ' + x for x in bad))
    if ok and root == PUB:
        sm = os.path.join(PUB, 'sitemap.xml')
        if os.path.isfile(sm):
            x = open(sm, encoding='utf-8').read(); n = 0
            for p in pages:
                if not any(o.startswith(p['path'] + ' ') for o in ok):
                    continue
                url = 'https://iranian.nikmindclinic.com/' + p['path'].replace('index.html', '')
                x, k = re.subn(r'(<loc>' + re.escape(url) + r'</loc>\s*<lastmod>)[^<]*(</lastmod>)', r'\g<1>' + time.strftime('%Y-%m-%d') + r'\g<2>', x)
                n += k
            if n:
                dst = os.path.join(BK, 'sitemap.xml'); shutil.copy2(sm, dst)
                open(sm + '.tmp', 'w', encoding='utf-8').write(x); shutil.copymode(sm, sm + '.tmp'); os.replace(sm + '.tmp', sm)
            print('sitemap lastmod updated:', n)
        print('backup:', BK)


if __name__ == '__main__':
    main()
