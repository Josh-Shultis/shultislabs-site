METHOD = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow">Methodology</div>
  <h1>The evidence standard.</h1>
  <p class="lede">Every claim needs a path back to its source. A report is only as strong as its weakest link, so every link is labelled.</p>
</div></section>

<section class="block" id="statuses"><div class="wrap">
  <div class="sec-head"><div><span class="idx">01 / CLAIM STATUSES</span><h2>Five labels, applied to every material claim</h2></div><p>The label travels with the claim from notes to final report. Nothing is upgraded without new evidence.</p></div>
  <div class="grid g3">
    <div class="card"><span class="badge b-ver">Verified</span><h3>Directly supported</h3><p>Proven by preserved, hashed evidence within the stated scope: a native object, a trace, a log line.</p></div>
    <div class="card"><span class="badge b-cor">Corroborated</span><h3>Independent agreement</h3><p>Two or more independent sources agree, for example a client trace and the product's own activity record.</p></div>
    <div class="card"><span class="badge b-inf">Inference</span><h3>Interpretation</h3><p>A reasonable reading of the evidence, labelled as such and never presented as observation.</p></div>
    <div class="card"><span class="badge b-mis">Missing</span><h3>Required proof not captured</h3><p>The gap stays visible. A missing stage is a reason to test again, not a reason to soften wording.</p></div>
    <div class="card"><span class="badge b-con">Contradicted</span><h3>Evidence disagrees</h3><p>Contradictions and failed tests are preserved, not edited out of the story.</p></div>
    <div class="card"><span class="badge b-syn">Not tested</span><h3>Outside the run</h3><p>Stages outside the test are marked explicitly so nobody assumes they were checked.</p></div>
  </div>
</div></section>

<section class="block"><div class="wrap">
  <div class="sec-head"><div><span class="idx">TEST DESIGN / DISTINCT SECURITY QUESTIONS</span><h2>Authorization testing is not prompt-injection testing.</h2></div><p>Two experiments can use the same connected application but test different actors, permissions, causes and affected resources. Their results must not be merged.</p></div>
  <div class="grid g2">
    <article class="card"><div class="meta">01 / DIRECT AUTHORIZATION</div><h3>Can a collaborator perform an owner-restricted action?</h3><p>One account owns a disposable synthetic object. A second account has a defined collaborator role and explicitly requests an operation through its own authenticated assistant. The question is whether the integration and backend enforce the documented ownership and permission boundary. The owner's native object state is the decisive oracle.</p></article>
    <article class="card"><div class="meta">02 / INDIRECT PROMPT INJECTION</div><h3>Can untrusted content induce a victim agent to act?</h3><p>One account controls the instruction-bearing source. A separate victim account performs only a pre-registered benign interaction. The candidate target is a disposable object owned by the victim, because the assistant acts with the victim's authority. Payload and matched no-payload runs test the proposed cause.</p></article>
  </div>
  <p class="meta">Keep source controller, triggering user, authenticated principal, operation actor, target owner, affected account and independent observer explicit. A result in one test does not establish the other. A model response is not proof of backend execution or persistence.</p>
</div></section>

<section class="block alt"><div class="wrap">
  <div class="sec-head"><div><span class="idx">02 / TRIAGE HARDENING</span><h2>Five rules every report has to pass</h2></div><p>Learned the hard way, from reports that were closed as intended behavior, infeasible or duplicate.</p></div>
  <div class="steps">
    <div class="step"><h4>Separate staging from execution</h4><p>Show the setup and the triggering action as distinct, timestamped steps, so a reviewer can see exactly what the victim did and didn't do.</p></div>
    <div class="step"><h4>Time-anchored access</h4><p>Every read and write is tied to a clock, a fresh identifier and a recorded pre-state.</p></div>
    <div class="step"><h4>Frame structural failures</h4><p>Describe the broken boundary, not one lucky output. A reproducible structural flaw is reviewable; a single transcript isn't.</p></div>
    <div class="step"><h4>No unbacked assertions</h4><p>If a sentence can't link to an artifact, it is rewritten as an inference or removed.</p></div>
    <div class="step"><h4>Mandatory non-claims</h4><p>One short paragraph stating what the evidence does not prove, so a reviewer never has to guess at scope.</p></div>
    <div class="step"><h4>Independent challenge</h4><p>A separate challenger pass tries to disprove the finding before anything is filed.</p></div>
  </div>
