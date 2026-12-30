#!/usr/bin/env python3
# BAUHAUS DESIGN - generate service & industry landing pages + sitemap.xml
# Run from repo root:  python3 scripts/build_seo_pages.py
# Edit PAGES below and re-run; the generated .html files are what Vercel serves.
import html, os, datetime

SITE = "https://bauhausth.vercel.app"
TODAY = datetime.date.today().isoformat()

HEADER = '''<header class="top">
<div class="wrap">
<a class="brand" href="/" aria-label="BAUHAUS DESIGN หน้าแรก">
<svg viewBox="0 0 270 240" aria-hidden="true"><rect width="40" height="240" fill="#161616"/><path d="M40 0A60 60 0 0 1 40 120Z" fill="#D93A26"/><path d="M40 120A60 60 0 0 1 40 240Z" fill="#1F4FA3"/><rect x="120" width="30" height="240" fill="#161616"/><path d="M150 0A120 120 0 0 1 150 240Z" fill="#F2B705"/><circle cx="190" cy="120" r="22" fill="#161616"/></svg>
<b>BAUHAUS DESIGN</b>
</a>
<nav class="nav" aria-label="เมนูหลัก">
<a href="/services/bim-consulting">BIM</a><a href="/industries/data-center">DATA CENTER</a><a href="/industries/healthcare">HEALTHCARE</a><a href="/services/project-management">PM</a><a href="/#trial">FREE TRIAL</a><a href="/status">MY PROJECT</a>
</nav>
<div class="top-right">
<span class="lang"><b>TH</b> / EN</span>
<a class="btn dark" href="/#trial">คุยกับผู้เชี่ยวชาญ</a>
</div>
</div>
</header>'''

FOOTER = '''<footer><div class="wrap"><span style="font:600 18px var(--f-display);letter-spacing:.2em;color:var(--ink)">BAUHAUS DESIGN</span><span>© 2026 BAUHAUS DESIGN (THAILAND) CO., LTD.</span></div></footer>'''


def esc(s):
    return html.escape(s, quote=True)


