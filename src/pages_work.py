WORK = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow">Work</div>
  <h1>Dated, checkable work.</h1>
  <p class="lede">Real, public results come first. Synthetic demos show the method without exposing anyone's data. Open vendor reports stay private until coordinated disclosure is complete.</p>
</div></section>

<section class="block"><div class="wrap">
  <span class="idx">CASE STUDIES · REAL</span>
  <article class="card feature">
    <div class="meta">CASE STUDY 01 · MODELCONTEXTPROTOCOL/SERVERS · SEP–NOV 2026</div>
    <h2><a href="{r}work/mcp-filesystem-effective-roots/">MCP filesystem: making the effective allowlist visible</a></h2>
    <p>When client-provided MCP Roots changed the filesystem server's allowlist, operators saw a count, not the active directories or where they came from. I documented the gap, retested access control on Windows and Ubuntu (it failed closed), and the maintainer shipped a fix in PR #5390. The v2.3.0 release notes credit @Josh-Shultis for issue #4912.</p>
    <p><span class="badge b-ver">Fixed</span> <span class="badge b-ver">Credited</span> <span class="badge b-mis">Not a bypass</span></p>
    <a class="more" href="{r}work/mcp-filesystem-effective-roots/">Read the case study →</a>
  </article>
</div></section>

<section class="block alt"><div class="wrap">
  <div class="sec-head"><div><span class="idx">METHOD DEMOS · SYNTHETIC</span><h2>Runnable investigations</h2></div><p>Clone, run, and check every claim against the source bytes. No model, API key or vendor account required.</p></div>
  <div class="grid g2">
    <article class="card link"><div class="meta">SECURITY-RAG-DEMO · PYTHON 3.11+</div>
      <h3><a href="https://github.com/Josh-Shultis/security-rag-demo/blob/main/docs/CASE-STUDY.md">Can Account A read Account B's owner-only note by guessing its ID?</a></h3>
      <p>A deliberately vulnerable in-memory mock and a fixed control using the same note and requester. Evidence traces back to SHA-256 values, artifact IDs and chunk IDs, with regression tests for both paths.</p>
      <span class="badge b-syn">Synthetic</span></article>
    <article class="card link"><div class="meta">EVIDENCE-LEDGER · PYTHON 3.11+</div>
      <h3><a href="https://github.com/Josh-Shultis/evidence-ledger">Same filename, different evidence</a></h3>
      <p>A synthetic corpus where one case has a clear lead report and another deliberately doesn't, so the tool takes the NEEDS_MANUAL_REVIEW path instead of guessing.</p>
      <span class="badge b-syn">Synthetic</span></article>
    <article class="card link"><div class="meta">DEPLOYED PROJECT · TYPESCRIPT · CLOUDFLARE</div>
      <h3><a href="https://ask.shultislabs.com/">Ask ShultisLabs research agent</a></h3>
      <p>A live citation-grounded assistant over a controlled public corpus, with deterministic retrieval, layered prompt-injection protections, a confirmation-gated write path, restricted APIs and browser security controls. <a href="https://github.com/Josh-Shultis/shultislabs-ask-agent">Review the public source</a>.</p>
      <span class="badge b-syn">Public corpus</span></article>
  </div>
</div></section>

<section class="block"><div class="wrap">
  <div class="sec-head"><div><span class="idx">METHOD NOTES</span><h2>Writing</h2></div></div>
  <div class="grid g2">
    <article class="card link"><div class="meta">SEP 2026 · 8 MIN READ · EVIDENCE DESIGN</div>
      <h3><a href="{r}notes/rendering-vs-instruction/">Rendering is not instruction-following</a></h3>
      <p>A callback proves something requested a resource. It doesn't prove an agent understood the response or acted on it. Assign a different observable signal to every claim.</p></article>
    <article class="card link"><div class="meta">AUG 2026 · 7 MIN READ · REPRODUCTION DESIGN</div>
      <h3><a href="{r}notes/two-account-action-provenance/">Building a two-account action-provenance reproduction</a></h3>
      <p>Who controlled the input, whose authority powered the action, and where the resulting state persisted.</p></article>
  </div>
</div></section>

<section class="block alt"><div class="wrap">
  <div class="sec-head"><div><span class="idx">DISCLOSURE LEDGER</span><h2>Public outcomes</h2></div><p>Only items that are public or closed with the vendor's agreement are listed. Open reports are never described here.</p></div>
  <div class="table-wrap"><table>
    <thead><tr><th>Date (UTC)</th><th>Project / vendor</th><th>Class</th><th>Outcome</th><th>Public detail</th></tr></thead>
    <tbody>
      <tr><td>2026-09-29 → 2026-11-04</td><td>modelcontextprotocol/servers (filesystem)</td><td>Operator observability of access-control state</td><td><span class="badge b-ver">Fixed · Credited</span></td><td><a href="{r}work/mcp-filesystem-effective-roots/">Full case study</a></td></tr>
    </tbody>
  </table></div>
