/* BAUHAUS DESIGN — Studio, Portfolio and BIM pages: mobile menu and reveal on scroll. */
(function () {
  "use strict";
  var b = document.getElementById("menuBtn"), n = document.getElementById("nav");
  if (b && n) {
    b.addEventListener("click", function () { var o = n.classList.toggle("open"); b.setAttribute("aria-expanded", String(o)); });
    n.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", function () { n.classList.remove("open"); b.setAttribute("aria-expanded", "false"); }); });
  }
  var els = document.querySelectorAll(".st-rv, .st-fig");
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!("IntersectionObserver" in window) || reduce) { els.forEach(function (e) { e.classList.add("in"); }); return; }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { rootMargin: "0px 0px -10% 0px", threshold: 0.08 });
  els.forEach(function (e) { io.observe(e); });
})();
