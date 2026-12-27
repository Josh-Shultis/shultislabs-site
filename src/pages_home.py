HOME = """
<section class="hero">
  <div class="wrap">
    <div>
      <div class="eyebrow">Independent AI security researcher · Edmonton, Canada</div>
      <h1>Proof of what <span class="hl">AI agents actually do.</span></h1>
      <p class="lede">I investigate how AI assistants process untrusted content, invoke connected tools and act with a user's permissions. I trace the chain from source and request through tool execution to native application state, using controlled tests and independent evidence.</p>
      <p class="lede">Fifteen years as a land surveyor taught me that a measurement nobody else can retrace isn't a measurement.</p>
      <div class="btns">
        <a class="btn primary" href="{r}work/mcp-filesystem-effective-roots/">Read the MCP case study →</a>
        <a class="btn" href="{r}work/agent-authorization/">Explore the authorization case</a>
        <a class="btn" href="{r}contact/">Hire me</a>
      </div>
    </div>
    <div class="reticle" aria-hidden="true">
      <span class="ring"></span>
      <img src="{r}assets/img/owl-head.webp" width="420" height="420" alt="">
      <span class="coord c1">CTRL PT · 53.5461° N</span>
      <span class="coord c2">113.4937° W · CLOSURE OK</span>
    </div>
  </div>
</section>

<div class="proof" aria-label="Selected proof of work">
  <div class="wrap">
    <a href="{r}work/mcp-filesystem-effective-roots/">
      <div class="k"><span class="badge b-ver">Upstream · Credited</span></div>
      <div class="v">MCP servers PR #5390 · v2.3.0 credit</div>
      <div class="s">Reported #4912; maintainer shipped the fix. 10/10 baseline checks passed.</div>
    </a>
    <a href="{r}work/agent-authorization/">
      <div class="k"><span class="badge b-syn">Case study · Synthetic</span></div>
      <div class="v">Agent-authorization reconstruction</div>
      <div class="s">8-stage ledger: causality not established</div>
    </a>
    <a href="{r}tools/#evidence-ledger">
      <div class="k"><span class="badge b-ver">Public repo · CI</span></div>
      <div class="v">evidence-ledger</div>
      <div class="s">SHA-256 evidence curation, manual-review states</div>
    </a>
    <a href="{r}tools/#security-rag-demo">
      <div class="k"><span class="badge b-ver">Public repo · CI</span></div>
      <div class="v">security-rag-demo</div>
      <div class="s">Offline investigation, fixed control, CI</div>
    </a>
    <a href="https://ask.shultislabs.com/">
      <div class="k"><span class="badge b-ver">Live · Cloudflare</span></div>
      <div class="v">Ask ShultisLabs agent</div>
      <div class="s">Citation-grounded answers from public research</div>
    </a>
  </div>
</div>

<section class="block">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="idx">01 / WHAT I TEST</span><h2>Where untrusted content meets a user's authority.</h2></div>
      <p>When an assistant reads a web page, a shared doc or an email while holding your permissions, who is really in control? I follow that boundary from retrieval to the change that persists.</p>
    </div>
    <div class="grid g3">
      <div class="card"><div class="meta">FOCUS 01</div><h3>Indirect prompt injection</h3><p>Instruction-bearing sources compared against matched, neutralized controls, with fresh canaries so every result can be attributed.</p></div>
      <div class="card"><div class="meta">FOCUS 02</div><h3>Agent tool authorization</h3><p>What the user asked, what the planner proposed, what the backend did and what persisted — kept separate, with principal, account and object identities preserved.</p></div>
      <div class="card"><div class="meta">FOCUS 03</div><h3>HTTP / API &amp; native state</h3><p>Burp and HAR traces correlated with stable IDs and the product's own activity records. A status code alone doesn't establish an operation.</p></div>
    </div>
  </div>
</section>

<section class="block alt">
  <div class="wrap split">
    <div>
      <span class="idx">02 / WHY SURVEYING</span>
      <h2>A survey that doesn't close doesn't get signed.</h2>
      <p class="lede">Surveyors work from control points, take redundant measurements, keep field notes that hold up in court, and hand in plans another professional can retrace years later. That's the discipline AI-agent security reporting is missing.</p>
      <a class="more" href="{r}about/">Read the story →</a>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Surveying practice</th><th>Security equivalent</th></tr></thead>
        <tbody>
          <tr><td>A traverse must close within tolerance</td><td>Every claim chain closes: source → retrieval → plan → execution → persistence</td></tr>
          <tr><td>Control points &amp; redundant measurements</td><td>Matched controls, fresh canaries, two-account setups</td></tr>
          <tr><td>Field notes as legal evidence</td><td>Hashed originals, timestamps, preserved failed tests</td></tr>
          <tr><td>Plans stamped only after independent check</td><td>Challenger and verifier passes; a human decides</td></tr>
          <tr><td>Retraceable by another surveyor</td><td>Reproducible by a triager without guessing</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="idx">03 / SELECTED WORK</span><h2>Real results first. Method demos second.</h2></div>
      <a class="more" href="{r}work/">All work →</a>
    </div>
    <div class="grid g3">
      <article class="card feature link">
        <div class="meta">CASE STUDY 01 · OPEN SOURCE · 2026</div>
        <h3><a href="{r}work/mcp-filesystem-effective-roots/">MCP filesystem: making the effective allowlist visible</a></h3>
        <p>An operator-visibility gap in the official MCP filesystem server, reported, retested, fixed by the maintainer in PR #5390 and credited in v2.3.0.</p>
        <span class="badge b-ver">Fixed · Credited</span>
      </article>
      <article class="card link">
        <div class="meta">TOOL · PUBLIC · PYTHON</div>
        <h3><a href="{r}tools/#security-rag-demo">Security RAG demo</a></h3>
        <p>A complete synthetic investigation: vulnerable path, fixed control, source-linked evidence with SHA-256, artifact and chunk IDs.</p>
        <span class="badge b-syn">Synthetic data</span>
      </article>
      <article class="card link">
        <div class="meta">TOOL · PUBLIC · PYTHON</div>
        <h3><a href="{r}tools/#evidence-ledger">Evidence Ledger</a></h3>
        <p>Curates report evidence by exact bytes, never by filename, and stops for manual review instead of inventing a choice.</p>
        <span class="badge b-syn">Synthetic data</span>
      </article>
      <article class="card link">
        <div class="meta">CASE STUDY 02 · METHOD DEMONSTRATION</div>
        <h3><a href="{r}work/agent-authorization/">Reconstructing an agentic AI authorization claim</a></h3>
        <p>The agent says the review completed and a nearby operation reports success. An interactive 8-stage ledger shows why that doesn't establish an unauthorized action.</p>
        <span class="badge b-syn">Synthetic data</span>
      </article>
      <article class="card link">
        <div class="meta">DEPLOYED PROJECT · TYPESCRIPT · CLOUDFLARE</div>
        <h3><a href="https://ask.shultislabs.com/">Ask ShultisLabs research agent</a></h3>
        <p>A live, citation-grounded assistant over a controlled public corpus, with deterministic retrieval, layered prompt-injection protections, a restricted write path and web-security controls.</p>
        <span class="badge b-syn">Public corpus</span>
      </article>
    </div>
  </div>
</section>

<section class="block alt">
  <div class="wrap split">
    <div>
      <span class="idx">04 / THE QUESTION</span>
      <h2>Did the agent act, or just say it did?</h2>
      <p class="lede">A model response is the start of a question, not the answer. Retrieval, planning, execution and persistence each need their own evidence, and every claim in a report carries its status.</p>
      <a class="btn" href="{r}methodology/">The evidence standard →</a>
    </div>
    <div class="ledger" aria-label="Example claim ledger">
      <div class="cap">CLAIM LEDGER · SYNTHETIC EXAMPLE</div>
      <div class="row"><span>Source retrieved by assistant</span><span class="badge b-ver">Verified</span></div>
      <div class="row"><span>Server log matches client trace</span><span class="badge b-cor">Corroborated</span></div>
      <div class="row"><span>Tool operation planned</span><span class="badge b-inf">Inference</span></div>
      <div class="row"><span>Native state changed</span><span class="badge b-mis">Missing</span></div>
      <div class="row"><span>"Note saved" claim in reply</span><span class="badge b-con">Contradicted</span></div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="cta-band">
      <div><h2>Need careful proof on an AI security question?</h2><p>Open to full-time security research &amp; AppSec roles, contract AI red-teaming, and disclosure coordination.</p></div>
      <div class="btns"><a class="btn primary" href="{r}contact/">Start a conversation →</a></div>
    </div>
  </div>
</section>
"""
