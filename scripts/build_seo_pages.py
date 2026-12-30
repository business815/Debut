#!/usr/bin/env python3
# BAUHAUS DESIGN - generate bilingual service & industry landing pages + sitemap.xml
# Thai pages live at /{slug}, English pages at /en/{slug}.
# Run from repo root:  python3 scripts/build_seo_pages.py
import html, os, json, datetime

SITE = "https://bauhausth.vercel.app"
TODAY = datetime.date.today().isoformat()
LANGS = ("th", "en")


def header(lang):
    cta = "คุยกับผู้เชี่ยวชาญ" if lang == "th" else "Talk to an expert"
    home = "/" if lang == "th" else "/en"
    pfx = "" if lang == "th" else "/en"
    aria = "BAUHAUS DESIGN หน้าแรก" if lang == "th" else "BAUHAUS DESIGN home"
    menu = "เมนูหลัก" if lang == "th" else "Main menu"
    trial = "FREE TRIAL" if lang == "th" else "FREE TRIAL"
    myproj = "MY PROJECT"
    lang_switch = ('<span class="lang"><b>TH</b> / <a href="__ALT__">EN</a></span>'
                   if lang == "th"
                   else '<span class="lang"><a href="__ALT__">TH</a> / <b>EN</b></span>')
    return f'''<header class="top">
<div class="wrap">
<a class="brand" href="{home}" aria-label="{aria}">
<svg viewBox="0 0 270 240" aria-hidden="true"><rect width="40" height="240" fill="#161616"/><path d="M40 0A60 60 0 0 1 40 120Z" fill="#D93A26"/><path d="M40 120A60 60 0 0 1 40 240Z" fill="#1F4FA3"/><rect x="120" width="30" height="240" fill="#161616"/><path d="M150 0A120 120 0 0 1 150 240Z" fill="#F2B705"/><circle cx="190" cy="120" r="22" fill="#161616"/></svg>
<b>BAUHAUS DESIGN</b>
</a>
<nav class="nav" aria-label="{menu}">
<a href="{pfx}/services/bim-consulting">BIM</a><a href="{pfx}/industries/data-center">DATA CENTER</a><a href="{pfx}/industries/healthcare">HEALTHCARE</a><a href="{pfx}/services/project-management">PM</a><a href="{pfx}/insights">INSIGHTS</a><a href="/#trial">{trial}</a><a href="/status">{myproj}</a>
</nav>
<div class="top-right">
{lang_switch}
<a class="btn dark" href="/#trial">{cta}</a>
</div>
</div>
</header>'''


FOOTER = '''<footer><div class="wrap"><span style="font:600 18px var(--f-display);letter-spacing:.2em;color:var(--ink)">BAUHAUS DESIGN</span><span>© 2026 BAUHAUS DESIGN (THAILAND) CO., LTD.</span></div></footer>'''

LABELS = {
    "th": {
        "home": "หน้าแรก", "svc": "บริการ", "ps_h": "สิ่งที่เจ้าของโครงการกังวล และวิธีที่เราช่วย",
        "ps_l": "ปัญหาและทางออก", "pain": "ปัญหาที่พบบ่อย", "sol": "แนวทางของ BAUHAUS DESIGN",
        "mth_l": "วิธีทำงาน", "mth_h": "ขั้นตอนการทำงานอย่างเป็นระบบ",
        "del_l": "สิ่งที่คุณจะได้รับ", "del_h": "Deliverables และมาตรฐานอ้างอิง",
        "del_card": "งานส่งมอบหลัก", "std_card": "มาตรฐานและกรอบงานที่อ้างอิง",
        "std_note": "อ้างอิงเป็นแนวทางการทำงาน การรับรองอย่างเป็นทางการทำโดยผู้เชี่ยวชาญที่มีใบอนุญาตตามที่โครงการกำหนด",
        "faq_l": "คำถามที่พบบ่อย", "faq_h": "FAQ",
        "cta1": "ขอใบเสนอราคา / ปรึกษาโครงการ", "cta2": "ดูผลงานและคอนเซปต์",
        "cta_btn": "เริ่มคุยกับผู้เชี่ยวชาญ", "related": "บริการที่เกี่ยวข้อง:",
    },
    "en": {
        "home": "Home", "svc": "Services", "ps_h": "What project owners worry about, and how we help",
        "ps_l": "Problems & solutions", "pain": "Common problems", "sol": "The BAUHAUS DESIGN approach",
        "mth_l": "How we work", "mth_h": "A structured, step-by-step process",
        "del_l": "What you receive", "del_h": "Deliverables & reference standards",
        "del_card": "Key deliverables", "std_card": "Standards & frameworks referenced",
        "std_note": "Referenced as working frameworks. Formal certification is carried out by licensed specialists as each project requires.",
        "faq_l": "Frequently asked questions", "faq_h": "FAQ",
        "cta1": "Request a proposal / consultation", "cta2": "View work & concepts",
        "cta_btn": "Talk to an expert", "related": "Related services:",
    },
}


