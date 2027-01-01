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
        box(342, 50, 650, "Local X79 Linux workstation", "llama.cpp · AMD RX 580 + NVIDIA GTX 1070 Ti · Qwen3-Coder", True)
        text(28, 145, "Sensitive evidence stays on the local machine. Raw captures never go to hosted models.")

        line(28, 166, 992, 166)
        label(28, 197, "ONE BRAIN KNOWLEDGE PIPELINE")
        nodes = [
            (28, 204, "Bronze", "Hermes · raw ingest", False),
            (278, 204, "Silver", "Agent-proposed notes", False),
            (528, 204, "Human review", "Approve or reject", True),
            (788, 204, "Gold", "Approved · read-only", True),
        ]
        for x, bw, t, s, e in nodes:
            box(x, 213, bw, t, s, e)
        arrow("M232 247 H274")
        arrow("M482 247 H524")
        arrow("M732 247 H784")
        p.append('<path d="M630 281 V305" fill="none" stroke="#22f080" stroke-width="1.8"/>')
        text(630, 326, "Every review decision → append-only audit log", anchor="middle")

        line(28, 346, 992, 346)
        label(28, 377, "RETRIEVAL AND RESEARCH WORKFLOW")
        box(28, 410, 220, "Security RAG", "Local research-note search")
        box(278, 410, 220, "Research skills", "Evidence, review, reporting")
        box(528, 410, 204, "Separate agents", "Review and provenance")
        box(788, 410, 204, "Human reviewer", "Final decision", True)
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
            ("Local X79 Linux workstation", "RX 580 + GTX 1070 Ti", True),
        ])
        y += 26
        text(170, y, "Raw captures stay local.", anchor="middle")
        y += 20
        line(20, y, 320, y)
        y += 32
        label(20, y, "ONE BRAIN KNOWLEDGE PIPELINE")
        y += 16
        stack([
            ("Bronze", "Hermes · raw ingest", False),
            ("Silver", "Agent-proposed notes", False),
            ("Human review", "Approve or reject", True),
            ("Gold", "Approved · read-only", True),
        ])
        y += 26
        text(170, y, "Every decision → audit log", anchor="middle")
        y += 20
        line(20, y, 320, y)
        y += 32
        label(20, y, "RETRIEVAL AND RESEARCH WORKFLOW")
        y += 16
        stack([("Security RAG", "Local research-note search", False)])
        y += 20
        stack([
            ("Research skills", "Evidence, review, reporting", False),
            ("Separate agents", "Review and provenance", False),
            ("Human reviewer", "Final decision", True),
        ])
        y += 30
        text(170, y, "The lab is private.", anchor="middle")
        h = y + 20

    bg = f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="#070d14" stroke="#16302a"/>'
    return f'''<svg class="lab-diagram lab-diagram-{suffix}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="lab-title-{suffix} lab-desc-{suffix}" font-family="ui-sans-serif,system-ui,sans-serif">
<title id="lab-title-{suffix}">Research lab architecture</title>
<desc id="lab-desc-{suffix}">Raw evidence is kept in read-only originals and analysed on a local workstation with two graphics cards. In the separate knowledge pipeline, Hermes ingests material into Bronze, agents propose notes in Silver, and a person approves or rejects notes before they can reach Gold. Review decisions go to an audit log. Separate research agents use written research workflows, and a person makes the final decision. Security retrieval runs locally.</desc>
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
    <p>I analyse sensitive evidence on my own machine. Raw captures never go to hosted models, and the original raw evidence stays frozen in read-only folders.</p>
  </div>
  <div class="prose">
    <p>The workstation is an X79 Linux machine I built myself. It has two 8 GB GPUs, an AMD RX 580 and an NVIDIA GTX 1070 Ti. I run llama.cpp over Vulkan and split the model across both cards.</p>
    <p>The main model is Qwen3-Coder-30B-A3B at Q4, with partial GPU offload and a 64k context. A separate model router runs on the CPU, and whisper and piper handle speech locally.</p>
  </div>
</div></section>

<section class="block" aria-labelledby="one-brain"><div class="wrap">
  <span class="idx">KNOWLEDGE PIPELINE</span>
  <h2 id="one-brain">One Brain</h2>
  <p class="lab-intro">One Brain is an Obsidian vault that I use as a wiki for language models. An agent, Hermes, feeds it through three tiers, and ingest runs on a 15-minute schedule.</p>
  <ol class="grid g3 lab-tiers">
    <li class="card"><div class="meta">BRONZE</div><h3>Raw ingest</h3><p>Incoming material enters the pipeline here.</p></li>
    <li class="card"><div class="meta">SILVER</div><h3>Proposed notes</h3><p>Notes proposed by the agent wait here for review.</p></li>
    <li class="card"><div class="meta">GOLD</div><h3>Approved notes</h3><p>The Gold folder is read-only to normal users.</p></li>
  </ol>
  <div class="callout lab-gate"><p>Nothing reaches Gold without a human approve-or-reject decision through a review script. Every decision is written to an append-only audit log.</p></div>
</div></section>

<section class="block alt" aria-labelledby="retrieval"><div class="wrap split">
  <div>
    <span class="idx">LOCAL RETRIEVAL</span>
    <h2 id="retrieval">Security RAG</h2>
  </div>
  <div class="prose">
    <p>I search my research notes with local retrieval. Embeddings come from nomic-embed-text, and the index is a Qdrant instance running on localhost. The public <a href="https://github.com/Josh-Shultis/security-rag-demo">security-rag-demo</a> repository is tested in CI on Windows and Ubuntu.</p>
  </div>
</div></section>

<section class="block" aria-labelledby="skills"><div class="wrap">
  <span class="idx">RESEARCH WORKFLOWS</span>
  <h2 id="skills">Reusable research skills</h2>
  <p class="lab-intro">I've written about 20 agent workflows that I reuse across investigations.</p>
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
    <p>I use separate agents for coordination, strict review, evidence recovery, and provenance. A human makes the final call.</p>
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
