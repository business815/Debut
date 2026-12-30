# คู่มือ: พาเว็บ BAUHAUS DESIGN ขึ้น Google (Google Search Console)

เอกสารนี้ให้คุณทำเองทีละขั้น ใช้เวลารวมประมาณ 15–20 นาที ต้องใช้บัญชี Google ของบริษัท
(แนะนำบัญชีกลาง เช่น อีเมลบริษัท ไม่ใช่บัญชีส่วนตัว เพื่อให้ทีมใช้ร่วมกันได้ภายหลัง)

เว็บจริงปัจจุบัน: **https://bauhausth.vercel.app**

---

## ขั้นที่ 1 — เปิด Google Search Console

1. เข้า https://search.google.com/search-console
2. ล็อกอินด้วยบัญชี Google ของบริษัท
3. กด **Add property** (เพิ่มเว็บไซต์)

## ขั้นที่ 2 — เลือกวิธียืนยันความเป็นเจ้าของ

จะมี 2 แบบให้เลือก ให้เลือกแบบขวามือ **URL prefix**

1. เลือกช่อง **URL prefix**
2. พิมพ์: `https://bauhausth.vercel.app`
3. กด **Continue**

## ขั้นที่ 3 — ยืนยันด้วยไฟล์ HTML (วิธีที่ง่ายที่สุดสำหรับเว็บนี้)

Google จะให้ไฟล์ยืนยันมา 1 ไฟล์ ชื่อประมาณ `googleXXXXXXXX.html`

1. ในหน้า Google เลือกวิธี **HTML file** แล้วกด **Download** เก็บไฟล์ไว้
2. ส่งไฟล์นั้นมาให้ผม (แนบในแชต หรือบอกชื่อไฟล์กับโค้ดข้างใน) ผมจะวางไฟล์ลงในเว็บที่ root
   แล้ว push ให้ขึ้นเว็บจริง ภายในไม่กี่นาที
3. กลับไปที่หน้า Google แล้วกด **Verify**

> ทางเลือก (ถ้าอยากทำเองทั้งหมด): ใช้วิธี **HTML tag** Google จะให้ `<meta name="google-site-verification" content="...">`
> ส่งโค้ด content นั้นมาให้ผม ผมจะใส่ในส่วน `<head>` ของทุกหน้าให้ แล้วกด Verify

## ขั้นที่ 4 — ส่ง Sitemap

เมื่อยืนยันผ่านแล้ว:

1. เมนูซ้าย เลือก **Sitemaps**
2. ช่อง "Add a new sitemap" พิมพ์: `sitemap.xml`
3. กด **Submit**

เว็บมี sitemap พร้อมแล้วที่ https://bauhausth.vercel.app/sitemap.xml (มี 7 หน้า)
Google จะเริ่มไล่เก็บข้อมูลทีละหน้า

## ขั้นที่ 5 — ขอให้ Google เก็บหน้าสำคัญก่อน (เร่งได้บางส่วน)

1. บนแถบค้นหาด้านบนของ Search Console วาง URL เช่น
   `https://bauhausth.vercel.app/services/bim-consulting`
2. กด Enter รอผลแล้วกด **Request indexing**
3. ทำซ้ำกับหน้าสำคัญอื่น ๆ

---

## หน้าสำคัญที่ควร Request indexing

- https://bauhausth.vercel.app/
- https://bauhausth.vercel.app/services/bim-consulting
- https://bauhausth.vercel.app/industries/data-center
- https://bauhausth.vercel.app/industries/healthcare
- https://bauhausth.vercel.app/industries/industrial-eec
- https://bauhausth.vercel.app/services/project-management
- https://bauhausth.vercel.app/collection

---

## สิ่งที่ควรรู้ (ความคาดหวังที่ตรงความจริง)

- **ไม่มีทางลัดขึ้นอันดับ 1 ทันที** Google ใช้เวลาตั้งแต่ไม่กี่วันถึงหลายสัปดาห์กว่าจะเก็บหน้าและเริ่มจัดอันดับ
  และอันดับขึ้นกับคุณภาพเนื้อหา ลิงก์ และคู่แข่ง ไม่มีใครรับประกันอันดับได้
- **อยากขึ้นหน้าแรกทันที** ทำได้ทางเดียวที่ถูกกฎคือ **Google Ads** (โฆษณาแบบจ่ายเงิน)
  ซึ่งตั้งแคมเปญแยกจาก SEO ได้ บอกผมถ้าต้องการ
- หลังผ่านไป 2–3 สัปดาห์ กลับมาดูที่เมนู **Performance** จะเห็นว่าคนค้นด้วยคำไหนแล้วเจอเรา
  นำคำเหล่านั้นมาต่อยอดเนื้อหาได้

---

## ขั้นถัดไปที่ผมทำต่อให้ได้

- เพิ่มหน้าบริการ/อุตสาหกรรมอื่นตามรายการคีย์เวิร์ด (เช่น Luxury Retail, Hospitality, Green Building)
- ทำเวอร์ชันภาษาอังกฤษของแต่ละหน้า พร้อม hreflang เพื่อจับลูกค้าต่างประเทศ
- เขียนบทความศูนย์ความรู้ (เช่น "ISO 19650 คืออะไร", "เลือกที่ปรึกษา BIM อย่างไร") เพื่อดึงการค้นหา
- ตั้งแคมเปญ Google Ads กับคีย์เวิร์ดที่มูลค่าสูง ถ้าต้องการขึ้นหน้าแรกทันที

เมื่อยืนยัน Search Console ผ่านแล้ว ส่งบอกผม จะช่วยดู Performance และวางแผนเนื้อหาต่อให้ครับ