def esc(s):
    return html.escape(s, quote=True)


def page_html(lang, slug, service_name, c, alt_url):
    L = LABELS[lang]
    pfx = "" if lang == "th" else "/en"
    url = f"{SITE}{pfx}/{slug}"
    collection = "/collection"

    crumbs = c["crumbs"]
    crumb = " / ".join(
        [f'<a href="{pfx}/">{esc(L["home"])}</a>'] +
        [f'<a href="{pfx}/{cc[1]}">{esc(cc[0])}</a>' for cc in crumbs[:-1]] +
        [f'<span>{esc(crumbs[-1][0])}</span>']
    )
    svc = "".join(f'<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in c["services"])
    pains = "".join(f'<li>{esc(x)}</li>' for x in c["problems"])
    sols = "".join(f'<li>{esc(x)}</li>' for x in c["solutions"])
    steps = "".join(f'<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in c["method"])
    delivs = "".join(f'<li>{esc(x)}</li>' for x in c["deliverables"])
    tags = "".join(f'<span>{esc(x)}</span>' for x in c["standards"])
    faq = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
                  for q, a in c["faq"])
    related = "".join(f'<a href="{pfx}/{s}">{esc(t)}</a>' for t, s in c["related"])

    svc_ld = json.dumps({
        "@context": "https://schema.org", "@type": "Service",
        "name": service_name, "serviceType": service_name,
        "description": c["description"],
        "provider": {"@type": "Organization", "name": "BAUHAUS DESIGN", "url": SITE + "/"},
        "areaServed": ["TH", "SG", "MY", "JP", "HK", "AE", "GB", "US", "EU"], "url": url,
    }, ensure_ascii=False)
    crumb_ld = json.dumps({
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": 1, "name": L["home"], "item": SITE + pfx + "/"}]
        + [{"@type": "ListItem", "position": i + 2, "name": cc[0], "item": f"{SITE}{pfx}/{cc[1]}"}
           for i, cc in enumerate(crumbs[:-1])]
        + [{"@type": "ListItem", "position": len(crumbs) + 1, "name": crumbs[-1][0], "item": url}],
    }, ensure_ascii=False)
    faq_ld = json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]],
    }, ensure_ascii=False)

    og_locale = "th_TH" if lang == "th" else "en_US"
    th_url = f"{SITE}/{slug}" if lang == "th" else alt_url
    en_url = f"{SITE}/en/{slug}" if lang == "en" else alt_url

    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(c["title"])}</title>