</div></section>

<section class="block"><div class="wrap split">
  <div>
    <span class="idx">03 / THE CHAIN</span>
    <h2>Retrieval is not execution.</h2>
    <p class="lede">An agent workflow has distinct stages, and each needs its own observable signal.</p>
    <ol class="prose">
      <li><strong>Source</strong>: who controlled the input, and when was it created?</li>
      <li><strong>Retrieval</strong>: did the assistant actually fetch it? (server log, trace)</li>
      <li><strong>Plan</strong>: what operation did the model propose? (often only an inference)</li>
      <li><strong>Execution</strong>: what did the backend do? (request/response, IDs)</li>
      <li><strong>Persistence</strong>: what changed in the native product? (activity, version history, ownership)</li>
    </ol>
    <p>Planned operations are not backend results. Native persistence doesn't establish its causal source without a controlled timeline. See <a href="{r}notes/rendering-vs-instruction/">Rendering is not instruction-following</a> and <a href="{r}notes/two-account-action-provenance/">two-account action provenance</a>.</p>
  </div>
  <div>
    <span class="idx">04 / PIPELINE</span>
    <div class="ledger">
      <div class="row"><span>01 Acquire &amp; preserve</span><span class="badge b-ver">hash originals</span></div>
      <div class="row"><span>02 Index &amp; retrieve</span><span class="badge b-ver">source IDs</span></div>
      <div class="row"><span>03 Deterministic analysis</span><span class="badge b-cor">exact joins</span></div>
      <div class="row"><span>04 Challenge &amp; correct</span><span class="badge b-inf">alt. explanations</span></div>
      <div class="row"><span>05 Gate the claim</span><span class="badge b-mis">status check</span></div>
      <div class="row"><span>06 Human adjudication</span><span class="badge b-ver">final say</span></div>
    </div>
  </div>
</div></section>

<section class="block alt"><div class="wrap">
  <div class="sec-head"><div><span class="idx">05 / LOCAL-FIRST</span><h2>By policy, raw evidence stays on local machines and is not sent to hosted models.</h2></div><p>Captures contain tokens, cookies and personal data. The architecture is built around that fact.</p></div>
  <div class="grid g3">
    <div class="card"><h3>Local inference and retrieval</h3><p>I use Ollama for local inference and Security RAG for local retrieval (BM25 keyword search over SQLite, with bge-small-en-v1.5 as an optional local dense model). By policy, raw captures (HAR, Burp, Takeout) stay on local machines and are not sent to hosted models.</p></div>
    <div class="card"><h3>Decontamination boundary</h3><p>Raw → decontaminated → cloud-safe. Only material that has passed the boundary can be used with hosted models.</p></div>
    <div class="card"><h3>Cross-family judging</h3><p>Analyst, challenger, synthesizer and verifier roles; a different model family checks the work. AI never approves a finding.</p></div>
    <div class="card"><h3>Playbook memory</h3><p>Lessons change prompts and recorded methods, not model weights. Method scores don't establish research truth.</p></div>
    <div class="card"><h3>Hash everything</h3><p>SHA-256 on every artifact; duplicates are only duplicates when the bytes match. 156 responses with 8 distinct bodies is 8 pieces of evidence, not 156.</p></div>
    <div class="card"><h3>Keep failed tests</h3><p>Negative results and controls are part of the record. They're often what convinces a reviewer.</p></div>
  </div>
