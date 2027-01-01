"""Public overview of the private research lab."""

def diagram(mobile=False):
    suffix = "mobile" if mobile else "desktop"
    mid = f"lab-arrow-{suffix}"
    p = []

    def box(x, y, w, title, sub, emph=False):
        stroke = "#22f080" if emph else "#1f6b49"
        fill = "#0d211a" if emph else "#0a1219"
        p.append(
            f'<g><rect x="{x}" y="{y}" width="{w}" height="68" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            f'<text x="{x+w/2}" y="{y+28}" text-anchor="middle" fill="#e8f1ec" font-size="17" font-weight="700">{title}</text>'
            f'<text x="{x+w/2}" y="{y+51}" text-anchor="middle" fill="#b7c9bf" font-size="14">{sub}</text></g>'
        )

    def arrow(d):
        p.append(f'<path d="{d}" fill="none" stroke="#22f080" stroke-width="1.8" marker-end="url(#{mid})"/>')

    def text(x, y, value, color="#b7c9bf", size=14, anchor="start", bold=False):
        weight = "700" if bold else "400"
        p.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}" font-weight="{weight}">{value}</text>')

    def label(x, y, value):
        text(x, y, value, "#22f080", 14, bold=True)

    def line(x1, y1, x2, y2):
        p.append(f'<path d="M{x1} {y1}H{x2}" stroke="#16302a"/>')

    if not mobile:
        w, h = 1020, 544
        label(28, 34, "LOCAL INFERENCE")
        box(28, 50, 270, "Raw evidence", "Frozen in read-only originals")
        arrow("M298 84 H338")
        box(342, 50, 650, "X79 on-demand inference host", "llama.cpp · dual-GPU Vulkan · 16 GB combined VRAM", True)
        text(28, 145, "By policy, raw captures (HAR, Burp, Takeout) stay on local machines and are not sent to hosted models.")

        line(28, 166, 992, 166)
        label(28, 197, "ONE BRAIN KNOWLEDGE PIPELINE")
        nodes = [
            (28, 204, "Bronze", "Agent-owned inboxes", False),
            (278, 204, "Silver", "Proposals · hashes · review", False),
            (528, 204, "Owner decision", "Approve or reject", True),
            (788, 204, "Gold", "Curated · controlled changes", True),
        ]
        for x, bw, t, s, e in nodes:
            box(x, 213, bw, t, s, e)
        arrow("M232 247 H274")
        arrow("M482 247 H524")
        arrow("M732 247 H784")
        p.append('<path d="M630 281 V305" fill="none" stroke="#22f080" stroke-width="1.8"/>')
        text(630, 326, "Approved promotion → separate audit record", anchor="middle")

        line(28, 346, 992, 346)
        label(28, 377, "RETRIEVAL AND RESEARCH WORKFLOW")
        box(28, 410, 220, "Security RAG", "Case-scoped read-only search")
        box(278, 410, 220, "Research skills", "Versioned · hash-checked")
        box(528, 410, 204, "Separate roles", "Research · challenge · review")
        box(788, 410, 204, "Human reviewer", "Final disclosure decision", True)
        arrow("M498 444 H524")
        arrow("M732 444 H784")
        text(28, 516, "The lab is private. Public parts: security-rag-demo and evidence-ledger.")
    else:
        w = 340
        y = 30

        def down(a, b):
            arrow(f"M170 {a} V{b}")

        def stack(items):
            nonlocal y
            for i, (t, s, e) in enumerate(items):
                box(20, y, 300, t, s, e)
                y += 68
                if i < len(items) - 1:
                    down(y, y + 24)
                    y += 28

        label(20, y, "LOCAL INFERENCE")
        y += 16
        stack([
            ("Raw evidence", "Frozen in read-only originals", False),
            ("X79 on-demand inference host", "Dual-GPU Vulkan · 16 GB VRAM", True),
        ])
        y += 26
        text(170, y, "By policy, raw captures (HAR, Burp, Takeout)", anchor="middle")
        y += 19
        text(170, y, "stay on local machines and are not sent", anchor="middle")
        y += 19
        text(170, y, "to hosted models.", anchor="middle")
        y += 20
        line(20, y, 320, y)
        y += 32
        label(20, y, "ONE BRAIN KNOWLEDGE PIPELINE")
        y += 16
        stack([
            ("Bronze", "Agent-owned inboxes", False),
            ("Silver", "Proposals · hashes · review", False),
            ("Owner decision", "Approve or reject", True),
            ("Gold", "Curated · controlled promotion", True),
        ])
        y += 26
        text(170, y, "Approved promotion → audit record", anchor="middle")
        y += 20
        line(20, y, 320, y)
        y += 32
        label(20, y, "RETRIEVAL AND RESEARCH WORKFLOW")
        y += 16
        stack([("Security RAG", "Case-scoped read-only search", False)])
        y += 20
        stack([
            ("Research skills", "Versioned · hash-checked", False),
            ("Separate roles", "Research · challenge · review", False),
            ("Human reviewer", "Final disclosure decision", True),
        ])
        y += 30
        text(170, y, "The lab is private.", anchor="middle")
        h = y + 20

    bg = f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="#070d14" stroke="#16302a"/>'
    return f'''<svg class="lab-diagram lab-diagram-{suffix}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="lab-title-{suffix} lab-desc-{suffix}" font-family="ui-sans-serif,system-ui,sans-serif">
<title id="lab-title-{suffix}">Research lab architecture</title>
<desc id="lab-desc-{suffix}">Raw evidence remains frozen in restricted read-only originals. An on-demand dual-GPU workstation supports local inference. By policy, raw captures (HAR, Burp, Takeout) stay on local machines and are not sent to hosted models. In the separate knowledge pipeline, new material is staged in agent-owned inboxes, proposals enter Silver with source and content hashes, and only an explicitly approved, hash-checked promotion can update Gold. Successful promotions create separate audit records. Case-scoped evidence search is read-only, research workflows are versioned, and a human owns the final disclosure decision.</desc>
<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#22f080"/></marker></defs>
{bg}
{''.join(p)}
</svg>'''


