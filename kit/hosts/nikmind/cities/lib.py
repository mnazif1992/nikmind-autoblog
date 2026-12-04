"""Small HTML helpers for the city pages; the markup uses the site's own components (city-card, city-topic, ...)."""
from urllib.parse import quote

WA = "989017235974"
TONES = ["tone-mint", "tone-powder", "tone-coral", "tone-sand", "tone-peach"]
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa_num(n):
    return str(n).translate(FA_DIGITS)


def ic(name, style=""):
    st = f' style="{style}"' if style else ""
    return f'<svg class="ic"{st}><use href="#{name}"></use></svg>'


def num(x):
    """a phone number or code, kept left-to-right inside Persian text"""
    return f'<bdi class="num" dir="ltr">{x}</bdi>'


def head(eyebrow, h2, p=None, eyebrow_icon=None, small=False):
    eb = (ic(eyebrow_icon) if eyebrow_icon else "") + eyebrow
    st = ' style="font-size:clamp(1.15rem,3vw,1.5rem)"' if small else ""
    out = f'    <div class="section-head">\n      <span class="eyebrow reveal">{eb}</span>\n      <h2 class="reveal"{st}>{h2}</h2>\n'
    if p:
        out += f'      <p class="reveal">{p}</p>\n'
    return out + '    </div>\n'


def src(links):
    """links: [(url, label)]"""
    a = "، ".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer">{t}</a>' for u, t in links)
    return f'<p class="city-src">{a}</p>'


def card(h3, body, n=None, tone=None, icon=None, sources=None, extra="", ours=False, lang="fa"):
    pre = ""
    if n is not None:
        pre = f'<span class="n {tone or TONES[(n - 1) % 5]}">{fa_num(f"{n:02d}") if lang == "fa" else f"{n:02d}"}</span>'
    elif icon:
        pre = ic(icon, "color:var(--mint)" if ours else "color:var(--primary)")
    ps = body if isinstance(body, list) else [body]
    out = f'      <article class="city-card reveal{" ours" if ours else ""}">\n        <h3>{pre}{h3}</h3>\n'
    out += "".join(f'        <p>{p}</p>\n' for p in ps)
    if extra:
        out += "        " + extra + "\n"
    if sources:
        out += "        " + src(sources) + "\n"
    return out + '      </article>\n'


def cards(items):
    return '    <div class="city-cards">\n' + "".join(items) + '    </div>\n'


def booking(label, source, topic=None, kind=None, cls="btn btn-outline", icon=None):
    t = f' data-topic="{topic}"' if topic else ""
    k = f' data-type="{kind}"' if kind else ""
    i = ic(icon) if icon else ""
    return f'<button class="{cls}" data-booking=""{k}{t} data-source="{source}">{i}{label}</button>'


def topic(icon, tone, h3, p, source, topic_name, read=None, lang="fa"):
    lab = "رزرو در این موضوع" if lang == "fa" else "Book for this"
    rd = f'<a href="{read[0]}">{read[1]}</a>' if read else ""
    return (f'      <article class="city-topic reveal">\n        <h3><span class="i {tone}">{ic(icon)}</span>{h3}</h3>\n'
            f'        <p>{p}</p>\n        <div class="acts">{rd}{booking(lab, source, topic=topic_name)}</div>\n      </article>\n')


def topics(items):
    return '    <div class="city-topics">\n' + "".join(items) + '    </div>\n'


def clock(tz, label_here, label_tehran, lang="fa", locale=None):
    loc = locale or ("fa-IR" if lang == "fa" else "en-AU")
    return (f'<div class="city-clock" data-city-clock data-tz-a="{tz}" data-tz-b="Asia/Tehran" data-locale="{loc}">'
            f'<div><p class="t" data-a>--:--</p><p class="l">{label_here}</p></div>'
            f'<div><p class="t" data-b>--:--</p><p class="l">{label_tehran}</p></div></div>')


def wa_link(text, label, cls="btn btn-outline"):
    return (f'<a class="{cls}" href="https://wa.me/{WA}?text={quote(text)}" target="_blank" rel="noopener noreferrer">'
            f'{ic("i-message", "color:#22a35a")}{label}</a>')


def inline_cta(h3, p, source, wa_text, lang="fa"):
    b = "رزرو جلسه" if lang == "fa" else "Book a session"
    w = "پیام در واتس‌اپ" if lang == "fa" else "Message us on WhatsApp"
    return (f'    <div class="city-cta reveal">\n      <h3>{h3}</h3>\n      <p>{p}</p>\n      <div class="row">\n'
            f'        {booking(b, source, cls="btn btn-primary", icon="i-calendar-heart")}\n        {wa_link(wa_text, w)}\n'
            f'      </div>\n    </div>\n')


def crisis(h3, p):
    return f'    <div class="city-crisis reveal" role="note">\n      <h3>{ic("i-alert")}{h3}</h3>\n      <p>{p}</p>\n    </div>\n'


def reading(title, links, lang="fa"):
    arr = ic("i-arrow-left") if lang == "fa" else '<svg class="ic" style="transform:scaleX(-1)"><use href="#i-arrow-left"></use></svg>'
    a = "".join(f'<a href="{u}"><span>{t}</span>{arr}</a>' for u, t in links)
    return (f'    <div class="section-head" style="margin-top:2.5rem">\n      <h2 class="reveal" style="font-size:clamp(1.15rem,3vw,1.5rem)">{title}</h2>\n'
            f'    </div>\n    <div class="city-read reveal">{a}</div>\n')


def others(label, links):
    a = "".join(f'<a href="{u}">{t}</a>' for u, t in links)
    return f'    <div class="section-head" style="margin-top:2.5rem"><p class="reveal">{label}</p></div><div class="city-others reveal">{a}</div>\n'


def section(sid, inner, cls="section", comment=None):
    c = f"<!-- ===================== {comment} ===================== -->\n" if comment else ""
    return (f'{c}<section data-page="home" id="{sid}" class="{cls}">\n  <div class="container" style="max-width:52rem">\n'
            f'{inner}  </div>\n</section>\n')


def prose(paragraphs):
    return "".join(f'    <p class="reveal" style="margin-top:1rem;font-size:.97rem;line-height:2;color:var(--muted-foreground)">{p}</p>\n' for p in paragraphs)


def clock_block(tz, place, lang="fa", locale=None):
    """live clock of the city beside Tehran, with one line saying any session time is fine (no hours, no emphasis)"""
    if lang == "fa":
        c = clock(tz, f"الان در {place}", "الان در تهران", "fa", locale)
        note = "وقت جلسه را هر ساعتی که برایت راحت باشد می‌گذاریم."
    else:
        c = clock(tz, f"Now in {place}", "Now in Tehran", "en", locale)
        note = "We'll book your session for whatever time suits you."
    return (f'    <div class="reveal" style="margin-top:1.75rem">{c}'
            f'<p style="text-align:center;font-size:.85rem;color:var(--muted-foreground);margin-top:.6rem">{note}</p></div>\n')
