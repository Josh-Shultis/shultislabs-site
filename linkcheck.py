#!/usr/bin/env python3
"""Crawl a locally served build and check every internal link/asset returns 200."""
import sys, re, urllib.request, urllib.parse
from html.parser import HTMLParser
start = sys.argv[1]; ext = "--external" in sys.argv
class P(HTMLParser):
    def __init__(s): super().__init__(); s.l=[]
    def handle_starttag(s,t,a):
        for k,v in a:
            if k in("href","src") and v: s.l.append(v)
seen={}; q=[start]; bad=[]; exts=set()
base=urllib.parse.urlparse(start)
while q:
    u=q.pop()
    if u in seen: continue
    try:
        r=urllib.request.urlopen(u,timeout=10); code=r.status; body=r.read(); ct=r.headers.get("content-type","")
    except urllib.error.HTTPError as e: code=e.code; body=b""; ct=""
    seen[u]=code
    if code!=200: bad.append((u,code)); continue
    if "html" in ct:
        p=P(); p.feed(body.decode("utf-8","replace"))
        for l in p.l:
            if l.startswith(("mailto:","#")): continue
            a=urllib.parse.urljoin(u,l).split("#")[0]
            if urllib.parse.urlparse(a).netloc==base.netloc: q.append(a)
            else: exts.add(a)
print(f"internal URLs checked: {len(seen)}; non-200: {len(bad)}")
for b in bad: print("  BAD",b)
if ext:
    for e in sorted(exts):
        try:
            req=urllib.request.Request(e,headers={"User-Agent":"Mozilla/5.0 linkcheck"}); c=urllib.request.urlopen(req,timeout=15).status
        except urllib.error.HTTPError as x: c=x.code
        except Exception as x: c=str(x)[:40]
        print(f"  ext {c} {e}")