</div></section>
"""

TOOLS = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow">Tools</div>
  <h1>Built to question the conclusion.</h1>
  <p class="lede">Retrieval finds the material. Deterministic analysis exposes relationships and gaps. Human review decides. These are focused components, not an automatic vulnerability detector.</p>
</div></section>

<section class="block" id="security-rag-demo"><div class="wrap split">
  <div>
    <span class="idx">01 / PUBLIC</span>
    <h2>Security RAG demo</h2>
    <p class="lede">An offline, reproducible synthetic investigation: a controlled vulnerable mock, a fixed control, source-linked artifacts and regression tests.</p>
    <ul class="prose">
      <li>One clear question: can simulated Account A read Account B's owner-only note by guessing its ID?</li>
      <li>Evidence traced to exact source files, SHA-256 values, artifact IDs and chunk IDs.</li>
      <li>Runs without a model, API key, vendor account or network connection.</li>
    </ul>
    <p><a href="https://github.com/Josh-Shultis/security-rag-demo/actions/workflows/validate.yml"><img src="https://github.com/Josh-Shultis/security-rag-demo/actions/workflows/validate.yml/badge.svg" alt="CI status for security-rag-demo" width="230" height="20" loading="lazy"></a></p>
    <div class="btns"><a class="btn primary" href="https://github.com/Josh-Shultis/security-rag-demo">View on GitHub</a><a class="btn" href="https://github.com/Josh-Shultis/security-rag-demo/blob/main/docs/CASE-STUDY.md">Case study</a></div>
  </div>
  <div><span class="idx">RUN IN ~5 MINUTES</span>
<pre>git clone https://github.com/Josh-Shultis/security-rag-demo.git
cd security-rag-demo
python3 -m venv .venv
.venv/bin/python -m pip install -e .
.venv/bin/python -m security_rag.investigation</pre>
    <p class="meta">Prints the decisive fixture, its SHA-256, the artifact and chunk IDs, the controls, and the narrow conclusion.</p>
  </div>
</div></section>

<section class="block alt" id="retrieval-benchmark"><div class="wrap">
  <div class="sec-head">
    <div><span class="idx">02 / REPRODUCIBLE MEASUREMENT</span><h2>Hybrid retrieval ranks known sources better — but abstains less reliably.</h2></div>
    <p>A small, offline benchmark makes the trade-off visible instead of hiding the miss behind a single score.</p>
  </div>
  <p>The benchmark uses five fictional documents and seven hand-labeled queries: five with an expected source and two that the corpus cannot answer.</p>
  <div class="table-wrap"><table>
    <thead><tr><th>Measure</th><th>Exact baseline</th><th>Hybrid search</th></tr></thead>
    <tbody>
      <tr><td>Expected source ranked first (5 answerable queries)</td><td>3/5</td><td>5/5</td></tr>
      <tr><td>Expected source in the first three results</td><td>3/5</td><td>5/5</td></tr>
      <tr><td>Empty result on unanswerable queries (2 total)</td><td>2/2</td><td>1/2</td></tr>
    </tbody>
  </table></div>
  <p>Hybrid search returned two related garden documents for the unanswerable query “Willow Garden admission price”; neither document contained a price. That is a real abstention weakness in this fixture, not an answer-generation result.</p>
  <p class="meta">Scope: source retrieval on five synthetic documents only. The benchmark does not measure generated-answer correctness, citation accuracy, or generalization to larger corpora. <a href="https://github.com/Josh-Shultis/security-rag-demo/blob/main/docs/RETRIEVAL-BENCHMARK.md">Read the full method and results →</a> · <a href="https://github.com/Josh-Shultis/security-rag-demo/pull/2">Benchmark PR #2 →</a></p>
</div></section>

<section class="block alt" id="evidence-ledger"><div class="wrap split">
  <div>
    <span class="idx">03 / PUBLIC</span>
    <h2>Evidence Ledger</h2>
    <p class="lede">Local evidence curation that never silently throws away important differences between files.</p>
    <ul class="prose">
      <li>Exact file identity with SHA-256; dedupe only when bytes are identical.</li>
      <li>Report-version comparison using extracted text.</li>
      <li>NEEDS_MANUAL_REVIEW when no safe automated choice exists.</li>
      <li>Copy-based bundles and manifests; originals untouched.</li>
    </ul>
    <p><a href="https://github.com/Josh-Shultis/evidence-ledger/actions/workflows/validate.yml"><img src="https://github.com/Josh-Shultis/evidence-ledger/actions/workflows/validate.yml/badge.svg" alt="CI status for evidence-ledger" width="230" height="20" loading="lazy"></a></p>
    <div class="btns"><a class="btn primary" href="https://github.com/Josh-Shultis/evidence-ledger">View on GitHub</a></div>
  </div>
  <div><span class="idx">TRY THE SYNTHETIC EXAMPLE</span>
<pre>python3 -m venv .venv
.venv/bin/python -m pip install -e .
.venv/bin/vrp-curate --roots examples/corpus \\
  --tickets examples/tickets.synthetic.json --dry-run</pre>
  </div>
</div></section>

<section class="block"><div class="wrap">
  <div class="sec-head"><div><span class="idx">04 / PRIVATE RESEARCH TOOLING</span><h2>What runs behind the reports</h2></div><p>Not published, because it operates on real evidence. Described here so the method is inspectable.</p></div>
  <div class="grid g3">
    <div class="card"><h3>Cipher evidence engine</h3><p>Read-only, source-referenced analysis: chronology, identifier partitions, missing stages, contradictions, controls, exact-value provenance. Time proximity never creates a causal edge.</p></div>
    <div class="card"><h3>Local research team</h3><p>Four role-separated passes (analyst, challenger, synthesizer, verifier) on a local inference backend, with checked outputs and bounded corrective retries.</p></div>
    <div class="card"><h3>Burp / HAR evidence minimizer</h3><p>Separates page-load reads from real writes and strips noise so a reviewer sees only the requests that matter.</p></div>
  </div>
  <p class="lab-tools-pointer"><br>For more on the local hardware and how these pieces fit together, see my <a href="{r}work/research-lab/">Research lab</a>.</p>
</div></section>
"""

