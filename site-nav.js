(function () {
  var dds = document.querySelectorAll(".x-dd");
  if (!dds.length) return;
  var nav = document.getElementById("x-nav");
  var hover = window.matchMedia("(hover: hover) and (min-width: 940px)");
  function setTop() { if (nav) document.documentElement.style.setProperty("--x-dd-top", nav.getBoundingClientRect().bottom + 6 + "px"); }
  function close(except) {
    dds.forEach(function (d) { if (d !== except) { d.classList.remove("is-open"); d.querySelector(".x-dd__btn").setAttribute("aria-expanded", "false"); } });
  }
  dds.forEach(function (dd) {
    var btn = dd.querySelector(".x-dd__btn"), t;
    function open(v) { if (v) close(dd); dd.classList.toggle("is-open", v); btn.setAttribute("aria-expanded", v ? "true" : "false"); if (v) setTop(); }
    btn.addEventListener("click", function (e) { e.stopPropagation(); open(!dd.classList.contains("is-open")); });
    dd.addEventListener("mouseenter", function () { if (hover.matches) { clearTimeout(t); open(true); } });
    dd.addEventListener("mouseleave", function () { if (hover.matches) { t = setTimeout(function () { open(false); }, 180); } });
  });
  document.addEventListener("click", function (e) { if (!e.target.closest(".x-dd")) close(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
  window.addEventListener("resize", setTop, { passive: true });
  window.addEventListener("scroll", function () { if (!hover.matches) close(); }, { passive: true });
})();
