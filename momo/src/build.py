"""Builds the static portfolio site from content.py into the site root.

Usage: python3 src/build.py   (run from the site folder)
Every text appears in English and Vietnamese; assets/lang.js shows one at a time.
"""
import html
import re
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SITE, HOME, PROJECTS, ACTIVITY_PAGES  # noqa: E402
ENGLISH_ONLY = SITE.get("english_only", False)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def t(pair, tag="span", cls=""):
    """Render an (en, vi) pair as two language-tagged elements."""
    en, vi = pair if isinstance(pair, (tuple, list)) else (pair, pair)
    c = f' class="{cls}"' if cls else ""
    if en == vi:
        return f"<{tag}{c}>{en}</{tag}>"
    return f'<{tag}{c} lang="en">{en}</{tag}><{tag}{c} lang="vi">{vi}</{tag}>'


ICONS = {
    "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M9 14h6M9 17h4"/></svg>',
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>',
    "flask": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M9 3h6M10 3v6L4 19a1.5 1.5 0 0 0 1.3 2h13.4A1.5 1.5 0 0 0 20 19l-6-10V3"/><path d="M7 15h10"/></svg>',
    "people": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14a5 5 0 0 1 4.5 5"/></svg>',
    "compass": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/></svg>',
    "spark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/></svg>',
}


SITE_URL = "https://tampham10.github.io/momo/"


def head(title, prefix, desc, path="", image="assets/img/og.jpg"):
    te, tv = title
    url = SITE_URL + path
    img_url = SITE_URL + image
    try:
        from PIL import Image as _I
        _w, _h = _I.open(os.path.join(ROOT, image)).size
        dims = f'\n<meta property="og:image:width" content="{_w}">\n<meta property="og:image:height" content="{_h}">'
    except Exception:
        dims = ""
    return f"""<!doctype html>
<html lang="en" data-lang="en"{" data-en-only" if ENGLISH_ONLY else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(te)}</title>
<meta name="claude:search" content="Personal portfolio website of a product lead, in English. Visitors read case studies of products, key results, a career timeline and contact details. Soft mint and peach pastel design.">
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(te)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tâm Phạm · Product Team Leader">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="{url}">
<meta name="robots" content="noindex">
<meta property="og:image" content="{img_url}">
<meta property="og:image:secure_url" content="{img_url}">
<meta property="og:image:type" content="image/jpeg">{dims}
<meta property="og:image:alt" content="{html.escape(te)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(te)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{img_url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/style.css">
<script src="{prefix}assets/lang.js"></script>
</head>
<body>
<span hidden data-title-en="{html.escape(te)}" data-title-vi="{html.escape(tv)}"></span>
<header class="site-head"><div class="wrap">
  <a class="brand" href="{prefix}index.html">Tâm Phạm</a>
  <nav class="nav" aria-label="Main">
    <a href="{prefix}index.html#work">{t(("Work", "Dự án"))}</a>
    <a class="hide-sm" href="{prefix}index.html#leadership">{t(("How I lead &amp; work", "Cách tôi làm việc"))}</a>
    <a class="hide-sm" href="{prefix}index.html#skills">{t(("Skills", "Kỹ năng"))}</a>
    <a class="hide-sm" href="{prefix}index.html#testimonials">{t(("What people say", "Nhận xét"))}</a>
    <a class="hide-sm" href="{prefix}index.html#activities">{t(("Activities", "Hoạt động"))}</a>
    <a href="{prefix}index.html#contact">{t(("Contact", "Liên hệ"))}</a>
    {"" if ENGLISH_ONLY else f'''<button class="lang-btn" type="button" aria-label="Switch language / Đổi ngôn ngữ">{ICONS['globe']}<span lang="en">Tiếng Việt</span><span lang="vi">English</span></button>'''}
  </nav>
</div></header>
<main>
"""