RESEARCH_LAB = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow"><a href="{r}work/">Work</a> / Research lab</div>
  <h1>Research lab</h1>
  <p class="lede">I built this lab to analyse sensitive evidence on hardware I control and to keep a record of how each conclusion was reached.</p>
  <p>The lab itself is private. The public parts are <a href="https://github.com/Josh-Shultis/security-rag-demo">security-rag-demo</a> and <a href="https://github.com/Josh-Shultis/evidence-ledger">evidence-ledger</a>.</p>
</div></section>

<section class="block" aria-labelledby="architecture"><div class="wrap">
  <h2 id="architecture">How the lab fits together</h2>
  <figure class="lab-figure">
""" + diagram(False) + diagram(True) + """
    <figcaption>Local inference, the reviewed knowledge pipeline, and the research workflow.</figcaption>
  </figure>
</div></section>

<section class="block alt" aria-labelledby="local-inference"><div class="wrap split">
  <div>
    <span class="idx">LOCAL INFERENCE</span>
    <h2 id="local-inference">Keeping sensitive evidence local</h2>
    <p>I analyse sensitive evidence on my own machine. By policy, raw captures (HAR, Burp, Takeout) stay on local machines and are not sent to hosted models. The original raw evidence stays frozen in read-only folders.</p>
  </div>
  <div class="prose">
    <p>The X79 Linux host is configured for on-demand local inference. It has 32 GB of system memory and 16 GB of combined GPU memory across two cards, using llama.cpp with Vulkan for model execution.</p>
    <p>The active model, context window and GPU offload profile are selected per task and verified at run time. I avoid presenting a previously loaded model or a historical context setting as a permanently available service.</p>
  </div>
</div></section>

<section class="block" aria-labelledby="one-brain"><div class="wrap">
  <span class="idx">KNOWLEDGE PIPELINE</span>
  <h2 id="one-brain">One Brain</h2>
  <p class="lab-intro">One Brain is an Obsidian-based working knowledge system, separate from Security RAG's raw evidence and provenance store. Contributions arrive in identity-scoped inboxes; agent proposals wait in Silver until an owner makes an explicit decision. The legacy direct-to-Gold auto-ingest path is disabled.</p>
  <ol class="grid g3 lab-tiers">
    <li class="card"><div class="meta">BRONZE</div><h3>Agent-owned inboxes</h3><p>New atomic contributions are staged separately from the canonical wiki.</p></li>
    <li class="card"><div class="meta">SILVER</div><h3>Proposals and review</h3><p>Proposals bind source and content hashes and wait for an explicit owner decision.</p></li>
    <li class="card"><div class="meta">GOLD</div><h3>Curated knowledge</h3><p>Only approved proposals can be applied through the controlled promoter.</p></li>
  </ol>
  <div class="callout lab-gate"><p>No agent writes Gold directly or approves its own proposal. The owner-controlled promoter rechecks the source, target path and content hashes before applying an explicitly approved change; a successful promotion writes a separate audit entry.</p></div>