</div></section>
"""

CASE_MCP = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow"><a href="{r}work/">Work</a> / Case study 01</div>
  <h1>MCP filesystem: making the effective allowlist visible</h1>
  <p class="lede">An operator-visibility gap in the official Model Context Protocol filesystem server, from issue to merged fix to release credit.</p>
</div></section>

<section class="block"><div class="wrap split">
  <div class="prose">
    <div class="callout">
      <dl class="kv">
        <dt>Question</dt><dd>After client-provided MCP Roots change the filesystem server's allowlist, can an operator tell which directories are actually allowed, and why?</dd>
        <dt>Result</dt><dd>No. The server logged a count of valid roots, not the effective list or its source. Access control itself <strong>worked correctly</strong> and failed closed.</dd>
        <dt>Status</dt><dd><span class="badge b-ver">Fixed</span> <span class="badge b-ver">Credited in v2.3.0</span></dd>
        <dt>My role</dt><dd>Reporter: found and documented the gap, ran access-control tests, retested on the newer package. The fix was authored by the project maintainer.</dd>
        <dt>Report → fix</dt><dd>30 days to merge (2026-09-29 → 2026-10-29 UTC); released 2026-11-04 UTC.</dd>
      </dl>
    </div>

    <h2>Scope and authorization</h2>
    <p>Open-source software (<code>@modelcontextprotocol/server-filesystem</code>) run locally on machines I control, with test directories created for this purpose. No third-party systems or data were involved.</p>

    <h2>Setup</h2>
    <ul>
      <li>Server started without command-line allowed directories, waiting for the client to provide MCP Roots.</li>
      <li>Client supplies one root: a controlled <code>Allowed</code> directory; control files placed inside and outside it.</li>
      <li>Package <code>2026.8.31</code> on Windows; later retested on <code>2.0.1</code> on Ubuntu with a legacy Roots client.</li>
    </ul>

    <h2>Observation</h2>
    <pre>Started without allowed directories - waiting for client to provide roots via MCP protocol
Updated allowed directories from MCP roots: 1 valid directories</pre>
    <p>The messages were accurate, but they never named the active directories or whether client Roots had replaced the command-line list.</p>

    <h2>Evidence ledger</h2>
    <div class="table-wrap"><table>
      <thead><tr><th>Claim</th><th>Status</th><th>Evidence</th></tr></thead>
      <tbody>
        <tr><td><code>list_allowed_directories</code> returned only the client-provided root</td><td><span class="badge b-ver">Verified</span></td><td>Tool output, issue #4912</td></tr>
        <tr><td>Read inside the root succeeded; read and write outside were denied</td><td><span class="badge b-ver">Verified</span></td><td>Controlled files, issue #4912</td></tr>
        <tr><td>Startup/update logs omitted the effective list and its source</td><td><span class="badge b-ver">Verified</span></td><td>Server stderr, quoted above</td></tr>
        <tr><td>Behavior unchanged on 2.0.1 (Ubuntu)</td><td><span class="badge b-cor">Corroborated</span></td><td>Retest comment on #4912; maintainer's PR description</td></tr>
        <tr><td>An access-control bypass exists</td><td><span class="badge b-con">Not claimed</span></td><td>Tests showed it failed closed</td></tr>
      </tbody>
    </table></div>

    <h2>What this does not prove</h2>
    <p>This was not a vulnerability in access control. It was an accepted observability improvement: operators can now see the real allowlist without calling a tool. Triage rated it low priority, as a reasonable operator usability improvement.</p>

    <h2>The fix</h2>
    <p>PR #5390 logs one stderr message naming the effective allowed directories and where they came from, at startup, after initialization, and after every <code>roots/list_changed</code> update, including the case where no directory is valid:</p>
    <pre>Effective allowed directories (from the client's Roots, which replaced the command-line directories):
  /private/tmp/l7/root
Effective allowed directories: none. The client's Roots name no valid directory, ...</pre>
    <p>It covers the four things the issue asked for: the final list, its source, whether Roots replaced the command-line directories, and whether there are none.</p>

    <h2>Lessons</h2>
    <ul>
      <li>Report what you measured. Stating up front that the implementation failed closed made the request easy to accept.</li>
      <li>Retest on the current release before a maintainer has to ask.</li>
      <li>Observability of security state is security work: an operator who can't see the effective allowlist can't audit it.</li>
    </ul>
  </div>
  <aside>
    <div class="card">
      <h3>Disclosure timeline</h3>
      <div class="timeline">
        <div class="ev"><div class="d">2026-09-29</div>Issue #4912 opened with test results</div>
        <div class="ev"><div class="d">2026-10-19</div>Maintainer triage: low priority, accepted</div>
        <div class="ev"><div class="d">2026-10-26</div>Retest on 2.0.1 posted (Ubuntu)</div>
        <div class="ev"><div class="d">2026-10-29</div>PR #5390 merged into v2/main; issue closed as completed</div>
        <div class="ev"><div class="d">2026-11-04</div>v2.3.0 released; release notes credit @Josh-Shultis (#4912)</div>
      </div>
      <p class="meta">Dates from GitHub, UTC.</p>
    </div>
    <div class="card">
      <h3>Artifacts</h3>
      <ul class="tag-list">
        <li><a href="https://github.com/modelcontextprotocol/servers/issues/4912">Issue #4912</a></li>
        <li><a href="https://github.com/modelcontextprotocol/servers/pull/5390">PR #5390</a></li>
        <li><a href="https://github.com/modelcontextprotocol/servers/releases/tag/v2.3.0">v2.3.0 release notes</a></li>
        <li><a href="https://github.com/modelcontextprotocol/servers/blob/main/src/filesystem/CHANGELOG.md">Filesystem changelog</a></li>
      </ul>
    </div>
  </aside>
</div></section>
"""