def foot():
    s = SITE
    return f"""</main>
<footer class="site-foot"><div class="wrap">© 2026 Phạm Thị Tâm · Product Team Leader · <a href="mailto:{s['email']}">{s['email']}</a></div></footer>
</body>
</html>
"""


def thumb(img, label, prefix):
    if img:
        return f'<img src="{prefix}{img}" alt="" loading="lazy">'
    return t(label)


def card(p, prefix):
    return f"""<a class="card" href="{prefix}work/{p['slug']}.html">
  <div class="thumb">{thumb(p.get('thumb'), p['title'], prefix)}</div>
  <div class="body">{t(p['tag'], 'div', 'tag')}{t(p['title'], 'h3')}{t(p['summary'], 'p')}<div class="more">{t(("Read more →", "Xem thêm →"))}</div></div>
</a>"""


def contact_block(prefix):
    s = SITE
    return f"""<section id="contact"><div class="wrap"><div class="contact">
  <div>{t(("Let's make public services simple for everyone", "Cùng làm dịch vụ công đơn giản hơn cho mọi người"), 'h2')}
  {t(("I'd love to bring my experience with schools, government bodies and mass-market products to MoMo's public-service team.",
      "Tôi mong được mang kinh nghiệm làm việc với nhà trường, cơ quan nhà nước và sản phẩm đại chúng đến đội dịch vụ công của MoMo."), 'p')}</div>
  <ul>
    <li><a href="mailto:{s['email']}">{ICONS['mail']}{s['email']}</a></li>
    <li><a href="tel:{s['phone_tel']}">{ICONS['phone']}{s['phone']}</a></li>
    <li><a href="{s['linkedin']}" target="_blank" rel="noopener">{ICONS['linkedin']}LinkedIn</a></li>
    <li><a href="{prefix}{s['cv']}" target="_blank" rel="noopener">{ICONS['doc']}{t(("Download my CV (PDF)", "Tải CV (PDF)"))}</a></li>
  </ul>
</div></div></section>"""