</div></section>

<section class="block alt" aria-labelledby="retrieval"><div class="wrap split">
  <div>
    <span class="idx">LOCAL RETRIEVAL</span>
    <h2 id="retrieval">Security RAG</h2>
  </div>
  <div class="prose">
    <p>Approved knowledge search and case-scoped Security RAG are separate systems. QMD indexes approved wiki content and a separate skill registry; Security RAG exposes read-only retrieval scoped to the selected case. Raw HAR, Burp, Caido and Takeout material, cookies and tokens remain in restricted evidence storage and are not copied into the wiki or skill registry.</p>
    <p>Security RAG retrieval defaults to BM25 keyword search over SQLite, and bge-small-en-v1.5 is an optional local dense model.</p>
    <p>The public <a href="https://github.com/Josh-Shultis/security-rag-demo">security-rag-demo</a> repository is a synthetic, CI-tested demonstration. Its benchmark measures source retrieval and abstention on a small fixture, not generated-answer correctness or production-corpus performance.</p>
  </div>
</div></section>

<section class="block" aria-labelledby="skills"><div class="wrap">
  <span class="idx">RESEARCH WORKFLOWS</span>
  <h2 id="skills">Reusable research skills</h2>
  <p class="lab-intro">Reusable research workflows are versioned separately from evidence. A local skill-router prototype discovers candidates, requires explicit selection, verifies selected skill-file hashes, and checks required tools against the current client's live tool list.</p>
  <div class="grid g3">
    <div class="card"><h3>Collect and examine evidence</h3>
      <ul class="prose">
        <li>Evidence intake and provenance hashing</li>
        <li>Burp and HAR forensics</li>
        <li>Google Takeout forensics</li>
      </ul>
    </div>
    <div class="card"><h3>Check the claims</h3>
      <ul class="prose">
        <li>A claim ledger that labels every claim VERIFIED, CORROBORATED, INFERENCE, MISSING, CONTRADICTED, or NOT TESTED</li>
        <li>A check before submission against known reasons vendors close reports</li>
        <li>Independent skeptical review</li>
      </ul>
    </div>
    <div class="card"><h3>Prepare the report</h3>
      <ul class="prose">
        <li>Reproduction evidence packages</li>
        <li>Concise report writing</li>
      </ul>
    </div>
  </div>
</div></section>

<section class="block alt" aria-labelledby="agents"><div class="wrap split">
  <div>
    <span class="idx">MULTI-AGENT WORKFLOW</span>
    <h2 id="agents">Separate roles, human decision</h2>
  </div>
  <div class="prose">
    <p>The orchestration prototype separates bounded research, evidence review, independent challenge, synthesis and report-drafting stages. Evidence-derived work is kept on the local inference path; model output is treated as a proposal, not proof. A human owns the final disclosure decision and every external submission.</p>
  </div>
</div></section>

<section class="block" aria-labelledby="public-parts"><div class="wrap">
  <span class="idx">PUBLIC PARTS</span>
  <h2 id="public-parts">What you can inspect</h2>
  <p class="lab-intro">The lab itself is private because it works with sensitive evidence. The public parts are these repositories:</p>
  <div class="grid g2">
    <article class="card link"><h3><a href="https://github.com/Josh-Shultis/security-rag-demo">security-rag-demo</a></h3><p>A synthetic security investigation with source-linked evidence and regression tests.</p></article>
    <article class="card link"><h3><a href="https://github.com/Josh-Shultis/evidence-ledger">evidence-ledger</a></h3><p>Local evidence curation that preserves original files and flags ambiguous cases for manual review.</p></article>
  </div>
</div></section>
"""