def page_html(p):
    url = f"{SITE}/{p['slug']}"
    crumb = " / ".join(
        [f'<a href="/">หน้าแรก</a>'] +
        [f'<a href="/{c[1]}">{esc(c[0])}</a>' for c in p["crumbs"][:-1]] +
        [f'<span>{esc(p["crumbs"][-1][0])}</span>']
    )
    # sections
    svc = "".join(
        f'<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in p["services"]
    )
    pains = "".join(f'<li>{esc(x)}</li>' for x in p["problems"])
    sols = "".join(f'<li>{esc(x)}</li>' for x in p["solutions"])
    steps = "".join(
        f'<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in p["method"]
    )
    delivs = "".join(f'<li>{esc(x)}</li>' for x in p["deliverables"])
    tags = "".join(f'<span>{esc(x)}</span>' for x in p["standards"])
    faq = "".join(
        f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
        for q, a in p["faq"]
    )
    related = "".join(
        f'<a href="/{s}">{esc(t)}</a>' for t, s in p["related"]
    )

    faq_ld = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in p["faq"]
        ],
    }
    import json
    svc_ld = json.dumps({
        "@context": "https://schema.org", "@type": "Service",
        "name": p["service_name"], "serviceType": p["service_name"],
        "description": p["description"],
        "provider": {"@type": "Organization", "name": "BAUHAUS DESIGN",
                     "url": SITE + "/"},
        "areaServed": ["TH", "SG", "MY", "JP", "HK", "AE", "GB", "US", "EU"],
        "url": url,
    }, ensure_ascii=False)
    crumb_ld = json.dumps({
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "หน้าแรก", "item": SITE + "/"},
        ] + [
            {"@type": "ListItem", "position": i + 2, "name": c[0],
             "item": f"{SITE}/{c[1]}"}
            for i, c in enumerate(p["crumbs"][:-1])
        ] + [
            {"@type": "ListItem", "position": len(p["crumbs"]) + 1,
             "name": p["crumbs"][-1][0], "item": url}
        ],
    }, ensure_ascii=False)
    faq_ld_s = json.dumps(faq_ld, ensure_ascii=False)

    return f'''<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["description"])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="th" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BAUHAUS DESIGN">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(p["title"])}">
<meta property="og:description" content="{esc(p["description"])}">
<meta property="og:locale" content="th_TH">
<meta property="og:image" content="{SITE}/assets/og-debu.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(p["title"])}">
<meta name="twitter:description" content="{esc(p["description"])}">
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
<script type="application/ld+json">{faq_ld_s}</script>
</head>
<body>
{HEADER}
<nav class="crumb" aria-label="breadcrumb">{crumb}</nav>
<main>
<section class="sv-hero"><div class="sv-wrap">
<div class="eyebrow">{esc(p["eyebrow"])}</div>
<h1>{esc(p["h1"])}</h1>
<p class="lead">{esc(p["lead"])}</p>
<div class="sv-cta"><a class="btn primary" href="/#trial">ขอใบเสนอราคา / ปรึกษาโครงการ</a><a class="btn outline" href="/collection">ดูผลงานและคอนเซปต์</a></div>
</div></section>

<section class="sv-sec"><div class="sv-wrap">
<h2><span class="mono">บริการ</span>{esc(p["what_h"])}</h2>
<p>{esc(p["what_p"])}</p>
<div class="sv-grid" style="margin-top:28px">{svc}</div>
</div></section>

<section class="sv-sec"><div class="sv-wrap">
<h2><span class="mono">ปัญหาและทางออก</span>สิ่งที่เจ้าของโครงการกังวล และวิธีที่เราช่วย</h2>
<div class="sv-cols" style="margin-top:24px">
<div class="sv-card pain"><h3>ปัญหาที่พบบ่อย</h3><ul class="sv-list">{pains}</ul></div>
<div class="sv-card"><h3>แนวทางของ BAUHAUS DESIGN</h3><ul class="sv-list">{sols}</ul></div>
</div></div></section>

<section class="sv-sec"><div class="sv-wrap">
<h2><span class="mono">วิธีทำงาน</span>ขั้นตอนการทำงานอย่างเป็นระบบ</h2>
<div class="sv-steps" style="margin-top:24px">{steps}</div>
</div></section>

<section class="sv-sec"><div class="sv-wrap">
<h2><span class="mono">สิ่งที่คุณจะได้รับ</span>Deliverables และมาตรฐานอ้างอิง</h2>
<div class="sv-cols" style="margin-top:24px">
<div class="sv-card"><h3>งานส่งมอบหลัก</h3><ul class="sv-list">{delivs}</ul></div>
<div class="sv-card"><h3>มาตรฐานและกรอบงานที่อ้างอิง</h3><p style="margin:0 0 4px;color:var(--muted);font-size:14px">อ้างอิงเป็นแนวทางการทำงาน การรับรองอย่างเป็นทางการทำโดยผู้เชี่ยวชาญที่มีใบอนุญาตตามที่โครงการกำหนด</p><div class="sv-tags">{tags}</div></div>
</div></div></section>

<section class="sv-sec"><div class="sv-wrap sv-faq">
<h2><span class="mono">คำถามที่พบบ่อย</span>FAQ</h2>
{faq}
</div></section>

<section class="sv-band"><div class="sv-wrap">
<h2>{esc(p["cta_h"])}</h2>
<p>{esc(p["cta_p"])}</p>
<a class="btn primary" href="/#trial">เริ่มคุยกับผู้เชี่ยวชาญ</a>
<div class="sv-related">บริการที่เกี่ยวข้อง: {related}</div>
</div></section>
</main>
{FOOTER}
</body>
</html>
'''


