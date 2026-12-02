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
(function () {
  var WA_URL = "https://wa.me/919152335588?text=Hello%20Siddharth%20Sir!%20%F0%9F%91%8B%0A%0AI%20visited%20your%20website%20and%20felt%20interested%20in%20learning%20more%20about%20how%20you%20can%20help%20me%20overcome%20my%20challenges%20and%20improve%20my%20life.%0A%0ACould%20you%20please%20guide%20me%20and%20let%20me%20know%20how%20I%20can%20get%20started%3F%0A%0ALooking%20forward%20to%20connecting%20with%20you.%20%F0%9F%99%8F";
  document.querySelectorAll(".js-wa, .x-wa").forEach(function (link) { link.href = WA_URL; link.target = "_blank"; link.rel = "noopener"; });
  if (document.querySelector(".x-wa")) return;
  var a = document.createElement("a");
  a.className = "x-wa"; a.target = "_blank"; a.rel = "noopener";
  a.href = WA_URL;
  a.setAttribute("aria-label", "Book a free session with Siddharth");
  a.style.background = "#D4A64A";
  a.style.color = "#1b1b1b";
  a.style.boxShadow = "0 4px 16px rgba(0,0,0,.18)";
  a.innerHTML = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#1b1b1b" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.4 6.4 0 0 0 1.3 3.4 14.6 14.6 0 0 0 5.6 5c2.1.9 2.9.9 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.2-.3-.3-.6-.4z"/></svg><span>Book Free Session</span>';
  document.body.appendChild(a);
})();
/* ===== ADS =====
   AdSense: put your publisher ID below (looks like "ca-pub-1234567890123456").
   Leave empty until your AdSense account is created. */
(function () {
  var ADSENSE_ID = "";
  if (!ADSENSE_ID) return;
  var s = document.createElement("script");
  s.async = true; s.crossOrigin = "anonymous";
  s.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + ADSENSE_ID;
  document.head.appendChild(s);
})();