def build_home():
    h = HOME
    prefix = ""
    by_slug = {p["slug"]: p for p in PROJECTS}
    out = [head(h["title"], prefix, h["desc"])]
    photo = f'<img src="{SITE["photo"]}" alt="Phạm Thị Tâm">' if SITE.get("photo") else t(("Your photo here", "Ảnh của bạn"))
    out.append(f"""<section class="hero"><div class="wrap">
  <div>{t(h['pill'], 'div', 'pill')}
    {t(h['h1'], 'h1')}
    {t(h['lead'], 'p', 'lead')}
    <div class="btns"><a class="btn" href="#work">{t(("View my work", "Xem dự án"))}</a><a class="btn ghost" href="{SITE['cv']}" target="_blank" rel="noopener">{t(("Download CV", "Tải CV"))}</a></div>
  </div>
  <div class="photo">{photo}</div>
</div></section>""")
    stats = "".join(f'<div class="stat"><div class="n">{n}</div>{t(l, "div", "l")}</div>' for n, l in h["stats"])
    proof = "".join(f'<div class="pf"><div class="n">{n}</div>{t(l, "div", "l")}</div>' for n, l in h["proof"])
    out.append(f"""<section class="proof-sec"><div class="wrap"><div class="proof">{proof}</div></div></section>""")
    # (Old stats row removed at Tâm's request.)
    # Selected work
    for group in h["work_groups"]:
        cards = "".join(card(by_slug[s], prefix) for s in group["slugs"])
        cls = "grid two" if len(group["slugs"]) in (2, 4) else "grid"
        more = ""
        if group.get("more_slugs"):
            mcards = "".join(card(by_slug[x], prefix) for x in group["more_slugs"])
            n = len(group["more_slugs"])
            more = (f'<details class="more-work"><summary><span class="btn ghost">'
                    f'{t((f"Show {n} earlier products ↓", f"Xem thêm {n} sản phẩm trước đây ↓"), "span", "open-lbl")}'
                    f'{t(("Hide earlier products ↑", "Ẩn bớt ↑"), "span", "close-lbl")}</span></summary>'
                    f'<div class="sub-head">{t(group["more_title"], "h3")}{t(group["more_intro"], "p")}</div><div class="grid">{mcards}</div></details>')
        field = ""
        if group.get("field"):
            fd = group["field"]
            pts = "".join(t(x, "li") for x in fd["points"])
            field = f'''<div class="field"><img src="{fd['img']}" alt="{fd['alt']}"><div>{t(fd['tag'], 'div', 'tag')}{t(fd['title'], 'h3')}{t(fd['text'], 'p')}<ul>{pts}</ul></div></div>'''
        out.append(f"""<section{' id="work"' if group.get('anchor') else ''}{' class="alt"' if group.get('alt') else ''}><div class="wrap">
  {t(group['eyebrow'], 'div', 'eyebrow')}{t(group['title'], 'h2', 'sec-title')}{t(group['intro'], 'p', 'sec-intro')}
  {field}<div class="{cls}">{cards}</div>{more}
</div></section>""")
    # Leadership (3 pillars + team story)
    L = h["leadership"]
    fp = by_slug[h["feature_team"]]
    pillars = "".join(f'''<div class="pillar"><div class="icon">{ICONS[ic]}</div>{t(nm, "div", "tag")}{t(hd, "h3")}<ul>{"".join(t(x, "li") for x in pts)}</ul></div>''' for ic, nm, hd, pts in L["pillars"])
    feat = f"""<a class="feat-card" href="work/{fp['slug']}.html"><img src="{fp['thumb']}" alt="" loading="lazy">
    <div>{t(fp['tag'], 'div', 'tag')}{t(fp['title'], 'h3')}{t(fp['summary'], 'p')}<div class="more">{t(("Read the story →", "Xem câu chuyện →"))}</div></div></a>"""
    out.append(f"""<section id="leadership"><div class="wrap">
  {t(L['eyebrow'], 'div', 'eyebrow')}{t(L['title'], 'h2', 'sec-title')}{t(L['intro'], 'p', 'sec-intro')}
  <div class="pillars">{pillars}</div>
  {feat}
</div></section>""")
    # Journey: heading on top, horizontal timeline oldest → newest (Tâm: less empty space)
    steps = list(reversed(h["journey"]))
    lis = "".join(f'<li{" class=\"now\"" if i == len(steps) - 1 else ""}><div class="when">{w}</div>{t(r, "h3")}{t(d, "p")}</li>' for i, (w, r, d) in enumerate(steps))
    out.append(f"""<section><div class="wrap">
  {t(("My journey", "Hành trình"), 'div', 'eyebrow')}{t(h['journey_title'], 'h2', 'sec-title')}{t(h['journey_intro'], 'p', 'sec-intro')}
  <ul class="timeline hz">{lis}</ul>
  {t(h['education'], 'p', 'edu-line')}
</div></section>""")
    # Achievements & skills
    skills = "".join(t(x, "li") for x in h["skill_tags"])
    awards = "".join(f'<li><span class="yr">{y}</span>{t(x)}</li>' for y, x in h["awards"])
    out.append(f"""<section class="alt" id="skills"><div class="wrap">
  {t(("Skills &amp; recognition", "Kỹ năng &amp; ghi nhận"), 'div', 'eyebrow')}{t(("What I work with", "Công cụ &amp; năng lực"), 'h2', 'sec-title')}
  <div class="sk-stack">
    <div><h3 class="sk-h">{t(("Core skills", "Kỹ năng chính"))}</h3><ul class="skill-tags">{skills}</ul>
      <p class="tools"><b>{t(("Tools", "Công cụ"))}:</b> {h['tools']}</p>
      <p class="tools"><b>{t(("Certifications", "Chứng chỉ"))}:</b> {t(h['certs'])}</p></div>
    <div class="awards wide">{t(("Awards &amp; recognition", "Giải thưởng &amp; ghi nhận"), 'h3')}<ul>{awards}</ul></div>
  </div>
</div></section>""")
    # Activities
    def act(img, a, b, slug=None):
        if slug:
            return f'<a class="act" href="activities/{slug}.html"><img src="{img}" alt="" loading="lazy"><div class="body">{t(a, "h3")}{t(b, "p")}<div class="more">{t(("Read more →", "Xem thêm →"))}</div></div></a>'
        return f'<div class="act"><img src="{img}" alt="" loading="lazy"><div class="body">{t(a, "h3")}{t(b, "p")}</div></div>'
    acts = "".join(act(*x) for x in h["activities"])
    strip = "".join(f'<img src="{g}" alt="" loading="lazy">' for g in h["activities_gallery"])
    act_feat = ""
    for i, af in enumerate(h.get("activity_features", [])):
        pts = "".join(f"<li>{t(x)}</li>" for x in af["points"])
        act_feat += f'''<div class="act-feat{' rev' if i % 2 else ''}"><img src="{af['img']}" alt="{af.get('alt', 'FS BizUp Hackathon 2025')}" loading="lazy"><div>{t(af['tag'], 'div', 'tag')}{t(af['title'], 'h3')}{t(af['text'], 'p')}<ul>{pts}</ul></div></div>'''
    out.append(f"""<section id="activities"><div class="wrap">
  {t(("Activities", "Hoạt động"), 'div', 'eyebrow')}{t(("Building culture, not just products", "Xây dựng văn hóa, không chỉ sản phẩm"), 'h2', 'sec-title')}
  {t(("Outside my main role I like to bring people together, learn from each other and try new things.", "Ngoài công việc chính, tôi thích kết nối mọi người, học hỏi lẫn nhau và thử những điều mới."), 'p', 'sec-intro')}
  {act_feat}
  <div class="acts">{acts}</div>
  {t(h['activities_more'], 'p', 'note')}
</div></section>""")
    # Beyond work
    f = h["finstart"]
    out.append(f"""<section class="alt"><div class="wrap">
  {t(("Beyond work", "Ngoài công việc"), 'div', 'eyebrow')}
  <div class="feature">
    <div class="thumb">{thumb(f.get('cover'), ("Fintech Vietnam 101 ebook cover", "Bìa ebook Fintech Vietnam 101"), prefix)}</div>
    <div>{t(f['title'], 'h2', 'sec-title')}{t(f['text'], 'p')}{t(f['role'], 'p')}
      <div class="btns"><a class="btn" href="{f['site']}" target="_blank" rel="noopener">{t(("Visit finstart.vn", "Ghé finstart.vn"))}</a></div></div>
  </div>
</div></section>""")
    # Testimonials
    tm = h["testimonials"]; f0 = tm["featured"]
    more = "".join(t(m, "p", "q-more") for m in f0["more"])
    def tcard(o):
        if o.get("key"):
            body = (f'<blockquote>{t(("“" + o["key"][0] + "”", "“" + o["key"][1] + "”"), "p", "tkey")}</blockquote>'
                    f'<details class="tfull"><summary>{t(("Read full quote", "Đọc toàn bộ"))}</summary>{t(o["quote"], "p")}</details>')
            tag = t(o["theme"], "div", "tag")
        else:
            body = f'<blockquote>{t(o["quote"], "p")}</blockquote>'
            tag = t(o["group"], "div", "tag")
        return f'''<figure class="tcard">{tag}{body}
      <figcaption><b>{o["name"]}</b>{t(o["role"], "span")}</figcaption></figure>'''
    others = "".join(tcard(o) for o in tm["others"])
    ha = tm.get("featured_ha")
    ha_block = ""
    if ha:
        hmore = "".join(t(m, "p", "q-more") for m in ha["more"])
        hfull = "".join(f'<p>{x[0]}</p>' for x in ha["full"])
        ha_block = f"""<figure class="quote q-mint" style="margin:0 0 22px">
    <svg class="qmark" viewBox="0 0 48 36" aria-hidden="true"><path d="M0 36V20Q0 4 16 0l3 5Q9 9 9 18h9v18zm27 0V20q0-16 16-20l3 5q-10 4-10 13h9v18z" fill="currentColor"/></svg>
    {t(ha['quote'], 'blockquote', 'q-main')}{hmore}
    <details class="tfull q-full"><summary>{t(("Read the full review", "Đọc toàn bộ nhận xét"))}</summary>{hfull}</details>
    <figcaption><b>{ha['name']}</b>{t(ha['role'], 'span')} <span class="now-t">{t(ha['now'])}</span></figcaption>
  </figure>"""
    out.append(f"""<section id="testimonials"><div class="wrap">
  {t(("What people say", "Mọi người nói gì về tôi"), 'div', 'eyebrow')}{t(("Words from my managers and my team", "Chia sẻ từ quản lý và đội ngũ của tôi"), 'h2', 'sec-title')}
  {ha_block}
  <figure class="quote" style="margin:0 0 22px">
    <svg class="qmark" viewBox="0 0 48 36" aria-hidden="true"><path d="M0 36V20Q0 4 16 0l3 5Q9 9 9 18h9v18zm27 0V20q0-16 16-20l3 5q-10 4-10 13h9v18z" fill="currentColor"/></svg>
    {t(f0['quote'], 'blockquote', 'q-main')}{more}
    <figcaption><b>{f0['name']}</b>{t(f0['role'], 'span')} · <a href="{f0['letter']}" class="open-letter" onclick="document.getElementById('letter-box').showModal();return false;">{t(("Read the full letter", "Xem toàn bộ thư giới thiệu"))}</a></figcaption>
    <dialog id="letter-box" class="lightbox" onclick="if(event.target===this)this.close()"><button class="lb-close" onclick="this.parentNode.close()" aria-label="Close">×</button><img src="{f0['letter']}" alt="Recommendation letter from {f0['name']}"></dialog>
  </figure>
  <div class="tgrid">{others}</div>
</div></section>""")
    # Testimonials sit right after Achievements & skills (Tâm's request)
    ti = next(i for i, x in enumerate(out) if '<section id="testimonials"' in x)
    tsec = out.pop(ti)
    si = next(i for i, x in enumerate(out) if 'id="skills"' in x)
    out.insert(si + 1, tsec)
    # Activities is the last section before Contact (Tâm's request)
    ai = next(i for i, x in enumerate(out) if '<section id="activities"' in x)
    out.append(out.pop(ai))
    # Re-alternate section backgrounds after reordering (from the first work section on)
    import re as _re
    k = 0
    for i, x in enumerate(out):
        m = _re.match(r'<section( id="[^"]+")?( class="alt")?( id="[^"]+")?>', x)
        if not m or 'class="hero"' in x or 'proof-sec' in x:
            continue
        sid = m.group(1) or m.group(3) or ""
        out[i] = f'<section{sid}{" class=\"alt\"" if k % 2 else ""}>' + x[m.end():]
        k += 1
    out.append(contact_block(prefix))
    out.append(foot())
    return "".join(out)


