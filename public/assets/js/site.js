/* ShultisLabs site JS: mobile nav, synthetic-ledger filters, and a no-JS-embed fallback
   for the official Ask ShultisLabs widget (loaded separately from https://ask.shultislabs.com/widget.js). */
(function () {
  "use strict";
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  var tools = document.querySelector(".ledger-tools");
  if (tools) {
    var cards = Array.prototype.slice.call(document.querySelectorAll("#evidence-ledger .record-card"));
    var status = document.getElementById("filter-status");
    tools.addEventListener("click", function (e) {
      var btn = e.target.closest("button[data-filter]");
      if (!btn) return;
      var f = btn.getAttribute("data-filter"), shown = 0;
      tools.querySelectorAll("button[data-filter]").forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
      cards.forEach(function (c) {
        var st = c.getAttribute("data-state");
        var ok = f === "all" || (f === "gaps" && (st === "MISSING" || st === "CONTRADICTED")) || (f === "verified" && st === "VERIFIED");
        c.hidden = !ok; if (ok) shown++;
      });
      if (status) status.textContent = "Showing " + shown + " of " + cards.length + " synthetic stages.";
    });
  }

  /* If the official widget script is blocked or fails to load, show a plain link to the live agent. */
  window.addEventListener("load", function () {
    setTimeout(function () {
      if (document.getElementById("asl-btn")) return;
      var a = document.createElement("a");
      a.className = "ask-noscript"; a.href = "https://ask.shultislabs.com/"; a.rel = "noopener";
      a.textContent = "Ask ShultisLabs ↗";
      document.body.appendChild(a);
    }, 2500);
  });
})();
