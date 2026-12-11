"""Shared layout for the ShultisLabs static site."""
import json

SITE = "https://shultislabs.com"
EMAIL = "research@shultislabs.com"
GITHUB = "https://github.com/Josh-Shultis"
NAV = [("Work", "work/"), ("Methodology", "methodology/"), ("Tools", "tools/"), ("About", "about/"), ("Contact", "contact/")]

PERSON = {
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "Josh Shultis",
    "url": SITE + "/",
    "image": SITE + "/assets/img/og-card.jpg",
    "jobTitle": "Independent AI/LLM & Application Security Researcher",
    "email": "mailto:" + EMAIL,
    "worksFor": {"@type": "Organization", "name": "ShultisLabs", "url": SITE + "/"},
    "address": {"@type": "PostalAddress", "addressLocality": "Edmonton", "addressRegion": "AB", "addressCountry": "CA"},
    "knowsAbout": ["AI security", "LLM security", "Indirect prompt injection", "Agent tool authorization",
                   "Application security", "HTTP/API analysis", "Security evidence preservation", "Land surveying"],
    "sameAs": [GITHUB],
}


def page(path, title, desc, body, preview=False, jsonld=True, root=None):
    depth = 0 if path == "" else path.strip("/").count("/") + 1
    r = root or ("../" * depth if depth else "./")
    canonical = SITE + "/" + path
    def cur(href):
        return ' aria-current="page"' if path.startswith(href) else ""
    nav = "".join(f'<a href="{r}{h}"{cur(h)}>{n}</a>' for n, h in NAV)
    robots = '<meta name="robots" content="noindex, nofollow">' if preview else '<meta name="robots" content="index, follow">'
    ld = f'<script type="application/ld+json">{json.dumps(PERSON)}</script>' if jsonld else ""
    full_title = title if path == "" else f"{title} — Josh Shultis · ShultisLabs"
    return f"""<!doctype html>
<html lang="en-CA" data-root="{r}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#04070c">
<meta name="author" content="Josh Shultis">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ShultisLabs">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/img/og-card.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ShultisLabs owl logo — survey-grade security evidence for AI agents">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{full_title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/img/og-card.jpg">
<link rel="icon" href="{r}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{r}favicon-32.png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{r}site.webmanifest">
<link rel="preload" href="{r}assets/fonts/space-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css">
{ld}
<script src="{r}assets/js/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="{r}" aria-label="ShultisLabs home">
      <img src="{r}assets/img/mark-96.webp" width="34" height="34" alt="">
      <span>SHULTIS<b>LABS</b><small>SECURITY RESEARCH</small></span>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Primary">{nav}<a class="cta" href="{r}contact/">Hire Josh</a></nav>
  </div>
</header>
<main id="main">
{body.replace("{r}", r)}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="cols">
      <div>
        <img class="foot-logo" src="{r}assets/img/logo-full-800.webp" width="200" height="113" alt="ShultisLabs.com — Cyber Security Research" loading="lazy">
        <p>Survey-grade evidence for AI/LLM and application security. Independent research by Josh Shultis, Edmonton, Alberta, Canada.</p>
      </div>
      <div><h4>Site</h4><ul>{''.join(f'<li><a href="{r}{h}">{n}</a></li>' for n, h in NAV)}</ul></div>
      <div><h4>Trust</h4><ul>
        <li><a href="{r}disclosure/">Disclosure policy</a></li>
        <li><a href="{r}.well-known/security.txt">security.txt</a></li>
        <li><a href="{r}methodology/#statuses">Evidence standard</a></li>
      </ul></div>
      <div><h4>Elsewhere</h4><ul>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{GITHUB}" rel="me">GitHub · Josh-Shultis</a></li>
      </ul></div>
    </div>
    <div class="fine"><span>© 2026 Josh Shultis · ShultisLabs</span><span>Static site · no trackers · no cookies</span></div>
  </div>
</footer>
<button class="ask-launch" type="button" aria-expanded="false" aria-controls="ask-panel"><img src="{r}assets/img/mark-64.webp" width="28" height="28" alt="">Ask ShultisLabs</button>
<section class="ask-panel" id="ask-panel" role="dialog" aria-label="Ask ShultisLabs" hidden>
  <div class="ask-head"><div><strong>Ask ShultisLabs</strong><div class="st">CONNECTING…</div></div><button class="ask-close" type="button" aria-label="Close">×</button></div>
  <div class="ask-log" aria-live="polite"></div>
  <div class="ask-chips"><button type="button">What was the MCP fix?</button><button type="button">Explain the evidence method</button><button type="button">Is Josh available to hire?</button></div>
  <form class="ask-form"><label class="skip" for="ask-q">Question</label><input id="ask-q" type="text" maxlength="600" autocomplete="off" placeholder="Ask about Josh's public research…"><button type="submit">Ask</button></form>
  <div class="ask-note">Answers cite public pages only. Don't share secrets or private vulnerability details here.</div>
</section>
</body>
</html>
"""