def build_project(p, prev, nxt, back=("../index.html#work", ("← All work", "← Tất cả dự án"))):
    prefix = "../"
    folder = "activities" if "activities" in back[0] else "work"
    img = p.get("cover") if p.get("cover") and p["cover"].endswith((".jpg", ".jpeg")) else "assets/img/og.jpg"
    out = [head((p["title"][0] + " · Tâm Phạm", p["title"][1] + " · Tâm Phạm"), prefix, re.sub(r"<[^>]+>", "", p["summary"][0]), f"{folder}/{p['slug']}.html", img)]
    facts = "".join(f'<span><b>{t(k)}</b>{t(v)}</span>' for k, v in p["facts"])
    out.append(f"""<section class="case-hero"><div class="wrap">
  <a class="back" href="{back[0]}">{t(back[1])}</a>
  {t(p['tag'], 'div', 'eyebrow')}{t(p['title'], 'h1')}{t(p['lead'], 'p', 'lead')}
  <div class="facts">{facts}</div>
  <div class="cover">{thumb(p.get('cover') or p.get('thumb'), (p['title'][0] + ' · cover image', p['title'][1] + ' · ảnh bìa'), prefix)}</div>
</div></section>""")
    body = ['<section style="padding-top:8px"><div class="wrap"><div class="prose">']
    if p.get("results"):
        stats = "".join(f'<div class="stat"><div class="n">{n}</div>{t(l, "div", "l")}</div>' for n, l in p["results"])
        body.append(f'{t(("Results", "Kết quả"), "h2")}<div class="results">{stats}</div>')
    for sec in p["sections"]:
        body.append(t(sec["h"], "h2"))
        for para in sec.get("p", []):
            body.append(t(para, "p"))
        if sec.get("ul"):
            body.append('<ul>' + "".join(t(li, "li") for li in sec["ul"]) + '</ul>')
    body.append("</div>")
    shots = p.get("gallery", [])
    if shots:
        def cell(s):
            if isinstance(s, str):
                return f'<img src="{prefix}{s}" alt="" loading="lazy">'
            if isinstance(s, dict):
                return f'<figure><img src="{prefix}{s["img"]}" alt="" loading="lazy">{t(s["cap"], "figcaption")}</figure>'
            return f'<div class="ph">{t(s)}</div>'
        cells = "".join(cell(s) for s in shots)
        gcls = ("gallery " + p["gallery_style"]) if p.get("gallery_style") else "gallery"
        body.append(f'<div class="prose">{t(p.get("gallery_title", ("Screenshots", "Hình ảnh sản phẩm")), "h2")}</div><div class="{gcls}">{cells}</div>')
        if p.get("gallery_note"):
            body.append(t(p["gallery_note"], "p", "note"))
    nav = '<div class="next">'
    nav += f'<a href="{prev["slug"]}.html">← {t(prev["title"])}</a>' if prev else "<span></span>"
    nav += f'<a href="{nxt["slug"]}.html">{t(nxt["title"])} →</a>' if nxt else "<span></span>"
    nav += "</div>"
    body.append(nav + "</div></section>")
    out.append("".join(body))
    out.append(contact_block(prefix))
    out.append(foot())
    return "".join(out)


def main():
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(build_home())
    os.makedirs(os.path.join(ROOT, "work"), exist_ok=True)
    order = [p for p in PROJECTS]
    for i, p in enumerate(order):
        prev = order[i - 1] if i > 0 else None
        nxt = order[i + 1] if i + 1 < len(order) else None
        with open(os.path.join(ROOT, "work", p["slug"] + ".html"), "w", encoding="utf-8") as fh:
            fh.write(build_project(p, prev, nxt))
    os.makedirs(os.path.join(ROOT, "activities"), exist_ok=True)
    for i, p in enumerate(ACTIVITY_PAGES):
        prev = ACTIVITY_PAGES[i - 1] if i > 0 else None
        nxt = ACTIVITY_PAGES[i + 1] if i + 1 < len(ACTIVITY_PAGES) else None
        with open(os.path.join(ROOT, "activities", p["slug"] + ".html"), "w", encoding="utf-8") as fh:
            fh.write(build_project(p, prev, nxt, ("../index.html#activities", ("← All activities", "← Tất cả hoạt động"))))
    print(f"Built index.html, {len(order)} project pages and {len(ACTIVITY_PAGES)} activity pages")


if __name__ == "__main__":
    main()