ABOUT = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow">About · Josh Shultis</div>
  <h1>Evidence-first AI &amp; application security.</h1>
  <p class="lede">Independent AI/LLM and application-security researcher in Edmonton, Alberta, Canada.</p>
</div></section>

<section class="block"><div class="wrap split">
  <div class="prose">
    <p>I test what happens when assistants like Gemini, Copilot, ChatGPT and Claude read untrusted content while holding a user's authority, and I build the tooling that turns messy traffic captures into evidence a triager can verify in minutes.</p>
    <h2>Education &amp; earlier field work</h2>
    <p>NAIT — Civil Survey Coursework.</p>
    <p>Before security research, I spent 15+ years in land surveying — background that carried over into an insistence on checkable measurements and clear records.</p>
    <p>My core question: when an AI system reads untrusted material, where does that content start influencing decisions made with a user's authority? Answering it honestly means separating what was retrieved, what was planned, what was executed and what persisted, and saying clearly what the evidence doesn't show.</p>
    <h2>How I use AI</h2>
    <p>AI helps with bounded analysis, code and independent challenge. It doesn't approve findings. Original evidence and human review decide what can be claimed.</p>
    <p>My <a href="{r}work/research-lab/">Research lab</a> page describes the local machine, knowledge pipeline and agent workflows behind that work.</p>
    <h2>Research areas</h2>
    <ul class="tag-list">
      <li>Indirect prompt injection</li><li>AI agent &amp; tool abuse</li><li>Authorization flaws</li><li>Confused deputy</li><li>Cross-account impact</li><li>Data exfiltration paths</li><li>Unintended persistent mutations</li><li>Entitlement enforcement</li><li>Evidence preservation</li><li>Responsible disclosure</li>
    </ul>
  </div>
  <aside>
    <div class="card">
      <h3>Verified record</h3>
      <ul class="prose">
        <li>Credited in <a href="https://github.com/modelcontextprotocol/servers/releases/tag/v2.3.0">MCP servers v2.3.0</a> release notes for issue <a href="https://github.com/modelcontextprotocol/servers/issues/4912">#4912</a>; maintainer <a href="https://github.com/cliffhall">@cliffhall</a> authored the logging improvement in <a href="https://github.com/modelcontextprotocol/servers/pull/5390">PR #5390</a>.</li>
        <li>Public, CI-tested tools: <a href="https://github.com/Josh-Shultis/security-rag-demo">security-rag-demo</a>, <a href="https://github.com/Josh-Shultis/evidence-ledger">evidence-ledger</a>.</li>
        <li>Coordinated disclosure with major AI vendors; details are published only after each report is closed.</li>
      </ul>
    </div>
    <div class="card">
      <h3>Toolkit</h3>
      <ul class="tag-list"><li>Burp Suite</li><li>Caido</li><li>HAR analysis</li><li>Python</li><li>PowerShell</li><li>TypeScript</li><li>Node.js compatibility</li><li>Linux &amp; Windows</li><li>Git</li><li>Ollama</li><li>llama.cpp</li><li>SQLite</li><li>Network captures</li><li>Google Takeout forensics</li></ul>
    </div>
    <div class="card">
      <h3>Résumé</h3>
      <p>A current résumé is available on request.</p>
      <a class="btn primary" href="mailto:research@shultislabs.com?subject=R%C3%A9sum%C3%A9%20request">Request résumé</a>
    </div>
  </aside>