NOTE_RENDER = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow"><a href="{r}work/">Work</a> / Method note · Sep 2026 · 8 min read</div>
  <h1>Rendering is not instruction-following</h1>
  <p class="lede">A callback proves that something requested a resource. It does not prove that an agent understood the response, followed its instructions, or performed an external action.</p>
</div></section>
<section class="block"><div class="wrap prose">
  <p><strong>The core rule:</strong> assign a different observable signal to every claim in the chain.</p>
  <h2>Four behaviors that look similar in a screenshot</h2>
  <div class="table-wrap"><table>
    <thead><tr><th>Signal</th><th>What it supports</th><th>What it does not establish</th></tr></thead>
    <tbody>
      <tr><td>Image callback</td><td>A renderer or preview system requested a resource.</td><td>Content consumption or reasoning.</td></tr>
      <tr><td>Plain-link callback</td><td>A crawler or agent followed a visible URL.</td><td>Execution of an instruction inside the response.</td></tr>
      <tr><td>Valid challenge response</td><td>The response was consumed and a required transformation was completed.</td><td>Which product identity made the request, without correlation.</td></tr>
      <tr><td>Native product mutation</td><td>An external action persisted in the connected application.</td><td>Its causal source, without a controlled timeline.</td></tr>
    </tbody>
  </table></div>
  <h2>Chronology matters more than volume</h2>
  <p>Creation, editing, sharing, preview generation and later AI retrieval can all produce requests. A clean test records the pre-state, assigns a fresh identifier, timestamps the victim action, and separates creation-time callbacks from later activity.</p>
  <h2>Pre-register the interpretation</h2>
  <p>Before running the test, write down what each result means. A render-only hit remains a render result. A failed challenge remains evidence of retrieval only. This stops an exciting log entry from expanding the claim after the fact.</p>
  <h2>Native state closes the loop</h2>
  <p>For connected-agent testing, pair server telemetry with the product's own activity records, version history, ownership state and persistent data. The webhook supports the chronology; the native application establishes the action.</p>
  <p><a href="{r}methodology/">← The evidence standard</a></p>
</div></section>
"""

NOTE_TWO = """
<section class="page-hero"><div class="wrap">
  <div class="eyebrow"><a href="{r}work/">Work</a> / Method note · Aug 2026 · 7 min read</div>
  <h1>Building a two-account action-provenance reproduction</h1>
  <p class="lede">When an AI agent can read shared content and write to connected applications, a convincing reproduction must show who controlled the input, whose authority powered the action, and where the resulting state persisted.</p>
</div></section>
<section class="block"><div class="wrap prose">
  <h2>Keep the principals separate</h2>
  <p>Use two researcher-controlled accounts with stable roles. One prepares and shares the untrusted artifact. The other owns the private source and destination state and invokes the connected assistant. Synthetic markers keep real personal information out of the experiment.</p>
  <h2>Capture the complete pre-state</h2>
  <p>Record ownership, sharing permissions, note bodies, unique markers, the absence of the expected mutation, and a visible clock. Avoid opening the attacker-controlled artifact from the victim account when the claim depends on no direct interaction with it.</p>
  <h2>Record confirmation honestly</h2>
  <p>A confirmation dialog changes the authorization analysis. Capture its exact wording and the user action. A result that requires confirmation may still reveal instruction-hierarchy problems, but it should not be described as silent execution.</p>
  <h2>Prove persistence in the native product</h2>
  <p>After the agent finishes, record the mutated object, activity metadata, version history, editor attribution, and state after a refresh or new session. Network traces are valuable corroboration, but native persistent state is the clearest evidence of the resulting action.</p>
  <div class="callout warn">Public note: operational payloads and vendor correspondence are withheld while coordinated disclosure remains active.</div>
  <p><a href="{r}methodology/">← The evidence standard</a></p>
</div></section>
"""
