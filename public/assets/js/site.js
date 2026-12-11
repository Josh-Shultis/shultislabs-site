/* ShultisLabs site JS: mobile nav + "Ask ShultisLabs" drawer.
   The drawer talks to https://ask.shultislabs.com when it is live
   (GET /health, POST /api/ask {question} -> {answer, sources:[{title,url}]}).
   If the agent is unreachable it falls back to curated local answers. */
(function () {
  "use strict";
  var root = document.documentElement.getAttribute("data-root") || "/";
  var ASK = "https://ask.shultislabs.com";

  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  var LOCAL = [
    { k: ["mcp", "4912", "5390", "credit", "release", "open source", "filesystem"],
      a: "Josh reported an operator-visibility gap in the official MCP filesystem server (issue #4912). The maintainer shipped PR #5390, which logs the effective allowed directories and their source, and the v2.3.0 release notes credit @Josh-Shultis. It was an observability improvement, not an access-control bypass; access control failed closed in his tests.",
      s: [["Case study", root + "work/mcp-filesystem-effective-roots/"], ["Issue #4912", "https://github.com/modelcontextprotocol/servers/issues/4912"]] },
    { k: ["method", "evidence", "verified", "inference", "missing", "ledger", "standard", "claim"],
      a: "Every material claim gets a status: VERIFIED (directly supported by preserved evidence), CORROBORATED (independent sources agree), INFERENCE (interpretation), MISSING (required proof not yet captured) or CONTRADICTED (evidence disagrees). Retrieval, planning, execution and persistence each need their own evidence.",
      s: [["Methodology", root + "methodology/"]] },
    { k: ["survey", "background", "about", "who", "experience", "josh"],
      a: "Josh Shultis spent 15+ years in land surveying, where a traverse has to close and a plan has to be retraceable by someone who wasn't there. He now applies that discipline to AI/LLM and application security from Edmonton, Alberta.",
      s: [["About", root + "about/"]] },
    { k: ["tool", "rag", "repo", "github", "code", "demo"],
      a: "Public tooling: security-rag-demo (an offline, synthetic investigation with source-linked retrieval and a fixed control) and evidence-ledger (hash-based evidence curation that refuses to collapse distinct artifacts). Both run locally with no API keys.",
      s: [["Tools", root + "tools/"], ["GitHub", "https://github.com/Josh-Shultis"]] },
    { k: ["hire", "work", "contact", "email", "job", "contract", "role", "red team"],
      a: "Josh is open to full-time security research / AppSec roles, contract AI red-teaming and agent security reviews, and disclosure coordination help. Email research@shultislabs.com.",
      s: [["Contact", root + "contact/"]] },
    { k: ["disclos", "report", "vulnerab", "security.txt", "policy"],
      a: "To report a security issue in this site, use research@shultislabs.com (see security.txt). Josh's own research follows coordinated disclosure: methods are public, open vendor reports are not.",
      s: [["Disclosure policy", root + "disclosure/"]] }
  ];

  function localAnswer(q) {
    var t = q.toLowerCase(), best = null, score = 0;
    LOCAL.forEach(function (e) {
      var s = 0; e.k.forEach(function (w) { if (t.indexOf(w) !== -1) s++; });
      if (s > score) { score = s; best = e; }
    });
    return best || { a: "I can answer questions about Josh's MCP case study, evidence method, surveying background, tools and how to hire him. For anything else, email research@shultislabs.com.", s: [["Contact", root + "contact/"]] };
  }

  var launch = document.querySelector(".ask-launch");
  var panel = document.getElementById("ask-panel");
  if (!launch || !panel) return;
  var log = panel.querySelector(".ask-log");
  var form = panel.querySelector(".ask-form");
  var input = form.querySelector("input");
  var status = panel.querySelector(".st");
  var live = null;

  function safeUrl(u) {
    try { var x = new URL(u, location.href); return (x.protocol === "https:" || x.origin === location.origin) ? x.href : null; }
    catch (e) { return null; }
  }
  function add(role, text, sources) {
    var d = document.createElement("div");
    d.className = "msg " + role;
    d.textContent = text;
    (sources || []).forEach(function (s) {
      var href = safeUrl(s[1]); if (!href) return;
      var a = document.createElement("a"); a.className = "src"; a.href = href; a.textContent = "→ " + s[0];
      if (/^https:/.test(s[1]) && href.indexOf(location.origin) !== 0) { a.target = "_blank"; a.rel = "noopener"; }
      d.appendChild(a);
    });
    log.appendChild(d); log.scrollTop = log.scrollHeight;
  }
  function withTimeout(p, ms) {
    return Promise.race([p, new Promise(function (_, r) { setTimeout(function () { r(new Error("timeout")); }, ms); })]);
  }
  function probe() {
    if (live !== null) return Promise.resolve(live);
    return withTimeout(fetch(ASK + "/health", { mode: "cors", credentials: "omit" }), 3500)
      .then(function (r) { live = r.ok; }).catch(function () { live = false; })
      .then(function () {
        status.textContent = live ? "LIVE AGENT" : "OFFLINE MODE · CURATED ANSWERS";
        status.classList.toggle("live", !!live);
        return live;
      });
  }
  function ask(q) {
    add("me", q);
    probe().then(function (ok) {
      if (!ok) { var l = localAnswer(q); add("bot", l.a, l.s); return; }
      withTimeout(fetch(ASK + "/api/ask", { method: "POST", mode: "cors", credentials: "omit",
        headers: { "Content-Type": "application/json" }, body: JSON.stringify({ question: q.slice(0, 600) }) }), 20000)
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (j) {
          var src = (j.sources || []).slice(0, 4).map(function (s) { return [String(s.title || s.url), String(s.url || "")]; });
          add("bot", String(j.answer || "No answer returned."), src);
        })
        .catch(function () { var l = localAnswer(q); add("bot", l.a + "\n\n(The live agent didn't respond, so this is a curated answer.)", l.s); });
    });
  }
  function open() {
    panel.hidden = false; launch.setAttribute("aria-expanded", "true");
    if (!log.childElementCount) add("bot", "Hi. I answer questions about Josh Shultis's public security research, methods and availability, citing pages on this site. I never see private or unreleased findings.");
    probe(); input.focus();
  }
  function close() { panel.hidden = true; launch.setAttribute("aria-expanded", "false"); launch.focus(); }
  launch.addEventListener("click", function () { panel.hidden ? open() : close(); });
  panel.querySelector(".ask-close").addEventListener("click", close);
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) close(); });
  panel.querySelectorAll(".ask-chips button").forEach(function (b) {
    b.addEventListener("click", function () { ask(b.textContent); });
  });
  form.addEventListener("submit", function (e) {
    e.preventDefault(); var q = input.value.trim(); if (!q) return; input.value = ""; ask(q);
  });
})();