<meta name="description" content="{esc(c["description"])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="th" href="{th_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BAUHAUS DESIGN">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(c["title"])}">
<meta property="og:description" content="{esc(c["description"])}">
<meta property="og:locale" content="{og_locale}">
<meta property="og:image" content="{SITE}/assets/og-debu.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(c["title"])}">
<meta name="twitter:description" content="{esc(c["description"])}">
<meta name="twitter:image" content="{SITE}/assets/og-debu.jpg">
<link rel="icon" type="image/jpeg" href="/assets/debu-avatar.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Thai:wght@300;400;500;600&family=IBM+Plex+Sans+Thai:wght@300;400;500&family=IBM+Plex+Mono:wght@500&display=swap">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/extra.css">
<link rel="stylesheet" href="/assets/service.css">
<script type="application/ld+json">{svc_ld}</script>
<script type="application/ld+json">{crumb_ld}</script>
<script type="application/ld+json">{faq_ld}</script>
</head>
<body>
{header(lang).replace("__ALT__", alt_url)}
<nav class="crumb" aria-label="breadcrumb">{crumb}</nav>
<main>
<section class="sv-hero"><div class="sv-wrap">
<div class="eyebrow">{esc(c["eyebrow"])}</div>
<h1>{esc(c["h1"])}</h1>
<p class="lead">{esc(c["lead"])}</p>
<div class="sv-cta"><a class="btn primary" href="/#trial">{esc(L["cta1"])}</a><a class="btn outline" href="{collection}">{esc(L["cta2"])}</a></div>
</div></section>

<section class="sv-sec"><div class="sv-wrap">
<h2><span class="mono">{esc(L["svc"])}</span>{esc(c["what_h"])}</h2>
<p>{esc(c["what_p"])}</p>
<div class="sv-grid" style="margin-top:28px">{svc}</div>
</div></section>

<section class="sv-sec"><div class="sv-wrap">
<h2><span class="mono">{esc(L["ps_l"])}</span>{esc(L["ps_h"])}</h2>
<div class="sv-cols" style="margin-top:24px">
<div class="sv-card pain"><h3>{esc(L["pain"])}</h3><ul class="sv-list">{pains}</ul></div>
<div class="sv-card"><h3>{esc(L["sol"])}</h3><ul class="sv-list">{sols}</ul></div>
</div></div></section>

<section class="sv-sec"><div class="sv-wrap">
<h2><span class="mono">{esc(L["mth_l"])}</span>{esc(L["mth_h"])}</h2>
<div class="sv-steps" style="margin-top:24px">{steps}</div>
</div></section>

<section class="sv-sec"><div class="sv-wrap">
<h2><span class="mono">{esc(L["del_l"])}</span>{esc(L["del_h"])}</h2>
<div class="sv-cols" style="margin-top:24px">
<div class="sv-card"><h3>{esc(L["del_card"])}</h3><ul class="sv-list">{delivs}</ul></div>
<div class="sv-card"><h3>{esc(L["std_card"])}</h3><p style="margin:0 0 4px;color:var(--muted);font-size:14px">{esc(L["std_note"])}</p><div class="sv-tags">{tags}</div></div>
</div></div></section>

<section class="sv-sec"><div class="sv-wrap sv-faq">
<h2><span class="mono">{esc(L["faq_l"])}</span>{esc(L["faq_h"])}</h2>
{faq}
</div></section>

<section class="sv-band"><div class="sv-wrap">
<h2>{esc(c["cta_h"])}</h2>
<p>{esc(c["cta_p"])}</p>
<a class="btn primary" href="/#trial">{esc(L["cta_btn"])}</a>
<div class="sv-related">{esc(L["related"])} {related}</div>
</div></section>
</main>
{FOOTER}
</body>
</html>
'''


# ---- content: each page has th + en ----
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seo_content import PAGES  # noqa: E402
from insights_content import ARTICLES  # noqa: E402


def render_body(blocks):
    out = []
    for kind, val in blocks:
        if kind == "h2":
            out.append(f"<h2>{esc(val)}</h2>")
        elif kind == "p":
            out.append(f"<p>{esc(val)}</p>")
        elif kind == "ul":
            items = "".join(f"<li>{esc(x)}</li>" for x in val)
            out.append(f'<ul class="sv-list">{items}</ul>')
    return "".join(out)


def article_html(lang, slug, date, c, alt_url):
    pfx = "" if lang == "th" else "/en"
    url = f"{SITE}{pfx}/{slug}"
    insights_home = f"{pfx}/insights"
    home = "/" if lang == "th" else "/en"
    home_label = "หน้าแรก" if lang == "th" else "Home"
    ins_label = "Insights"
    body = render_body(c["body"])
    takeaways = "".join(f"<li>{esc(x)}</li>" for x in c["takeaways"])
    faq = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
                  for q, a in c["faq"])
    tk_h = "สรุปสาระสำคัญ" if lang == "th" else "Key takeaways"
    faq_l = "คำถามที่พบบ่อย" if lang == "th" else "Frequently asked questions"
    rel_a_l = "บทความที่เกี่ยวข้อง" if lang == "th" else "Related articles"
    rs_label, rs_slug = c["related_service"]
    rel_articles = "".join(
        f'<a href="{pfx}/{s}">{esc(t)}</a>' for t, s in c["related_articles"]
    )
    th_url = f"{SITE}/{slug}" if lang == "th" else alt_url
    en_url = f"{SITE}/en/{slug}" if lang == "en" else alt_url
    og_locale = "th_TH" if lang == "th" else "en_US"

    article_ld = json.dumps({
        "@context": "https://schema.org", "@type": "Article",
        "headline": c["title"].split(" — ")[0],
        "description": c["description"],
        "inLanguage": lang,
        "datePublished": date, "dateModified": date,
        "author": {"@type": "Organization", "name": "BAUHAUS DESIGN"},
        "publisher": {"@type": "Organization", "name": "BAUHAUS DESIGN",
                      "logo": {"@type": "ImageObject", "url": SITE + "/assets/debu-avatar.jpg"}},
        "image": SITE + "/assets/og-debu.jpg",
        "mainEntityOfPage": url,
    }, ensure_ascii=False)
    crumb_ld = json.dumps({
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": home_label, "item": SITE + pfx + "/"},
            {"@type": "ListItem", "position": 2, "name": ins_label, "item": SITE + pfx + "/insights"},
            {"@type": "ListItem", "position": 3, "name": c["title"].split(" — ")[0], "item": url},
        ],
    }, ensure_ascii=False)
    faq_ld = json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]],
    }, ensure_ascii=False)

    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(c["title"])}</title>
<meta name="description" content="{esc(c["description"])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="th" href="{th_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="BAUHAUS DESIGN">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(c["title"])}">
<meta property="og:description" content="{esc(c["description"])}">
<meta property="og:locale" content="{og_locale}">
<meta property="og:image" content="{SITE}/assets/og-debu.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(c["title"])}">
<meta name="twitter:description" content="{esc(c["description"])}">
<meta name="twitter:image" content="{SITE}/assets/og-debu.jpg">
<link rel="icon" type="image/jpeg" href="/assets/debu-avatar.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Thai:wght@300;400;500;600&family=IBM+Plex+Sans+Thai:wght@300;400;500&family=IBM+Plex+Mono:wght@500&display=swap">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/extra.css">
<link rel="stylesheet" href="/assets/service.css">
<script type="application/ld+json">{article_ld}</script>
<script type="application/ld+json">{crumb_ld}</script>
<script type="application/ld+json">{faq_ld}</script>
</head>
<body>
{header(lang).replace("__ALT__", alt_url)}
<nav class="crumb" aria-label="breadcrumb"><a href="{home}">{esc(home_label)}</a> / <a href="{insights_home}">{esc(ins_label)}</a> / <span>{esc(c["h1"])}</span></nav>
<main>
<article class="art">
<div class="art-head">
<div class="eyebrow">{esc(c["eyebrow"])}</div>
<h1>{esc(c["h1"])}</h1>
<div class="art-meta"><time datetime="{date}">{esc(date)}</time> · {esc(c["read"])}</div>
<p class="lead">{esc(c["lead"])}</p>
</div>
<div class="art-body">
{body}
<aside class="art-tk"><h2>{esc(tk_h)}</h2><ul class="sv-list">{takeaways}</ul></aside>
<section class="sv-faq" style="margin-top:8px"><h2>{esc(faq_l)}</h2>{faq}</section>
</div>
</article>
<section class="sv-band"><div class="sv-wrap">
<h2>{esc(c["cta_h"] if "cta_h" in c else ("ปรึกษาผู้เชี่ยวชาญของเรา" if lang=="th" else "Talk to our experts"))}</h2>
<p>{esc("สนใจบริการที่เกี่ยวข้องกับบทความนี้ ติดต่อทีมงานได้เลย" if lang=="th" else "Interested in the service behind this article? Get in touch with our team.")}</p>
<a class="btn primary" href="/#trial">{esc("เริ่มคุยกับผู้เชี่ยวชาญ" if lang=="th" else "Talk to an expert")}</a>
<div class="sv-related"><a href="{pfx}/{rs_slug}">{esc(rs_label)}</a></div>
</div></section>
<section class="sv-sec"><div class="sv-wrap">
<h2><span class="mono">{esc(rel_a_l)}</span>&nbsp;</h2>
<div class="art-rel">{rel_articles}</div>
</div></section>
</main>
{FOOTER}
</body>
</html>
'''


def insights_hub(lang):
    pfx = "" if lang == "th" else "/en"
    url = f"{SITE}{pfx}/insights"
    title = ("ศูนย์ความรู้ (Insights) — BAUHAUS DESIGN" if lang == "th"
             else "Insights & Knowledge Center — BAUHAUS DESIGN")
    desc = ("บทความความรู้ด้าน BIM วิศวกรรมดิจิทัล และการบริหารโครงการ จาก BAUHAUS DESIGN"
            if lang == "th"
            else "Articles on BIM, digital engineering and project management from BAUHAUS DESIGN.")
    h1 = "ศูนย์ความรู้" if lang == "th" else "Insights & Knowledge Center"
    lead = ("บทความสำหรับเจ้าของโครงการและนักลงทุน ว่าด้วย BIM มาตรฐานข้อมูล และการบริหารโครงการ"
            if lang == "th"
            else "Articles for owners and investors on BIM, information standards and project management.")
    home = "/" if lang == "th" else "/en"
    home_label = "หน้าแรก" if lang == "th" else "Home"
    cards = []
    for a in ARTICLES:
        c = a[lang]
        cards.append(
            f'<a href="{pfx}/{a["slug"]}"><span class="eyebrow">{esc(c["eyebrow"])}</span>'
            f'<h3>{esc(c["h1"])}</h3><p>{esc(c["description"])}</p></a>')
    cards_html = "".join(cards)
    th_url = f"{SITE}/insights" if lang == "th" else f"{SITE}/insights"
    en_url = f"{SITE}/en/insights"
    th_href = f"{SITE}/insights"
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="th" href="{th_href}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BAUHAUS DESIGN">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/assets/og-debu.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/assets/og-debu.jpg">
<link rel="icon" type="image/jpeg" href="/assets/debu-avatar.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Thai:wght@300;400;500;600&family=IBM+Plex+Sans+Thai:wght@300;400;500&family=IBM+Plex+Mono:wght@500&display=swap">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/extra.css">
<link rel="stylesheet" href="/assets/service.css">
</head>
<body>
{header(lang).replace("__ALT__", home if lang == "th" else "/insights")}
<nav class="crumb" aria-label="breadcrumb"><a href="{home}">{esc(home_label)}</a> / <span>Insights</span></nav>
<main>
<section class="sv-hero"><div class="sv-wrap">
<div class="eyebrow">INSIGHTS · KNOWLEDGE CENTER</div>
<h1>{esc(h1)}</h1>
<p class="lead">{esc(lead)}</p>
</div></section>
<section class="sv-sec"><div class="sv-wrap">
<div class="ins-grid">{cards_html}</div>
</div></section>
</main>
{FOOTER}
</body>
</html>
'''


def build_en_hub():
    """English landing hub served at /en (file en.html)."""
    cards = []
    hub_items = [
        ("BIM Consulting", "Digital engineering & BIM management", "services/bim-consulting"),
        ("Data Center", "Mission-critical BIM & project management", "industries/data-center"),
        ("Healthcare", "Hospital, clinic & wellness design", "industries/healthcare"),
        ("Industrial / EEC", "Factory & industrial project management", "industries/industrial-eec"),
        ("Project Management", "Owner-side PMC & owner's representative", "services/project-management"),
    ]
    for t, d, s in hub_items:
        cards.append(f'<a href="/en/{s}"><h3>{esc(t)}</h3><p>{esc(d)}</p></a>')
    cards_html = "".join(cards)
    org_ld = json.dumps({
        "@context": "https://schema.org", "@type": "ProfessionalService",
        "name": "BAUHAUS DESIGN",
        "url": SITE + "/en",
        "image": SITE + "/assets/og-debu.jpg",
        "description": "Global design, BIM, digital engineering and project management consultancy based in Thailand.",
        "areaServed": ["TH", "SG", "MY", "JP", "HK", "AE", "GB", "US", "EU"],
    }, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>BAUHAUS DESIGN — BIM, Digital Engineering & Project Management Consultancy</title>
<meta name="description" content="Global design, BIM, digital engineering and project management consultancy based in Thailand. Data centers, healthcare, industrial, hospitality and luxury retail for international clients.">
<link rel="canonical" href="{SITE}/en">
<link rel="alternate" hreflang="en" href="{SITE}/en">
<link rel="alternate" hreflang="th" href="{SITE}/">
<link rel="alternate" hreflang="x-default" href="{SITE}/en">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BAUHAUS DESIGN">
<meta property="og:url" content="{SITE}/en">
<meta property="og:title" content="BAUHAUS DESIGN — Global Design, BIM & Project Management Consultancy">
<meta property="og:description" content="Global design, BIM, digital engineering and project management consultancy based in Thailand, for international clients.">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="{SITE}/assets/og-debu.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="BAUHAUS DESIGN — Global Design, BIM & Project Management Consultancy">
<meta name="twitter:description" content="Global design, BIM, digital engineering and project management consultancy based in Thailand.">
<meta name="twitter:image" content="{SITE}/assets/og-debu.jpg">
<link rel="icon" type="image/jpeg" href="/assets/debu-avatar.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Thai:wght@300;400;500;600&family=IBM+Plex+Sans+Thai:wght@300;400;500&family=IBM+Plex+Mono:wght@500&display=swap">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/extra.css">
<link rel="stylesheet" href="/assets/service.css">
<script type="application/ld+json">{org_ld}</script>
</head>
<body>
{header("en").replace("__ALT__", "/")}
<main>
<section class="sv-hero"><div class="sv-wrap">
<div class="eyebrow">GLOBAL DESIGN · DIGITAL ENGINEERING · PROJECT MANAGEMENT</div>
<h1>Designing complexity. Engineering intelligence. Delivering the future.</h1>
<p class="lead">BAUHAUS DESIGN is a design, BIM, digital engineering and project management consultancy based in Thailand, working with international owners, developers and brands across data centers, healthcare, industrial, hospitality and luxury retail.</p>
<div class="sv-cta"><a class="btn primary" href="/#trial">Request a proposal / consultation</a><a class="btn outline" href="/collection">View work &amp; concepts</a></div>
</div></section>
<section class="sv-sec"><div class="sv-wrap">
<h2><span class="mono">Expertise</span>Services &amp; industries</h2>
<div class="hub-grid" style="margin-top:28px">{cards_html}</div>
</div></section>
<section class="sv-band"><div class="sv-wrap">
<h2>Start a conversation with our team</h2>
<p>Tell us your project type, location and goals. We will assess and propose the right scope and specialists.</p>
<a class="btn primary" href="/#trial">Talk to an expert</a>
</div></section>
</main>
{FOOTER}
</body>
</html>
'''


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    urls = []  # (loc, priority) pairs for sitemap, built per language below
    for p in PAGES:
        slug = p["slug"]
        for lang in LANGS:
            pfx = "" if lang == "th" else "/en"
            alt_pfx = "/en" if lang == "th" else ""
            alt_url = f"{SITE}{alt_pfx}/{slug}"
            out = os.path.join(root, (pfx.strip("/") + "/" if pfx else "") + slug + ".html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                f.write(page_html(lang, slug, p["service_name"], p[lang], alt_url))
            urls.append(f"{SITE}{pfx}/{slug}")
            print("wrote", (pfx + "/" if pfx else "") + slug + ".html")

    # English hub at /en  (file en.html)
    with open(os.path.join(root, "en.html"), "w", encoding="utf-8") as f:
        f.write(build_en_hub())
    print("wrote en.html")

    # Insights articles (th + en) and insights hubs
    insights_urls = []
    for a in ARTICLES:
        slug = a["slug"]
        for lang in LANGS:
            pfx = "" if lang == "th" else "/en"
            alt_pfx = "/en" if lang == "th" else ""
            alt_url = f"{SITE}{alt_pfx}/{slug}"
            out = os.path.join(root, (pfx.strip("/") + "/" if pfx else "") + slug + ".html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                f.write(article_html(lang, slug, a["date"], a[lang], alt_url))
            insights_urls.append(f"{SITE}{pfx}/{slug}")
            print("wrote", (pfx + "/" if pfx else "") + slug + ".html")
    # insights hubs: /insights (insights.html) and /en/insights (en/insights.html)
    with open(os.path.join(root, "insights.html"), "w", encoding="utf-8") as f:
        f.write(insights_hub("th"))
    os.makedirs(os.path.join(root, "en"), exist_ok=True)
    with open(os.path.join(root, "en", "insights.html"), "w", encoding="utf-8") as f:
        f.write(insights_hub("en"))
    print("wrote insights.html and en/insights.html")
    urls += [f"{SITE}/insights", f"{SITE}/en/insights"] + insights_urls

    # sitemap: homepage + collection (th + en) + all generated pages
    static_pages = ["", "collection", "en"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    seen = []
    for u in static_pages + urls:
        if u in seen:
            continue
        seen.append(u)
        loc = SITE + "/" + u if not u.startswith("http") else u
        if u in ("", "en"):
            loc = SITE + "/" + u if u else SITE + "/"
            pri = "1.0" if u == "" else "0.9"
        else:
            pri = "0.8"
        sm.append(f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod>"
                  f"<changefreq>weekly</changefreq><priority>{pri}</priority></url>")
    sm.append("</urlset>")
    with open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    print("wrote sitemap.xml with", len(seen), "urls")


if __name__ == "__main__":
    main()