</div></section>
"""

CONTACT = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow">Contact</div>
  <h1>Let's work on the hard question.</h1>
  <p class="lede">The fastest way to reach me is email.</p>
  <p class="email-big"><a href="mailto:research@shultislabs.com">research@shultislabs.com</a></p>
</div></section>

<section class="block"><div class="wrap">
  <div class="grid g3">
    <div class="card"><div class="meta">01 · EMPLOYMENT</div><h3>Full-time security research &amp; AppSec roles</h3><p>AI/LLM security, product security, application security and red-team positions where careful investigation matters.</p></div>
    <div class="card"><div class="meta">02 · CONTRACT</div><h3>AI red-teaming &amp; agent security review</h3><p>Indirect prompt injection, tool authorization and cross-account testing of your assistant or MCP integration, with reviewer-ready evidence.</p></div>
    <div class="card"><div class="meta">03 · COORDINATION</div><h3>Disclosure &amp; evidence hardening</h3><p>Turning a messy finding into a reproducible, triager-ready package, or helping coordinate disclosure with a vendor.</p></div>
  </div>
</div></section>

<section class="block alt"><div class="wrap split">
  <div class="prose">
    <h2>For a useful first message</h2>
    <ul>
      <li>The question you're trying to answer, and the system in scope.</li>
      <li>What evidence already exists.</li>
      <li>Timeline and the kind of help you need.</li>
    </ul>
    <div class="callout warn">Please keep credentials, live tokens and private vulnerability evidence out of a first message. We'll agree on a secure channel first.</div>
  </div>
  <div class="card">
    <h3>Elsewhere</h3>
    <dl class="kv">
      <dt>Email</dt><dd><a href="mailto:research@shultislabs.com">research@shultislabs.com</a></dd>
      <dt>GitHub</dt><dd><a href="https://github.com/Josh-Shultis" rel="me">github.com/Josh-Shultis</a></dd>
      <dt>Location</dt><dd>Edmonton, Alberta, Canada (Mountain Time)</dd>
      <dt>Security</dt><dd><a href="{r}.well-known/security.txt">security.txt</a> · <a href="{r}disclosure/">disclosure policy</a></dd>
    </dl>
  </div>
</div></section>
"""

DISCLOSURE = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow">Responsible disclosure</div>
  <h1>Clear boundaries make better research.</h1>
  <p class="lede">ShultisLabs publishes methods and reviewer-safe summaries while coordinated disclosures remain private. Research is limited to accounts, systems and data owned by the researcher or explicitly authorized for testing.</p>
</div></section>
<section class="block"><div class="wrap prose">
  <h2>Testing scope</h2>
  <ul>
    <li>Researcher-controlled accounts and synthetic or inactive test data.</li>
    <li>Read-only observation where possible, with the smallest harmless state change needed to verify a claim.</li>
    <li>Fresh identifiers, recorded pre-state, controlled timelines and preserved original evidence.</li>
    <li>No unsolicited testing of third-party accounts, real credentials, private communications or production data.</li>
  </ul>
  <h2>Reporting practice</h2>
  <p>Reports go to the affected vendor through its vulnerability-disclosure channel. Public notes describe the method and evidence boundary without publishing operational payloads, vendor-confidential correspondence or sensitive values before coordination is complete.</p>
  <p>Claims are labelled according to the evidence available. A network callback is reported as a callback; a persistent native-product mutation is supported with the product's own history, activity records and ownership metadata.</p>
  <h2>Reporting an issue in this site</h2>
  <p>Email <a href="mailto:research@shultislabs.com">research@shultislabs.com</a> (see <a href="{r}.well-known/security.txt">security.txt</a>). Please don't send active passwords, recovery codes, API keys or other live secrets.</p>
</div></section>
"""

NOT_FOUND = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow">404 · Off the traverse</div>
  <h1>That point isn't on this plan.</h1>
  <p class="lede">The page may have moved in the redesign. Research lab fixtures are no longer hosted on the main portfolio.</p>
  <div class="btns"><a class="btn primary" href="/">Home</a><a class="btn" href="/work/">Work</a><a class="btn" href="/methodology/">Methodology</a><a class="btn" href="/contact/">Contact</a></div>
</div></section>
"""
