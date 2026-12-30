/* BAUHAUS DESIGN — Original House Concept Collection.
   A scroll presentation after the intro film, set on a Swiss grid in the manner of
   Josef Müller-Brockmann: flush-left sans type, a 12-column grid, a red signal colour,
   concentric circles, and type that moves in time with the pictures.
   All 50 plates are AI-generated design concepts, not built projects. */
(function () {
  "use strict";
  var mount = document.getElementById("collection");
  if (!mount || mount.getAttribute("data-ready")) return;
  mount.setAttribute("data-ready", "1");

  var D = [["Rice Field Engawa House","Arrival at dawn","บ้านชานไม้ริมนา • ภาคกลาง","แสงเช้าเหนือผืนนา ชานไม้ยกพื้นเชื่อมบ้านกับธรรมชาติ ไม่ต้องสร้างกำแพงระหว่างคนกับภูมิทัศน์"],["Rice Field Engawa House","Tea on the engawa","บ้านชานไม้ริมนา • ภาคกลาง","ชานยาวเป็นพื้นที่กลางของครอบครัว นั่งห้อยขา ดื่มชา พูดคุย และมองทุ่งนาที่เปลี่ยนสีทุกฤดู"],["Rice Field Engawa House","A shared table","บ้านชานไม้ริมนา • ภาคกลาง","โต๊ะไม้กลางบ้านและหลังคาโชว์โครงสร้างเปิดพื้นที่ให้ทุกคนใช้ชีวิตร่วมกัน พร้อมรับแสงและมุมมองสวน"],["Rice Field Engawa House","Quiet morning","บ้านชานไม้ริมนา • ภาคกลาง","ห้องนอนเรียบง่ายเปิดช่องมองธรรมชาติ วัสดุไม้และผ้าทอสร้างความอบอุ่นโดยไม่ต้องตกแต่งมาก"],["Rice Field Engawa House","Home at dusk","บ้านชานไม้ริมนา • ภาคกลาง","เมื่อฟ้าเริ่มมืด แสงอุ่นในบ้านชวนทุกคนกลับมารวมกันบนชานและโต๊ะอาหารอีกครั้ง"],["Baan Naa Lanna","Rural compound","เรือนไม้พื้นถิ่นอีสาน–ล้านนาร่วมสมัย","เรือนยกพื้นตีความสถาปัตยกรรมอีสานและล้านนา ใช้หลังคาซ้อน ชายคายื่น และทางเดินเชื่อมสวนด้วยสัดส่วนร่วมสมัย"],["Baan Naa Lanna","A verandah for conversation","เรือนไม้พื้นถิ่นอีสาน–ล้านนาร่วมสมัย","ชานกว้างเป็นพื้นที่พบปะ รับประทานอาหาร และต้อนรับญาติ มองเห็นบ่อน้ำและทุ่งนาจากมุมสูง"],["Baan Naa Lanna","Living under timber","เรือนไม้พื้นถิ่นอีสาน–ล้านนาร่วมสมัย","โครงจันทันและผนังไม้เป็นส่วนหนึ่งของภาษาการออกแบบ เฟอร์นิเจอร์เตี้ยและงานจักสานพาเข้าถึงวิถีท้องถิ่น"],["Baan Naa Lanna","Sleeping with the breeze","เรือนไม้พื้นถิ่นอีสาน–ล้านนาร่วมสมัย","ช่องเปิดและระเบียงสร้างความใกล้ชิดกับธรรมชาติ ฟังก์ชันในบ้านควรปรับตามแดด ฝน และลมของพื้นที่จริง"],["Baan Naa Lanna","Twilight village life","เรือนไม้พื้นถิ่นอีสาน–ล้านนาร่วมสมัย","ช่วงเย็นเป็นเวลาของครอบครัว แสงจากเรือนและชานสะท้อนผิวน้ำ ทุ่งนากลายเป็นฉากหลังของชีวิตประจำวัน"],["Little Forest House","A home in a bamboo garden","บ้านไม้เก่าในสวน • Reclaimed Timber","รูปทรงจั่วเรียบง่าย ชานไม้และสวนครัว ใช้แรงบันดาลใจจากไม้เก่าที่นำกลับมาใช้งานอีกครั้ง"],["Little Forest House","Slow tea veranda","บ้านไม้เก่าในสวน • Reclaimed Timber","นั่งดื่มชา อ่านหนังสือ หรือนั่งเล่นกับสัตว์เลี้ยงบนชานที่รับร่มเงา ทั้งหมดเป็นกิจกรรมธรรมดาที่มีความหมาย"],["Little Forest House","The communal room","บ้านไม้เก่าในสวน • Reclaimed Timber","โถงกลางเปิดถึงโครงหลังคา ไม้ที่มีร่องรอยเดิม ไฟอุ่น และเฟอร์นิเจอร์น้อยชิ้น ทำให้บ้านรู้สึกเป็นกันเอง"],["Little Forest House","The honest grain of wood","บ้านไม้เก่าในสวน • Reclaimed Timber","ผิวสัมผัสของไม้ไม่ต้องสมบูรณ์แบบ ร่องรอยและสีที่เปลี่ยนไปคือคุณค่า ควรตรวจชนิดไม้และสภาพก่อนนำกลับมาใช้"],["Little Forest House","Light among the bamboo","บ้านไม้เก่าในสวน • Reclaimed Timber","ตอนพลบค่ำ เรือนเล็กมองเห็นแสงอุ่นผ่านช่องเปิด สวนไผ่ให้ความเป็นส่วนตัวอย่างอ่อนโยน"],["Komorebi House","A house renewed","บ้านรีโนเวทในเมือง • Japanese Tropical","ปรับบ้านเดิมให้ร่วมสมัยด้วยระแนงไม้ หลังคาที่มีชายคา และกระจกเชื่อมสวน ไม่จำเป็นต้องรื้อทิ้งทั้งหมด"],["Komorebi House","An everyday courtyard","บ้านรีโนเวทในเมือง • Japanese Tropical","ชานใต้ต้นไม้เป็นที่พักเล็ก ๆ ของคนในเมือง เมื่อกลับจากงานสามารถนั่งพักและคุยกับคนในครอบครัวได้"],["Komorebi House","The garden becomes interior","บ้านรีโนเวทในเมือง • Japanese Tropical","เปิดมุมมองผ่านกระจกให้โถงนั่งเล่นและสวนทำงานร่วมกัน ใช้สีธรรมชาติและวัสดุที่สัมผัสสบาย"],["Komorebi House","A window-side retreat","บ้านรีโนเวทในเมือง • Japanese Tropical","ม้านั่งริมหน้าต่างทำหน้าที่เป็นพื้นที่อ่านหนังสือ นั่งพัก และมองแสงเงาที่เคลื่อนไปบนระแนงไม้"],["Komorebi House","The promise of home","บ้านรีโนเวทในเมือง • Japanese Tropical","แสงอุ่นจากภายในมองผ่านสวนที่เก็บรักษาไว้ บ้านกลายเป็นที่พักใจตรงข้ามกับความวุ่นวายของเมือง"],["Silent Water Courtyard","A reflective courtyard","บ้านคอร์ตน้ำ • Tropical Modern","จัดผังบ้านล้อมคอร์ตน้ำและต้นไม้ใหญ่ ใช้คอนกรีตเปลือยคู่ไม้เพื่อสร้างความสงบและจังหวะของเงา"],["Silent Water Courtyard","A pause beside water","บ้านคอร์ตน้ำ • Tropical Modern","ชานริมบ่อน้ำเป็นพื้นที่นั่งพัก จิบชา และสัมผัสลมธรรมชาติ ต้องออกแบบขอบบ่อ ระดับน้ำ และทางเดินอย่างปลอดภัย"],["Silent Water Courtyard","Living with reflections","บ้านคอร์ตน้ำ • Tropical Modern","พื้นที่นั่งเล่นเปิดมุมมองไปยังน้ำและสวน แสงสะท้อนเป็นส่วนหนึ่งของบรรยากาศภายในบ้าน"],["Silent Water Courtyard","Rest beyond the glass","บ้านคอร์ตน้ำ • Tropical Modern","ห้องนอนเปิดมุมไปยังคอร์ตอย่างเป็นส่วนตัว เลือกผิววัสดุและผ้าสีธรรมชาติให้สอดคล้องกับความสงบ"],["Silent Water Courtyard","The evening water garden","บ้านคอร์ตน้ำ • Tropical Modern","เมื่อแสงอาทิตย์ลดลง เงาสะท้อนและแสงในเรือนเปลี่ยนบรรยากาศจากกลางวันเป็นช่วงเวลาพักผ่อน"],["Garden Room House","Two wings around a garden","บ้านสวนในเมือง • Nature & Family","วางเรือนขนาดกะทัดรัดรอบสวนกลางบ้าน ผนังอิฐสีอ่อน กระจกและไม้สร้างจังหวะที่อบอุ่น"],["Garden Room House","Family on the deck","บ้านสวนในเมือง • Nature & Family","พื้นที่ชานเป็นรอยต่อของบ้านกับสวน ใช้เวลาร่วมกันโดยยังมีความเป็นส่วนตัวจากเพื่อนบ้าน"],["Garden Room House","Light through the living room","บ้านสวนในเมือง • Nature & Family","ห้องนั่งเล่นจัดเฟอร์นิเจอร์ให้อยู่ใกล้ช่องเปิด มองสวนได้จากหลายมุม พร้อมชายคาที่ช่วยควบคุมแดด"],["Garden Room House","A quiet garden bedroom","บ้านสวนในเมือง • Nature & Family","ห้องนอนเรียบง่ายสัมผัสสวนผ่านช่องเปิด เมื่อออกแบบจริงต้องพิจารณาความเป็นส่วนตัวและกันแมลง"],["Garden Room House","A garden lantern at dusk","บ้านสวนในเมือง • Nature & Family","แสงอุ่นจากบ้านส่องสู่สวนเป็นบรรยากาศของการกลับบ้าน เหมาะกับครอบครัวที่ต้องการพื้นที่สีเขียวส่วนตัว"],["Machiya Light Court","The narrow face of a home","บ้านแคบลึก • Kyoto–Nara Inspired","บ้านสองชั้นในชุมชนอนุรักษ์สมมติ ใช้สัดส่วนต่ำ จั่วกระเบื้อง และระแนงแบบ Machiya ไม่ได้อ้างกฎหมายความสูงเดียวกันทั้งเมือง"],["Machiya Light Court","The light court","บ้านแคบลึก • Kyoto–Nara Inspired","ผังที่แคบและลึกใช้คอร์ตกลางบ้านหรือ Tsuboniwa เปิดช่องให้แสงและสวนเข้าสู่ทางเดิน เพิ่มความรู้สึกโปร่ง"],["Machiya Light Court","A small tea room","บ้านแคบลึก • Kyoto–Nara Inspired","วัฒนธรรมการดื่มชาถูกตีความเป็นพื้นที่ใช้งานจริง โต๊ะเตี้ย ฉากเลื่อน และช่องมองสวน ทำให้บ้านเล็กมีความหมาย"],["Machiya Light Court","Tea and craftsmanship","บ้านแคบลึก • Kyoto–Nara Inspired","บรรยากาศชาในมุมสงบคู่กับโครงไม้และงานเข้าไม้แบบดั้งเดิม แนวคิดรอยต่อต้องให้ช่างและวิศวกรยืนยันก่อนก่อสร้าง"],["Machiya Light Court","Evening in the old quarter","บ้านแคบลึก • Kyoto–Nara Inspired","แสงผ่านระแนงไม้และถนนสายเล็ก สื่อการเคารพบรรยากาศชุมชนเกียวโต–นาราโดยไม่จำลองวัดหรืออาคารจริง"],["Lightframe Reuse House","The modest material palette","บ้านโมดูลาร์ร่วมสมัย • Galvanized Steel","เหล็กกัลวาไนซ์ แผ่นโพลีคาร์บอเนต และไม้เก่าที่นำกลับมาใช้ สร้างบ้านโครงเบาที่เรียบร้อยและโปร่ง"],["Lightframe Reuse House","Everyday porch","บ้านโมดูลาร์ร่วมสมัย • Galvanized Steel","โครงสร้างโมดูลาร์เปิดระเบียงให้คนปลูกต้นไม้ นั่งพัก หรือจิบชา โดยเน้นร่มเงาจากชายคากว้าง"],["Lightframe Reuse House","A lightweight living room","บ้านโมดูลาร์ร่วมสมัย • Galvanized Steel","แผงโปร่งแสงและช่องเปิดกรองแสงให้ห้องนั่งเล่นอบอุ่น ไม้รีไซเคิลช่วยเพิ่มผิวสัมผัสและกลิ่นอายบ้านเดิม"],["Lightframe Reuse House","Honest junctions and timber","บ้านโมดูลาร์ร่วมสมัย • Galvanized Steel","โชว์รอยต่อเหล็กและไม้ให้เป็นส่วนหนึ่งของงานอินทีเรีย ตรวจความร้อนจากแผ่นโปร่งแสงและสภาพไม้ก่อนเลือกใช้จริง"],["Lightframe Reuse House","Affordable warmth","บ้านโมดูลาร์ร่วมสมัย • Galvanized Steel","แสงเย็นลอดโพลีคาร์บอเนต ขณะที่ครอบครัวรับประทานอาหาร ความหรูไม่ได้มาจากราคาวัสดุ แต่เป็นคุณภาพของพื้นที่"],["Asa Gable House","A modern Japanese gable","บ้านหน้าจั่ว • Modern Japan","บ้านไม้สองชั้นขนาดพอดีครอบครัว ใช้โครงหลังคาจั่ว ช่องเปิดเต็มความสูง และชานไม้ด้านหน้า"],["Asa Gable House","A family threshold","บ้านหน้าจั่ว • Modern Japan","ชานใต้ชายคาทำหน้าที่เป็นพื้นที่เล่น นั่งพัก และต้อนรับแขก ช่วยให้ขอบเขตระหว่างบ้านกับสวนอ่อนโยนขึ้น"],["Asa Gable House","Under the timber roof","บ้านหน้าจั่ว • Modern Japan","โถงสูงเผยโครงสร้างไม้ แสงธรรมชาติและช่องกระจกให้ความต่อเนื่องกับสวน ไม่ต้องอาศัยการตกแต่งจำนวนมาก"],["Asa Gable House","Rest beneath the ridge","บ้านหน้าจั่ว • Modern Japan","ห้องนอนและมุมพักผ่อนใต้จั่วสร้างความรู้สึกโอบอุ้ม ใช้สีผ้าและไม้ที่สงบเป็นธรรมชาติ"],["Asa Gable House","Return to the warm house","บ้านหน้าจั่ว • Modern Japan","แสงอุ่นจากห้องนั่งเล่นบอกถึงการรวมตัวของครอบครัวในช่วงเย็น ตัวบ้านมีความเป็นมิตรและดูเรียบง่าย"],["Nordic Meadow Cabin","A dark timber silhouette","บ้านไม้ Nordic × Japandi","รูปจั่วเรียบง่าย ผนังไม้โทนเข้มและชานไม้สีอ่อนสร้างความแตกต่างที่สวยงามกับสวนและทุ่งหญ้า"],["Nordic Meadow Cabin","Hygge outdoors","บ้านไม้ Nordic × Japandi","ชานเล็กในร่มเป็นพื้นที่พักผ่อนกับคนที่เรารัก ทำให้แนวคิด Hygge หรือความอบอุ่นเรียบง่ายเกิดขึ้นนอกบ้านได้"],["Nordic Meadow Cabin","A timber-lined living room","บ้านไม้ Nordic × Japandi","ผนังและเพดานไม้โทนอุ่นช่วยสร้างความเป็นหนึ่งเดียวกับเฟอร์นิเจอร์ ใช้ช่องเปิดเพื่อให้ธรรมชาติเข้ามามีบทบาท"],["Nordic Meadow Cabin","Morning at the window","บ้านไม้ Nordic × Japandi","หน้าต่างขนาดพอดีรับแสงเช้าและมุมมองสวน คงความรู้สึกสแกนดิเนเวียด้วยเส้นสายที่สะอาดและวัสดุแท้"],["Nordic Meadow Cabin","A cabin after sunset","บ้านไม้ Nordic × Japandi","แสงในบ้านเผยความอบอุ่นท่ามกลางสวนที่มืดลง เป็นภาพจบของการใช้ชีวิตช้า ๆ กับครอบครัว"]];
  var THEMES = ["The Rice Field", "Baan Naa", "Little Forest", "Komorebi", "Silent Water", "Garden Room", "Machiya Light Court", "Lightframe Reuse", "Asa Gable", "Nordic Meadow"];
  var P = "/assets/collection/";
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  // "home": opening, index and close on the home page. "full": the whole collection on /collection.
  var FULL = mount.getAttribute("data-mode") === "full", REG = FULL ? "/#register" : "#register";
  var topBar = document.querySelector(".top");
  function topH() { if (topBar) document.documentElement.style.setProperty("--top-h", topBar.offsetHeight + "px"); }
  if (FULL) { topH(); addEventListener("resize", topH); }

  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function img(i, cls, eager, sizes) {
    var n = pad(i + 1);
    return '<img src="' + P + "p" + n + '.webp" srcset="' + P + "t" + n + '.webp 520w, ' + P + "p" + n + '.webp 1280w" sizes="' + (sizes || "100vw") + '" alt="' + esc(D[i][0] + " — " + D[i][1] + ": " + D[i][3]) + '"' + (eager ? "" : ' loading="lazy"') + ' decoding="async"' + (cls ? ' class="' + cls + '"' : "") + ">";
  }
  // Letters wrapped for the kinetic headline: each one rises in turn, in time with the picture's wipe.
  function letters(s, base) {
    var out = "", k = 0;
    s.split(" ").forEach(function (w, wi) {
      if (wi) out += " ";
      out += '<span class="bx-w">';
      for (var j = 0; j < w.length; j++) out += '<span class="bx-c" style="--d:' + ((base || 0) + k++ * 28) + 'ms">' + esc(w[j]) + "</span>";
      out += "</span>";
    });
    return out;
  }

  /* ---------- 1. Opening: big type and a circle that opens onto the first plate ---------- */
  var h = '<div class="bx-open" data-pin="open"><div class="bx-stick">' +
    '<div class="bx-grid" aria-hidden="true">' + new Array(13).join("<i></i>") + "</div>" +
    '<figure class="bx-hole">' + img(0, "", true) + "</figure>" +
    '<div class="bx-disc" aria-hidden="true"></div>' +
    '<svg class="bx-rings" viewBox="0 0 400 400" aria-hidden="true">' +
    [190, 160, 130, 100, 70, 40].map(function (r) { return '<circle cx="200" cy="200" r="' + r + '"/>'; }).join("") + "</svg>" +
    '<div class="bx-type" aria-hidden="true">' +
    '<span class="bx-l" style="--s:-14;--x0:4vw">bauhaus</span>' +
    '<span class="bx-l" style="--s:10;--x0:18vw">original</span>' +
    '<span class="bx-l" style="--s:-20;--x0:-2vw">house</span>' +
    '<span class="bx-l" style="--s:16;--x0:30vw">concept</span></div>' +
    '<div class="bx-meta">' +
    '<h2 class="bx-sr">BAUHAUS Original House Concept Collection — The Art of Slow Living</h2>' +
    '<p><b>2026</b>Collection, Thailand</p>' +
    '<p><b>50</b>Plates, A3</p>' +
    '<p><b>10</b>Themes</p>' +
    '<p class="bx-meta-th">คอลเลกชันบ้านแนวคิดต้นฉบับ<br>ศิลปะของการใช้ชีวิตช้า ๆ</p></div>' +
    '<div class="bx-count" aria-hidden="true"><span>01</span>/50</div>' +
    '<p class="bx-hole-cap" aria-hidden="true">01 — ' + esc(D[0][0]) + " / " + esc(D[0][1]) + "</p>" +
    '<div class="bx-cue" aria-hidden="true">Scroll</div>' +
    "</div></div>";

  /* ---------- 2. Ten houses, panned sideways ---------- */
  h += '<div class="bx-strip" data-pin="strip"><div class="bx-stick">' +
    '<div class="bx-strip-h"><span>Index</span>' + (FULL ? "<span>10 houses / 50 plates</span>" : '<a href="/collection">ดูคอลเลกชันเต็ม 50 ภาพ →</a>') + "</div>" +
    '<div class="bx-track">';
  THEMES.forEach(function (t, c) {
    var i = c * 5;
    h += '<a class="bx-panel" href="' + (FULL ? "" : "/collection") + '#bx-ch-' + pad(c + 1) + '"><b>' + pad(c + 1) + "</b>" +
      '<span class="bx-panel-img">' + img(i, "", false, "(max-width:760px) 80vw, 44vw") + "</span>" +
      '<span class="bx-panel-t"><strong>' + esc(t) + "</strong>" + esc(D[i][0]) + "<em>" + esc(D[i][2]) + "</em></span></a>";
  });
  h += '</div><div class="bx-bar" aria-hidden="true"><i></i></div></div></div>';

  if (FULL) {
  /* ---------- 3. Statement ---------- */
  h += '<div class="bx-mani">' +
    '<p class="bx-eyebrow">The Art of Slow Living</p>' +
    '<p class="bx-big tx">บ้านที่ออกแบบให้ครอบครัว<br>ได้อยู่ช้าลง ใกล้ธรรมชาติขึ้น</p>' +
    '<div class="bx-cols">' +
    '<p><b>01</b>รูปทรงเรียบ ตรงไปตรงมา ทุกเส้นมีหน้าที่ ตามแนวคิด Bauhaus: form follows function</p>' +
    '<p><b>02</b>วัสดุแท้ ไม้ ปูน อิฐ เหล็ก และผ้าทอ ใช้ให้เห็นเนื้อแท้ ไม่ต้องตกแต่งเกินจำเป็น</p>' +
    '<p><b>03</b>แสง ลม สวน และน้ำเป็นส่วนหนึ่งของบ้าน จากทุ่งนาภาคกลางถึงเกียวโตและสแกนดิเนเวีย</p></div>' +
    '<p class="bx-note">ภาพทั้งหมดเป็นภาพแนวคิดการออกแบบที่สร้างด้วย AI ยังไม่ได้ก่อสร้างจริง และไม่ใช่แบบวิศวกรรม · AI-generated design concepts, not built, not engineering drawings.</p>' +
    "</div>";

  /* ---------- 4. Ten chapters ---------- */
  THEMES.forEach(function (t, c) {
    var i = c * 5, side = c % 2 ? " bx-flip" : "";
    h += '<article class="bx-ch' + side + '" id="bx-ch-' + pad(c + 1) + '" aria-labelledby="bx-t-' + c + '">' +
      '<div class="bx-num-w" aria-hidden="true"><div class="bx-num">' + pad(c + 1) + "</div></div>" +
      '<header class="bx-ch-h">' +
      '<p class="bx-eyebrow">Theme ' + pad(c + 1) + " / 10 · Plates " + pad(i + 1) + "–" + pad(i + 5) + "</p>" +
      '<h3 id="bx-t-' + c + '" class="bx-kin" aria-label="' + esc(t) + '"><span aria-hidden="true">' + letters(t, 180) + "</span></h3>" +
      '<p class="bx-house">' + esc(D[i][0]) + "</p>" +
      '<p class="bx-th">' + esc(D[i][2]) + "</p></header>" +
      '<figure class="bx-lead rv" data-open="' + i + '"><div class="bx-img" data-par>' + img(i, "", false, "(max-width:760px) 100vw, 56vw") + "</div>" +
      "<figcaption><b>" + pad(i + 1) + "</b><span>" + esc(D[i][1]) + "</span>" + esc(D[i][3]) + "</figcaption></figure>" +
      '<div class="bx-set">';
    for (var k = 1; k < 5; k++) {
      var j = i + k;
      h += '<figure class="bx-f rv" style="--d:' + (k * 90) + 'ms" data-open="' + j + '"><div class="bx-img">' + img(j, "", false, "(max-width:760px) 50vw, 25vw") + "</div>" +
        "<figcaption><b>" + pad(j + 1) + "</b><span>" + esc(D[j][1]) + "</span>" + esc(D[j][3]) + "</figcaption></figure>";
    }
    h += '</div><a class="bx-ask" href="' + REG + '" data-interest="' + esc(D[i][0]) + '"><span>อยากได้บ้านแนว ' + esc(D[i][0]) + '?</span><b>ปรึกษาสถาปนิกฟรี →</b></a></article>';
  });

  }

  /* ---------- 5. Close ---------- */
  h += '<div class="bx-end" data-pin="end"><div class="bx-end-in">' +
    '<p class="bx-end-l" aria-hidden="true"><span>The Art of</span><span>Slow Living</span></p>' +
    '<div class="bx-end-cta"><p>อยากได้บ้านแบบนี้? เล่าโจทย์ของคุณให้สถาปนิกตัวจริงฟัง แล้วพัฒนาแนวคิดเป็นแบบที่สร้างได้จริง</p>' +
    '<div class="bx-btns">' + (FULL ? "" : '<a class="bx-btn bx-btn-alt" href="/collection">ดูคอลเลกชันเต็ม 50 ภาพ</a>') +
    '<a class="bx-btn" href="' + REG + '">ปรึกษาสถาปนิก · ทดลองฟรี 30 วัน</a></div></div>' +
    '<p class="bx-note">50 แผ่นภาพแนวคิด · 10 ธีม · ภาพสร้างด้วย AI ยังไม่ได้ก่อสร้างจริง</p></div></div>';

  h += '<a class="bx-float" href="' + REG + '" aria-hidden="true" tabindex="-1">ลงทะเบียน · ทดลองฟรี 30 วัน</a>';

  /* ---------- Lightbox ---------- */
  h += '<div class="bx-lb" id="bxLb" role="dialog" aria-modal="true" aria-label="ดูภาพขนาดใหญ่" hidden>' +
    '<button class="bx-lb-x" type="button" aria-label="ปิด">×</button>' +
    '<button class="bx-lb-p" type="button" aria-label="ภาพก่อนหน้า">←</button>' +
    '<figure><img alt=""><figcaption></figcaption></figure>' +
    '<button class="bx-lb-n" type="button" aria-label="ภาพถัดไป">→</button></div>';

  mount.innerHTML = h;

  /* ---------- Interest: the house a visitor asked about rides along with their sign-up ---------- */
  mount.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("[data-interest]");
    if (!a) return;
    try { sessionStorage.setItem("bxInterest", a.getAttribute("data-interest")); } catch (err) {}
  });

  /* ---------- Floating sign-up pill: shown while the collection is on screen, not over the closing panel ---------- */
  var pill = mount.querySelector(".bx-float"), endEl = mount.querySelector(".bx-end"), openEl = mount.querySelector(".bx-open"), inColl = false, atEnd = false, atOpen = true;
  function pillState() {
    var done = window.debutSignup && window.debutSignup.registered && window.debutSignup.registered();
    var on = inColl && !atEnd && !atOpen && !done;
    pill.classList.toggle("on", on); pill.setAttribute("aria-hidden", on ? "false" : "true"); pill.tabIndex = on ? 0 : -1;
  }
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { inColl = es[0].isIntersecting; pillState(); }, { rootMargin: "-40% 0px -40% 0px" }).observe(mount);
    new IntersectionObserver(function (es) { atEnd = es[0].isIntersecting; pillState(); }).observe(endEl);
    new IntersectionObserver(function (es) { atOpen = es[0].isIntersecting; pillState(); }, { rootMargin: "0px 0px -50% 0px" }).observe(openEl);
  }

  /* ---------- Reveal on scroll ---------- */
  var rv = mount.querySelectorAll(".rv, .bx-ch-h, .bx-mani, .bx-end, .bx-open");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.12 });
    rv.forEach(function (el) { io.observe(el); });
  } else rv.forEach(function (el) { el.classList.add("in"); });

  /* ---------- Scroll-linked motion ---------- */
  var pins = [].slice.call(mount.querySelectorAll("[data-pin]"));
  var pars = [].slice.call(mount.querySelectorAll("[data-par]"));
  var track = mount.querySelector(".bx-track"), strip = mount.querySelector(".bx-strip");
  var count = mount.querySelector(".bx-count span"), lastN = 1;
  function sizeStrip() {
    if (!track || reduce) return;
    var extra = Math.max(0, track.scrollWidth - innerWidth);
    strip.style.height = "calc(" + extra + "px + 100vh)";
  }
  function frame() {
    ticking = false;
    var vh = innerHeight;
    pins.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.bottom < -vh || r.top > vh * 2) return;
      var span = Math.max(1, r.height - vh), p = Math.min(1, Math.max(0, -r.top / span));
      if (el.getAttribute("data-pin") === "end") p = Math.min(1, Math.max(0, 1 - r.top / vh));
      el.style.setProperty("--p", p.toFixed(4));
      if (el === strip && track) {
        track.style.transform = "translate3d(" + (-p * Math.max(0, track.scrollWidth - innerWidth)).toFixed(1) + "px,0,0)";
      }
      if (count && el.getAttribute("data-pin") === "open") {
        var n = Math.max(1, Math.min(50, Math.round(1 + p * 49)));
        if (n !== lastN) { count.textContent = pad(n); lastN = n; }
      }
    });
    pars.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      el.style.setProperty("--y", (((r.top + r.height / 2) / vh) - 0.5).toFixed(3));
    });
  }
  var ticking = false;
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  if (!reduce) {
    sizeStrip();
    addEventListener("scroll", onScroll, { passive: true });
    addEventListener("resize", function () { sizeStrip(); onScroll(); });
    addEventListener("load", function () {
      sizeStrip(); onScroll();
      // The pinned blocks get their height only now, so land on a chapter link (/collection#bx-ch-03) again.
      var t = location.hash && document.getElementById(location.hash.slice(1));
      if (t && mount.contains(t)) t.scrollIntoView();
    });
    frame();
  } else mount.classList.add("bx-still");

  /* ---------- Lightbox behaviour ---------- */
  var lb = document.getElementById("bxLb"), lbImg = lb.querySelector("img"), lbCap = lb.querySelector("figcaption"), cur = 0, opener = null;
  function show(i) {
    cur = (i + 50) % 50;
    lbImg.src = P + "p" + pad(cur + 1) + ".webp";
    lbImg.alt = D[cur][0] + " — " + D[cur][1];
    lbCap.innerHTML = "<b>" + pad(cur + 1) + " / 50</b> " + esc(D[cur][0]) + " / " + esc(D[cur][1]) + "<span>" + esc(D[cur][2]) + " — " + esc(D[cur][3]) + "</span>";
  }
  function open(i, from) { opener = from; show(i); lb.hidden = false; document.documentElement.classList.add("bx-lock"); lb.querySelector(".bx-lb-x").focus(); }
  function close() { lb.hidden = true; document.documentElement.classList.remove("bx-lock"); if (opener) opener.focus(); }
  mount.querySelectorAll("[data-open]").forEach(function (f) {
    f.tabIndex = 0; f.setAttribute("role", "button");
    f.setAttribute("aria-label", "ดูภาพใหญ่: " + D[+f.getAttribute("data-open")][1]);
    f.addEventListener("click", function () { open(+f.getAttribute("data-open"), f); });
    f.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(+f.getAttribute("data-open"), f); } });
  });
  lb.querySelector(".bx-lb-x").addEventListener("click", close);
  lb.querySelector(".bx-lb-p").addEventListener("click", function () { show(cur - 1); });
  lb.querySelector(".bx-lb-n").addEventListener("click", function () { show(cur + 1); });
  lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
  document.addEventListener("keydown", function (e) {
    if (lb.hidden) return;
    if (e.key === "Escape") close();
    else if (e.key === "ArrowLeft") show(cur - 1);
    else if (e.key === "ArrowRight") show(cur + 1);
  });
})();
