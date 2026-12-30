/* BAUHAUS DESIGN — sorts a contact into a business group and picks the page and email to send them.
   Used by /admin. window.bxSegment(event) -> { key, label, color, url, subject, body, sure } */
(function () {
  "use strict";
  var SITE = "https://bauhausth.vercel.app";
  // Order matters: the first group whose words match wins.
  var GROUPS = [
    { key: "health", label: "โรงพยาบาล · คลินิก · เวลเนส", color: "#0E7C66", url: "/industries/healthcare",
      words: ["โรงพยาบาล", "คลินิก", "ทันต", "ฟัน", "เวลเนส", "สปา", "ความงาม", "สุขภาพ", "hospital", "clinic", "dental", "wellness", "spa", "medical", "health", "longevity", "aesthetic"],
      pitch: "งานโรงพยาบาล คลินิก และศูนย์เวลเนส ที่ต้องประสานงานระบบซับซ้อนและเปิดใช้งานให้ตรงเวลา" },
    { key: "bim", label: "BIM · ดาต้าเซ็นเตอร์ · สนามบิน · โรงงาน", color: "#2438D6", url: "/bim",
      words: ["bim", "revit", "clash", "ดาต้า", "data center", "data centre", "สนามบิน", "airport", "โรงงาน", "factory", "eec", "คลังสินค้า", "warehouse", "นิคม", "industrial", "อุตสาหกรรม", "สถานี", "station", "อาคารสูง", "high-rise"],
      pitch: "งาน BIM และบริหารโครงการสำหรับอาคารที่ซับซ้อน เช่น ดาต้าเซ็นเตอร์ สนามบิน อาคารสูง และโรงงานในเขต EEC" },
    { key: "hotel", label: "โรงแรม · รีสอร์ต", color: "#8A5A00", url: "/portfolio#hospitality",
      words: ["โรงแรม", "รีสอร์ต", "รีสอร์ท", "hotel", "resort", "villa resort", "hospitality", "บูทีคโฮเทล", "เซอร์วิสอพาร์ตเมนต์", "serviced"],
      pitch: "งานออกแบบโรงแรมและรีสอร์ต ตั้งแต่ล็อบบี้ ห้องอาหาร จนถึง FF&E และการบริหารงานก่อสร้าง" },
    { key: "retail", label: "รีเทล · แบรนด์ · VM", color: "#B0004A", url: "/portfolio#retail",
      words: ["ร้าน", "บูติก", "boutique", "retail", "showroom", "โชว์รูม", "vm", "visual merchandising", "fit-out", "ฟิตเอาต์", "ห้าง", "mall", "flagship", "pop-up", "ป๊อปอัป"],
      pitch: "งานบูติก โชว์รูม Visual Merchandising และ fit-out สำหรับแบรนด์ระดับโลก" },
    { key: "brand", label: "แบรนด์ใหม่ · สตาร์ทอัพ", color: "#5B3FD6", url: "/studio",
      words: ["สตาร์ทอัพ", "startup", "แบรนด์ใหม่", "branding", "โลโก้", "logo", "identity", "packaging", "บรรจุภัณฑ์", "ธุรกิจใหม่", "sme"],
      pitch: "การสร้างแบรนด์ตั้งแต่ศูนย์ ทั้งกลยุทธ์ อัตลักษณ์ งานออกแบบ และการพาแบรนด์เข้าสู่ตลาดโลก" },
    { key: "office", label: "สำนักงาน · อาคารพาณิชย์", color: "#3C3C3C", url: "/services/project-management",
      words: ["สำนักงาน", "ออฟฟิศ", "office", "อาคารพาณิชย์", "commercial", "workplace", "ตึกแถว"],
      pitch: "งานสำนักงานและอาคารพาณิชย์ พร้อมบริหารโครงการฝั่งเจ้าของ คุมงบ เวลา และคุณภาพ" },
    { key: "home", label: "บ้าน · ที่พักอาศัย", color: "#2E7D50", url: "/collection",
      words: ["บ้าน", "ที่พักอาศัย", "คอนโด", "วิลล่า", "ทาวน์โฮม", "รีโนเวต", "ตกแต่งภายใน", "ห้องนอน", "house", "home", "villa", "condo", "residential", "renovation", "renovate", "interior"],
      pitch: "งานบ้านและที่พักอาศัย ตั้งแต่แนวคิด ออกแบบ จนถึงก่อสร้าง ในแบบที่ใช้ชีวิตช้าลงและใกล้ธรรมชาติขึ้น" }
  ];
  var GENERAL = { key: "other", label: "ยังไม่ชัด · ถามเพิ่ม", color: "#6B6B6B", url: "/studio",
    pitch: "บริการออกแบบ สร้างแบรนด์ BIM และบริหารโครงการของ BAUHAUS DESIGN" };

  function textOf(ev) {
    var d = (ev && ev.data) || {};
    return [d.project, d.topic, d.message, d.category, d.ticket, ev && ev.page].filter(Boolean).join(" ").toLowerCase();
  }
  // Thai words match anywhere; Latin words must be whole words ("spa" must not match "space").
  function has(t, w) {
    if (/^[\x00-\x7f]+$/.test(w)) return new RegExp("(^|[^a-z0-9])" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "([^a-z0-9]|$)").test(t);
    return t.indexOf(w) !== -1;
  }
  function pick(t) {
    for (var i = 0; i < GROUPS.length; i++) {
      for (var j = 0; j < GROUPS[i].words.length; j++) if (has(t, GROUPS[i].words[j])) return GROUPS[i];
    }
    return null;
  }
  window.bxSegment = function (ev) {
    var d = (ev && ev.data) || {}, g = pick(textOf(ev)), sure = !!g;
    g = g || GENERAL;
    var url = SITE + g.url, name = (d.name || "").trim();
    var hello = name ? "เรียนคุณ" + name : "สวัสดีครับ";
    var body = hello + "\n\n" +
      "ขอบคุณที่ติดต่อ BAUHAUS DESIGN ครับ จากที่แจ้งไว้" + (d.project ? " (" + d.project + ")" : "") + " ผมคิดว่าหน้านี้ตรงกับโครงการของคุณที่สุด:\n" +
      url + "\n\n" +
      "ในหน้านี้มีตัวอย่าง" + g.pitch + "\n\n" +
      (sure ? "" : "ขอรบกวนเล่าเพิ่มอีกนิดว่าเป็นโครงการประเภทไหน พื้นที่ประมาณเท่าไร และอยากเริ่มเมื่อไร ทีมจะได้แนะนำสถาปนิกที่ตรงงานที่สุดครับ\n\n") +
      "สะดวกคุยสั้น ๆ 20 นาทีช่วงไหนครับ ทีมสถาปนิกยินดีให้คำปรึกษาฟรีครับ\n\n" +
      "ขอแสดงความนับถือ\nBAUHAUS DESIGN (THAILAND) CO., LTD.\n" + SITE;
    return { key: g.key, label: g.label, color: g.color, url: url, sure: sure,
      subject: "BAUHAUS DESIGN · ข้อมูลที่ตรงกับโครงการของคุณ", body: body, email: d.email || "" };
  };
  window.bxSegmentGroups = GROUPS.map(function (g) { return { key: g.key, label: g.label, color: g.color, url: SITE + g.url }; }).concat([{ key: GENERAL.key, label: GENERAL.label, color: GENERAL.color, url: SITE + GENERAL.url }]);
})();
