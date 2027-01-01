#!/usr/bin/env python3
"""Build the ShultisLabs static site.

  python3 build.py                       # production build into public/
  python3 build.py --preview --base /shultislabs-site/ --out _site
                                         # noindex preview (GitHub Pages project URL)
"""
import argparse, os, shutil, sys, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from layout import page, SITE, EMAIL
from pages_home import HOME
from pages_work import WORK, CASE_MCP, CASE_AUTH, NOTE_RENDER, NOTE_TWO
from pages_lab import RESEARCH_LAB
from pages_rest import METHOD, TOOLS, ABOUT, CONTACT, DISCLOSURE, NOT_FOUND

PAGES = [
    ("", "Josh Shultis — AI & Application Security Research · ShultisLabs",
     "Independent AI/LLM and application-security researcher in Edmonton, Canada. I prove what AI agents actually did, with traces, native state and matched controls.", HOME, "1.0"),
    ("work/", "Work", "Case studies, runnable synthetic investigations, method notes and a public disclosure ledger from Josh Shultis.", WORK, "0.9"),
    ("work/mcp-filesystem-effective-roots/", "Case study: MCP filesystem effective allowlist",
     "How an operator-visibility gap in the official MCP filesystem server went from issue #4912 to PR #5390 to a credit in the v2.3.0 release notes.", CASE_MCP, "0.9"),
    ("work/agent-authorization/", "Case study: reconstructing an agentic AI authorization claim",
     "A synthetic, interactive 8-stage evidence ledger showing why an agent's 'review completed' message and a nearby success record do not establish an unauthorized action.", CASE_AUTH, "0.8"),
    ("work/research-lab/", "Research lab",
     "How I use local inference, a human-reviewed knowledge pipeline, local retrieval and reusable research workflows to analyse sensitive evidence.", RESEARCH_LAB, "0.8"),
    ("methodology/", "Methodology", "The ShultisLabs evidence standard: VERIFIED, CORROBORATED, INFERENCE, MISSING and CONTRADICTED claim statuses, triage-hardening rules and local-first evidence handling.", METHOD, "0.8"),
    ("tools/", "Tools", "Security RAG demo and Evidence Ledger: public, CI-tested, local-first tools for reviewable security investigations.", TOOLS, "0.8"),
    ("about/", "About", "Josh Shultis — independent AI/LLM and application-security researcher in Edmonton, Alberta.", ABOUT, "0.7"),
    ("contact/", "Contact", "Hire Josh Shultis for security research or AppSec roles, contract AI red-teaming, or disclosure coordination. research@shultislabs.com", CONTACT, "0.7"),
    ("disclosure/", "Responsible disclosure", "ShultisLabs testing scope, coordinated disclosure practice and how to report a security issue in this site.", DISCLOSURE, "0.4"),
    ("notes/rendering-vs-instruction/", "Rendering is not instruction-following",
     "A protocol for separating requests, rendering, ingestion and native action when testing AI agents.", NOTE_RENDER, "0.6"),
    ("notes/two-account-action-provenance/", "Two-account action provenance",
     "How to build a two-account reproduction that shows who controlled the input, whose authority acted, and where state persisted.", NOTE_TWO, "0.6"),
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="public")
    ap.add_argument("--preview", action="store_true", help="add noindex everywhere")
    ap.add_argument("--base", default="/", help="URL base path, used by 404.html")
    a = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, a.out)
    if os.path.abspath(out) != os.path.join(here, "public"):
        if os.path.exists(out): shutil.rmtree(out)
        shutil.copytree(os.path.join(here, "public"), out)
    for path, title, desc, body, _ in PAGES:
        d = os.path.join(out, path); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(path, title, desc, body, preview=a.preview))
    nf = NOT_FOUND.replace('href="/', f'href="{a.base}')
    open(os.path.join(out, "404.html"), "w", encoding="utf-8").write(page("404.html", "Page not found", "This page isn't on the ShultisLabs site.", nf, preview=True, jsonld=False, root=a.base))
    today = datetime.date.today().isoformat()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, *_, pr in PAGES:
        sm.append(f"  <url><loc>{SITE}/{path}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    if a.preview:
        open(os.path.join(out, "robots.txt"), "w", encoding="utf-8").write("# Preview build - not for indexing\nUser-agent: *\nDisallow: /\n")
    print(f"built {len(PAGES)} pages + 404 into {out} (preview={a.preview})")

if __name__ == "__main__":
    main()