PAGES = [
 {
  "slug": "services/bim-consulting",
  "title": "BIM Consulting Services Thailand — BAUHAUS DESIGN",
  "description": "บริการที่ปรึกษา BIM ครบวงจรในไทยและเอเชีย: BIM Management, ISO 19650, Clash Detection, 4D/5D BIM, Scan to BIM และ Digital Twin สำหรับเจ้าของโครงการและผู้พัฒนา",
  "service_name": "BIM Consulting Services",
  "eyebrow": "DIGITAL ENGINEERING · BIM CONSULTING",
  "h1": "ที่ปรึกษา BIM และวิศวกรรมดิจิทัล สำหรับโครงการระดับสากล",
  "lead": "BAUHAUS DESIGN ช่วยเจ้าของโครงการ ผู้พัฒนา และทีมออกแบบ วางระบบ BIM ให้ควบคุมคุณภาพ งบประมาณ และเวลาได้จริง ตั้งแต่วางแผน BIM Execution Plan จนถึงส่งมอบ Digital Twin",
  "crumbs": [["บริการ", "services/bim-consulting"], ["BIM Consulting", "services/bim-consulting"]],
  "what_h": "ขอบเขตบริการ BIM",
  "what_p": "เราให้บริการ BIM ตลอดวงจรโครงการ ตั้งแต่งานสถาปัตยกรรม โครงสร้าง งานระบบ ไปจนถึงการบริหารข้อมูลเพื่อการใช้งานอาคาร โดยยึดมาตรฐาน ISO 19650 เป็นหลัก",
  "services": [
   ("BIM Management & BEP", "วาง BIM Execution Plan, EIR, CDE และกำกับมาตรฐานโมเดลทั้งโครงการ"),
   ("Model Coordination", "รวมโมเดลสถาปัตย์ โครงสร้าง และ MEPF พร้อม Clash Detection ด้วย Navisworks"),
   ("4D / 5D BIM", "เชื่อมโมเดลกับแผนงานก่อสร้างและการประมาณราคา เพื่อคุมเวลาและงบ"),
   ("Scan to BIM", "แปลง Point Cloud เป็นโมเดล As-Built สำหรับงานรีโนเวตและอาคารเดิม"),
   ("BIM Automation", "ใช้ Dynamo และ Python ลดงานซ้ำ เพิ่มความแม่นยำของโมเดล"),
   ("Digital Twin & AIM", "ส่งมอบข้อมูลดิจิทัล (COBie/IFC) เพื่อการบริหารและบำรุงรักษาอาคาร"),
  ],
  "problems": [
   "แบบจากแต่ละทีมขัดกัน เจอปัญหาหน้างานจริงจึงต้องรื้อแก้",
   "ประมาณราคาคลาดเคลื่อน งบบานปลายระหว่างก่อสร้าง",
   "ข้อมูลโครงการกระจัดกระจาย ส่งต่อเพื่อบริหารอาคารไม่ได้",
   "ไม่มีมาตรฐานกลาง แต่ละฝ่ายทำโมเดลคนละแบบ",
  ],
  "solutions": [
   "Clash Detection ก่อนก่อสร้าง ลดการแก้งานหน้างาน",
   "5D BIM ผูกปริมาณกับราคา เห็นงบตามจริงตั้งแต่ออกแบบ",
   "Common Data Environment รวมข้อมูลไว้ที่เดียว ตรวจสอบย้อนหลังได้",
   "BIM Execution Plan และ ISO 19650 เป็นกรอบมาตรฐานเดียวทั้งทีม",
  ],
  "method": [
   ("Assess", "ประเมินความพร้อมและเป้าหมาย BIM ของโครงการ"),
   ("Plan", "จัดทำ BEP, EIR และตั้งค่า CDE"),
   ("Produce", "สร้างและประสานโมเดลตาม LOD ที่กำหนด"),
   ("Validate", "ตรวจสอบคุณภาพ Clash Detection และ Model Audit"),
   ("Handover", "ส่งมอบข้อมูลดิจิทัลเพื่อการใช้งานอาคาร"),
  ],
  "deliverables": [
   "BIM Execution Plan (BEP) และ EIR",
   "Federated Model และรายงาน Clash Detection",
   "4D Construction Sequencing / 5D Quantity & Cost",
   "As-Built / Scan to BIM Model",
   "ข้อมูลส่งมอบ COBie / IFC สำหรับ Facility Management",
  ],
  "standards": ["ISO 19650", "Autodesk Revit", "Navisworks", "BIM 360 / ACC", "Dynamo", "IFC / openBIM", "COBie"],
  "faq": [
   ("BIM consultant ทำอะไรบ้าง?", "ที่ปรึกษา BIM วางมาตรฐานและกระบวนการทำโมเดลสามมิติที่มีข้อมูล ประสานงานระหว่างทีมออกแบบและผู้รับเหมา ตรวจสอบความขัดแย้งของแบบก่อนก่อสร้าง และบริหารข้อมูลเพื่อส่งต่อการใช้งานอาคาร"),
   ("ISO 19650 คืออะไร?", "ISO 19650 เป็นมาตรฐานสากลสำหรับการบริหารข้อมูลตลอดวงจรโครงการด้วย BIM ครอบคลุมการวางแผนข้อมูล บทบาทหน้าที่ และการส่งมอบข้อมูลอย่างเป็นระบบ"),
   ("BIM กับ VDC ต่างกันอย่างไร?", "BIM คือแบบจำลองข้อมูลอาคาร ส่วน VDC (Virtual Design and Construction) คือการนำ BIM มาใช้วางแผนและจำลองการก่อสร้างจริง รวมถึงเวลาและต้นทุน"),
   ("เริ่มงาน BIM กับ BAUHAUS DESIGN อย่างไร?", "แจ้งประเภทอาคาร ขนาดโครงการ และเป้าหมายการใช้ BIM ทีมจะประเมินและเสนอขอบเขตงานพร้อมใบเสนอราคาเบื้องต้น"),
  ],
  "cta_h": "วางระบบ BIM ให้โครงการของคุณคุมงบและเวลาได้จริง",
  "cta_p": "ปรึกษาทีมวิศวกรรมดิจิทัลของ BAUHAUS DESIGN เพื่อประเมินขอบเขตงาน BIM ที่เหมาะกับโครงการ",
  "related": [("Data Center", "industries/data-center"), ("Healthcare", "industries/healthcare"), ("Project Management", "services/project-management")],
 },
 {
  "slug": "industries/data-center",
  "title": "Data Center BIM & Project Management Consultant — BAUHAUS DESIGN",
  "description": "ที่ปรึกษา BIM และบริหารโครงการ Data Center และ Mission Critical: Design Management, MEP Coordination, Owner's Representative และ Commissioning สำหรับ Hyperscale และ Colocation",
  "service_name": "Data Center BIM and Project Management",
  "eyebrow": "MISSION CRITICAL · DATA CENTER",
  "h1": "ที่ปรึกษา BIM และบริหารโครงการ Data Center",
  "lead": "สนับสนุนผู้พัฒนาและเจ้าของ Data Center ตั้งแต่ Hyperscale, Colocation จนถึง AI/GPU Facility ด้วยการบริหารแบบ การประสานงานระบบวิกฤต และการบริหารโครงการฝั่งเจ้าของ",
  "crumbs": [["อุตสาหกรรม", "industries/data-center"], ["Data Center", "industries/data-center"]],
  "what_h": "ขอบเขตบริการ Data Center",
  "what_p": "งาน Data Center ต้องการความแม่นยำของงานระบบไฟฟ้าและความเย็นในระดับสูง เราช่วยประสานทุกฝ่ายผ่าน BIM และบริหารโครงการเพื่อลดความเสี่ยงด้านเวลาและงบประมาณ",
  "services": [
   ("Design Management", "บริหารงานออกแบบสถาปัตย์ โครงสร้าง และ MEP ให้สอดคล้องกัน"),
   ("BIM Federation", "รวมและตรวจสอบโมเดลงานระบบวิกฤตเพื่อลดการชนกันของงาน"),
   ("Critical Systems Coordination", "ประสานระบบไฟฟ้า ความเย็น UPS เครื่องกำเนิดไฟฟ้า และ BMS/EPMS"),
   ("Owner's Representative", "เป็นตัวแทนเจ้าของดูแลคุณภาพ ต้นทุน และกำหนดการ"),
   ("Procurement & Schedule", "วางแผนจัดซื้อ กำหนดการ และบริหารความเสี่ยงโครงการ"),
   ("Commissioning & Handover", "ประสานการทดสอบระบบรวมและการส่งมอบข้อมูลดิจิทัล"),
  ],
  "problems": [
   "งานระบบไฟฟ้าและความเย็นซับซ้อน ประสานหลายฝ่ายไม่ทัน",
   "การเปลี่ยนแปลงแบบกระทบ CAPEX และกำหนดการอย่างมาก",
   "ความเสี่ยงเรื่องการทดสอบระบบรวมและความพร้อมใช้งาน",
   "เจ้าของขาดทีมเทคนิคฝั่งตัวเองในการกำกับผู้รับเหมา",
  ],
  "solutions": [
   "BIM Federation และ Clash Detection สำหรับงานระบบวิกฤต",
   "Change Management และ Project Controls คุม CAPEX และเวลา",
   "วางแผน Integrated Systems Testing และ Operational Readiness",
   "Owner's Representative กำกับผู้รับเหมาแทนเจ้าของอย่างเป็นกลาง",
  ],
  "method": [
   ("Plan", "ร่วมวาง Master Plan และข้อกำหนดการออกแบบ"),
   ("Coordinate", "ประสานงานระบบวิกฤตผ่าน BIM"),
   ("Control", "บริหารต้นทุน กำหนดการ และความเสี่ยง"),
   ("Commission", "ประสานการทดสอบระบบรวม"),
   ("Handover", "ส่งมอบข้อมูลสินทรัพย์และ Digital Twin"),
  ],
  "deliverables": [
   "Design Management และ MEP Coordination Report",
   "Federated BIM Model และ Clash Report",
   "Project Schedule และ CAPEX / Procurement Plan",
   "Risk Register และ Change Log",
   "Commissioning Coordination และ Digital Handover",
  ],
  "standards": ["Uptime Institute", "ANSI/TIA-942", "ASHRAE", "ISO 19650", "NFPA", "IEC"],
  "faq": [
   ("BIM ช่วยงานก่อสร้าง Data Center อย่างไร?", "BIM รวมแบบงานระบบไฟฟ้า ความเย็น และโครงสร้างไว้ในโมเดลเดียว ทำให้ตรวจพบการชนกันของงานระบบก่อนก่อสร้าง ลดการแก้งานหน้างานที่มีต้นทุนสูงในอาคารวิกฤต"),
   ("Owner's Representative คืออะไร?", "คือตัวแทนฝั่งเจ้าของโครงการที่ทำหน้าที่กำกับดูแลคุณภาพ ต้นทุน กำหนดการ และบริหารผู้รับเหมาแทนเจ้าของ เพื่อปกป้องผลประโยชน์และ CAPEX ของโครงการ"),
   ("รองรับโครงการในประเทศใดบ้าง?", "ทีมติดตามตลาด Data Center ในไทย สิงคโปร์ มาเลเซีย ญี่ปุ่น และฮ่องกง และทำงานร่วมกับพาร์ทเนอร์เฉพาะทางตามความต้องการของโครงการ"),
   ("BAUHAUS DESIGN รับรองงานวิศวกรรมไฟฟ้าเองหรือไม่?", "เราให้บริการประสานงานและบริหารโครงการ ส่วนงานที่ต้องมีใบอนุญาตวิศวกรรมจะดำเนินการโดยวิศวกรที่มีใบอนุญาตตามข้อกำหนดของแต่ละโครงการ"),
  ],
  "cta_h": "ลดความเสี่ยงโครงการ Data Center ตั้งแต่วันแรก",
  "cta_p": "ปรึกษาทีม Mission Critical ของ BAUHAUS DESIGN เพื่อวางแผนบริหารแบบและโครงการ",
  "related": [("BIM Consulting", "services/bim-consulting"), ("Industrial / EEC", "industries/industrial-eec"), ("Project Management", "services/project-management")],
 },
 {
  "slug": "industries/healthcare",
  "title": "Healthcare & Hospital Design Consultant Thailand — BAUHAUS DESIGN",
  "description": "ที่ปรึกษาออกแบบและบริหารโครงการโรงพยาบาล คลินิก คลินิกทันตกรรมและความงาม: Healthcare Architecture, BIM, Patient Journey, Infection Control และ Clinic Branding",
  "service_name": "Healthcare and Hospital Design",
  "eyebrow": "HEALTHCARE · HOSPITAL & CLINIC",
  "h1": "ออกแบบและบริหารโครงการด้านการแพทย์และสุขภาพ",
  "lead": "ตั้งแต่โรงพยาบาลเอกชน คลินิกทันตกรรม คลินิกความงาม จนถึงศูนย์สุขภาพ เราผสานการออกแบบที่เข้าใจผู้ป่วย มาตรฐานการแพทย์ และการสร้างแบรนด์ให้ธุรกิจเติบโต",
  "crumbs": [["อุตสาหกรรม", "industries/healthcare"], ["Healthcare", "industries/healthcare"]],
  "what_h": "ขอบเขตบริการด้านการแพทย์",
  "what_p": "งานอาคารการแพทย์ต้องสมดุลระหว่างประสบการณ์ผู้ป่วย การควบคุมการติดเชื้อ และข้อกำหนดเฉพาะทาง เราดูแลตั้งแต่ผังการใช้งานจนถึงแบรนด์ของคลินิก",
  "services": [
   ("Healthcare Architecture", "ออกแบบโรงพยาบาลและคลินิกตามมาตรฐานและการใช้งานจริง"),
   ("Patient Journey Design", "วางเส้นทางผู้ป่วยและผังพื้นที่ให้ลื่นไหลและปลอดภัย"),
   ("Infection Control Coordination", "ประสานการออกแบบควบคุมการติดเชื้อและงานระบบ"),
   ("Dental & Aesthetic Clinic", "ออกแบบและตกแต่งคลินิกทันตกรรมและความงามระดับพรีเมียม"),
   ("Healthcare BIM", "ใช้ BIM ลดความขัดแย้งของงานระบบในอาคารการแพทย์"),
   ("Clinic Branding", "สร้างแบรนด์ อัตลักษณ์ และประสบการณ์ลูกค้าให้คลินิก"),
  ],
  "problems": [
   "ผังพื้นที่ไม่รองรับเส้นทางผู้ป่วยและเครื่องมือแพทย์",
   "งานระบบและการควบคุมการติดเชื้อประสานกันไม่ครบ",
   "คลินิกใหม่สร้างแบรนด์ไม่ชัด แข่งขันยาก",
   "ขยายหลายสาขาแต่มาตรฐานงานไม่สม่ำเสมอ",
  ],
  "solutions": [
   "Patient Journey และ Space Planning ที่อิงการใช้งานจริง",
   "ประสาน Infection Control และ MEP ตั้งแต่ออกแบบ",
   "Clinic Branding และ Customer Experience ครบชุด",
   "ระบบแบบมาตรฐานสำหรับ Multi-Site Rollout",
  ],
  "method": [
   ("Brief", "เก็บความต้องการทางการแพทย์และธุรกิจ"),
   ("Concept", "ออกแบบผังและคอนเซปต์ประสบการณ์ผู้ป่วย"),
   ("Coordinate", "ประสานงานระบบและการควบคุมการติดเชื้อ"),
   ("Deliver", "คุมงานก่อสร้างและตกแต่งจนส่งมอบ"),
   ("Brand", "สร้างแบรนด์และเปิดตัวคลินิก"),
  ],
  "deliverables": [
   "ผังการใช้งานและ Patient Flow",
   "แบบสถาปัตยกรรมและตกแต่งภายใน",
   "การประสานงานระบบและการควบคุมการติดเชื้อ",
   "แผนการจัดวางเครื่องมือแพทย์ (ประสานงาน)",
   "Brand Identity และแนวทางสาขาต่อไป",
  ],
  "standards": ["ข้อกำหนดสถานพยาบาล", "Infection Control", "ISO 19650", "Accessibility", "WELL (แนวทาง)"],
  "faq": [
   ("BIM ช่วยลดความเสี่ยงงานโรงพยาบาลอย่างไร?", "อาคารการแพทย์มีงานระบบหนาแน่น BIM ช่วยรวมแบบงานระบบและสถาปัตย์ไว้ด้วยกัน ตรวจพบการชนกันก่อนก่อสร้าง และวางแผนพื้นที่สำหรับเครื่องมือแพทย์ได้แม่นยำ"),
   ("ลงทุนเปิดคลินิกทันตกรรมควรเริ่มอย่างไร?", "เริ่มจากกำหนดกลุ่มลูกค้าและบริการ จากนั้นวางผังพื้นที่ตามเส้นทางคนไข้ งานระบบและการควบคุมการติดเชื้อ ควบคู่กับการสร้างแบรนด์ ทีมช่วยวางทั้งงานออกแบบและคอนเซปต์ธุรกิจ"),
   ("รับงานขยายหลายสาขาไหม?", "รับครับ เราวางระบบแบบมาตรฐานเพื่อให้การเปิดสาขาใหม่มีคุณภาพและภาพลักษณ์ที่สม่ำเสมอ"),
   ("งานที่ต้องมีใบอนุญาตทำอย่างไร?", "งานที่ต้องมีผู้มีใบอนุญาตหรือการรับรองเฉพาะทางจะดำเนินการโดยผู้เชี่ยวชาญที่มีคุณสมบัติตามข้อกำหนดของโครงการ"),
  ],
  "cta_h": "สร้างคลินิกหรือโรงพยาบาลที่ทั้งใช้งานดีและเป็นแบรนด์ที่แข็งแรง",
  "cta_p": "ปรึกษาทีม Healthcare ของ BAUHAUS DESIGN เพื่อวางแผนโครงการและแบรนด์",
  "related": [("BIM Consulting", "services/bim-consulting"), ("Project Management", "services/project-management"), ("Data Center", "industries/data-center")],
 },
 {
  "slug": "industries/industrial-eec",
  "title": "Industrial & Factory Project Management (EEC) — BAUHAUS DESIGN",
  "description": "ที่ปรึกษา BIM และบริหารโครงการโรงงานและอุตสาหกรรมใน EEC ชลบุรี ระยอง: Factory Design Management, Industrial BIM, Owner's Representative, Cleanroom และ Warehouse",
  "service_name": "Industrial and Factory Project Management",
  "eyebrow": "INDUSTRIAL · EEC",
  "h1": "บริหารโครงการโรงงานและอุตสาหกรรมใน EEC",
  "lead": "สนับสนุนผู้ผลิตและผู้พัฒนานิคมในเขต EEC ชลบุรี ระยอง และฉะเชิงเทรา ด้วยการบริหารแบบ บริหารโครงการ และเป็นตัวแทนเจ้าของ ตั้งแต่โรงงานใหม่จนถึงการขยายและรีโนเวต",
  "crumbs": [["อุตสาหกรรม", "industries/industrial-eec"], ["Industrial / EEC", "industries/industrial-eec"]],
  "what_h": "ขอบเขตบริการอุตสาหกรรม",
  "what_p": "โครงการอุตสาหกรรมแข่งกับเวลาและต้นทุน เราช่วยวางแผนและประสานงานผ่าน BIM พร้อมบริหารโครงการฝั่งเจ้าของเพื่อให้โรงงานเริ่มผลิตได้ตามแผน",
  "services": [
   ("Factory Design Management", "บริหารงานออกแบบโรงงานและคลังสินค้าให้ตรงการใช้งาน"),
   ("Industrial BIM", "ใช้ BIM ประสานงานโครงสร้างและงานระบบในโรงงาน"),
   ("Owner's Representative", "เป็นตัวแทนเจ้าของกำกับผู้รับเหมาและคุณภาพงาน"),
   ("Cleanroom Coordination", "ประสานการออกแบบห้องสะอาดและงานระบบที่เกี่ยวข้อง"),
   ("Warehouse & Logistics", "ออกแบบและบริหารคลังสินค้าและศูนย์โลจิสติกส์"),
   ("CAPEX & Procurement", "วางแผนงบลงทุน จัดซื้อ และบริหารความเสี่ยง"),
  ],
  "problems": [
   "กำหนดการเริ่มผลิตแน่น แต่ละขั้นงานกระทบกันเป็นลูกโซ่",
   "งบลงทุนบานปลายจากการเปลี่ยนแปลงแบบ",
   "ประสานงานระบบและห้องสะอาดไม่ครบถ้วน",
   "เจ้าของขาดทีมเทคนิคกำกับผู้รับเหมาในพื้นที่",
  ],
  "solutions": [
   "Industrial BIM และ Clash Detection ลดการแก้งานหน้างาน",
   "Project Controls คุมกำหนดการและ CAPEX",
   "ประสานงาน Cleanroom และ MEP ตั้งแต่ออกแบบ",
   "Owner's Representative กำกับงานในพื้นที่ EEC",
  ],
  "method": [
   ("Plan", "วาง Master Plan และข้อกำหนดโรงงาน"),
   ("Design", "บริหารงานออกแบบและ BIM"),
   ("Build", "บริหารการก่อสร้างและคุณภาพ"),
   ("Control", "คุมต้นทุน กำหนดการ และความเสี่ยง"),
   ("Start-up", "ประสานความพร้อมเริ่มผลิต"),
  ],
  "deliverables": [
   "Master Plan และ Design Management Report",
   "Industrial BIM Model และ Clash Report",
   "Project Schedule และ CAPEX / Procurement Plan",
   "Risk Register และ QA/QC Report",
   "Operational Readiness Coordination",
  ],
  "standards": ["ISO 19650", "ข้อกำหนด BOI / EEC", "มาตรฐานโรงงาน", "Cleanroom (แนวทาง)"],
  "faq": [
   ("รับงานในนิคมอุตสาหกรรมใดบ้าง?", "ทีมทำงานในเขต EEC ชลบุรี ระยอง ฉะเชิงเทรา และปริมณฑล รวมถึงนิคมของ AMATA, WHA, Rojana และเขตพัฒนาอื่น ๆ ตามโครงการ"),
   ("BIM ช่วยงานโรงงานอย่างไร?", "BIM รวมแบบโครงสร้างและงานระบบไว้ด้วยกัน ตรวจพบการชนกันของงานก่อนก่อสร้าง และช่วยวางแผนการติดตั้งเครื่องจักรและงานระบบให้ตรงกำหนดเริ่มผลิต"),
   ("Owner's Representative ในงานอุตสาหกรรมคืออะไร?", "คือตัวแทนเจ้าของที่กำกับผู้รับเหมา คุณภาพงาน ต้นทุน และกำหนดการในพื้นที่ เพื่อให้โครงการเป็นไปตามแผนและปกป้องงบลงทุน"),
   ("ช่วยเรื่อง CAPEX และจัดซื้อไหม?", "ช่วยครับ เราวางแผนงบลงทุน จัดทำแผนจัดซื้อ และบริหารความเสี่ยงของโครงการตั้งแต่ต้น"),
  ],
  "cta_h": "เริ่มสายการผลิตได้ตามแผน ด้วยการบริหารโครงการที่รัดกุม",
  "cta_p": "ปรึกษาทีมอุตสาหกรรมของ BAUHAUS DESIGN สำหรับโครงการใน EEC และทั่วไทย",
  "related": [("BIM Consulting", "services/bim-consulting"), ("Data Center", "industries/data-center"), ("Project Management", "services/project-management")],
 },
 {
  "slug": "services/project-management",
  "title": "Project Management Consultancy (Owner's Rep) — BAUHAUS DESIGN",
  "description": "ที่ปรึกษาบริหารโครงการฝั่งเจ้าของ (PMC / Owner's Representative): Design Management, Construction Management, Project Controls, CAPEX, จัดซื้อ และบริหารความเสี่ยง",
  "service_name": "Project Management Consultancy",
  "eyebrow": "OWNER-SIDE · PROJECT MANAGEMENT",
  "h1": "ที่ปรึกษาบริหารโครงการฝั่งเจ้าของ",
  "lead": "BAUHAUS DESIGN เป็นตัวแทนเจ้าของโครงการ ดูแลตั้งแต่บริหารงานออกแบบ การก่อสร้าง ต้นทุน กำหนดการ และความเสี่ยง เพื่อให้โครงการเสร็จตามงบและเวลา",
  "crumbs": [["บริการ", "services/project-management"], ["Project Management", "services/project-management"]],
  "what_h": "ขอบเขตบริการบริหารโครงการ",
  "what_p": "เราทำหน้าที่ฝั่งเจ้าของโครงการโดยเป็นกลาง กำกับทีมออกแบบและผู้รับเหมาให้งานมีคุณภาพ โปร่งใส และควบคุมได้ตลอดโครงการ",
  "services": [
   ("Design Management", "บริหารทีมออกแบบให้ตรงความต้องการ งบ และเวลา"),
   ("Construction Management", "กำกับการก่อสร้างและคุณภาพงานหน้างาน"),
   ("Project Controls", "ควบคุมกำหนดการ ต้นทุน และรายงานความคืบหน้า"),
   ("CAPEX & Procurement", "วางแผนงบลงทุน จัดซื้อ และบริหารสัญญา (ประสานงาน)"),
   ("Risk & Change", "บริหารความเสี่ยงและการเปลี่ยนแปลงอย่างเป็นระบบ"),
   ("Commissioning & Handover", "ประสานการทดสอบระบบและการส่งมอบ"),
  ],
  "problems": [
   "เจ้าของไม่มีทีมเทคนิคกำกับผู้รับเหมาด้วยตัวเอง",
   "งบและกำหนดการคลาดเคลื่อน ไม่มีรายงานที่ชัดเจน",
   "การเปลี่ยนแปลงงานไม่มีการควบคุม เกิดข้อพิพาท",
   "หลายสัญญาและหลายทีม ประสานงานไม่เป็นระบบ",
  ],
  "solutions": [
   "Owner's Representative เป็นกลาง กำกับทุกฝ่ายแทนเจ้าของ",
   "Project Controls รายงานต้นทุนและกำหนดการตามจริง",
   "Change Management ควบคุมการเปลี่ยนแปลงอย่างโปร่งใส",
   "Stakeholder Management ประสานทุกสัญญาเป็นระบบเดียว",
  ],
  "method": [
   ("Define", "กำหนดเป้าหมาย ขอบเขต งบ และกำหนดการ"),
   ("Design", "บริหารงานออกแบบและการอนุมัติ"),
   ("Deliver", "กำกับการก่อสร้างและคุณภาพ"),
   ("Control", "ควบคุมต้นทุน กำหนดการ และความเสี่ยง"),
   ("Close", "ประสานการส่งมอบและความพร้อมใช้งาน"),
  ],
  "deliverables": [
   "Project Execution Plan และ Governance",
   "Master Schedule และ Cost Report",
   "Risk Register และ Change Log",
   "รายงานความคืบหน้าสำหรับผู้บริหาร",
   "Commissioning และ Handover Coordination",
  ],
  "standards": ["PMC / Owner's Rep", "Project Controls", "ISO 19650", "IPD (แนวทาง)"],
  "faq": [
   ("Owner's Representative protect CAPEX อย่างไร?", "ตัวแทนเจ้าของกำกับขอบเขตงาน ตรวจสอบการเบิกจ่ายตามความคืบหน้าจริง ควบคุมการเปลี่ยนแปลง และบริหารความเสี่ยง จึงช่วยป้องกันงบลงทุนบานปลาย"),
   ("PMC ต่างจากผู้รับเหมาอย่างไร?", "PMC หรือที่ปรึกษาบริหารโครงการทำงานฝั่งเจ้าของโดยเป็นกลาง กำกับและตรวจสอบผู้รับเหมา ไม่ใช่ผู้ก่อสร้างเอง จึงรักษาผลประโยชน์ของเจ้าของ"),
   ("เหมาะกับโครงการแบบไหน?", "เหมาะกับโครงการที่ซับซ้อน มีหลายสัญญาและหลายทีม หรือเจ้าของต้องการทีมเทคนิคกำกับงานแทนตน เช่น Data Center โรงพยาบาล โรงงาน โรงแรม และงานค้าปลีกหลายสาขา"),
   ("รับงานต่างจังหวัดและต่างประเทศไหม?", "รับครับ เราบริหารโครงการหลายพื้นที่และประสานงานข้ามประเทศผ่านระบบรายงานและ Dashboard"),
  ],
  "cta_h": "ให้ทีมฝั่งเจ้าของดูแลโครงการแทนคุณ",
  "cta_p": "ปรึกษาทีมบริหารโครงการของ BAUHAUS DESIGN เพื่อคุมงบ เวลา และคุณภาพ",
  "related": [("BIM Consulting", "services/bim-consulting"), ("Data Center", "industries/data-center"), ("Industrial / EEC", "industries/industrial-eec")],
 },
]


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    urls = ["", "collection"]  # homepage + collection
    for p in PAGES:
        out = os.path.join(root, p["slug"] + ".html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(page_html(p))
        urls.append(p["slug"])
        print("wrote", p["slug"] + ".html")

    # sitemap.xml
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        loc = SITE + "/" + u if u else SITE + "/"
        pri = "1.0" if u == "" else "0.8"
        sm.append(f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod>"
                  f"<changefreq>weekly</changefreq><priority>{pri}</priority></url>")
    sm.append("</urlset>")
    with open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    print("wrote sitemap.xml with", len(urls), "urls")


if __name__ == "__main__":
    main()
