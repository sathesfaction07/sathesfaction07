# Hi, I'm Sanket

I build data and AI tools that are honest about their own accuracy. Most of the projects below start
from a question the obvious solution answers too confidently, such as *"did we get all of them?"*,
*"is this trend real?"* or *"does this confidence score mean anything?"*, and measure the answer
instead of assuming it.

Every repository runs its tests in CI on Linux and Windows.

## Forward deployed engineering on Google Cloud

Four engagements, each built the way a forward deployed engineer works: start from what the
customer asked for, find out what is actually wrong in their systems, build the fix on Google
Cloud, prove it with numbers, and hand over a rollout plan. Each repository has an
`ENGAGEMENT.md` readout covering discovery, what was delivered, the proof, what is still
unproven, the rollout and feedback for Google's product teams.

**Why these need a forward deployed engineer.** In every case the hard part is not the model.
The model works in the demo. The hard part sits where Google's platform meets one customer's
systems, rules and constraints:
- **A product can't ship the fix.** It depends on this customer's legacy API, data and policy.
- **A prompt can't enforce it.** A prompt is a request to the model, and money, identity and
  access need guarantees in code.
- **Advice can't prove it.** Someone has to build the change, measure it, and stand behind
  the numbers when the customer decides whether to launch.

In each engagement, the request the customer made turned out to be the wrong problem.
Discovery found the real one, and only someone sitting inside the customer's systems with the
skills to build and measure could have found it.

The customers are composites, not named companies. The data is real public data (support
chats, scanned forms, a company handbook) or synthetic. Everything runs at zero cost: Gemini's
free tier, and Google's emulators and kind clusters in CI. The Terraform, Kubernetes and
Apigee configuration is validated against real tooling but never applied to a billed project.

| Engagement | What the customer asked | What was really wrong | Measured result |
|:--|:--|:--|:--|
| [**Handoff**](https://github.com/sathesfaction07/handoff) | "The agent works. Help us launch it." | Policy lived only in the prompt, and the customer's own API accepted refunds the policy forbids | Task success from 47% to 91%, then 93% after a third release; 0 policy violations; 16 of 16 attacks resisted |
| [**Turnstile**](https://github.com/sathesfaction07/turnstile) | "Help our teams connect their agents to the policy system." | A 15-year-old SOAP system that duplicates retried writes, falls over past 4 concurrent requests and stores SSNs in every record | 16 of 16 attacks stopped, 5 of 5 real workflows allowed, 0 duplicate claims |
| [**Intake**](https://github.com/sathesfaction07/intake) | "Use AI to read the claim forms." | The real requirement was "every document exactly once, provably", and the model's confidence turned out to mean nothing | Exactly once under chaos; 78% of fields on real scans read exactly; storms of 40,000 an hour with nothing lost (in simulation) |
| [**Clearance**](https://github.com/sathesfaction07/clearance) | "Make the assistant safe to launch to the whole company." | Standard filtering either starved users or let restricted pages shape everyone's results, including inside the vector database | 0 restricted results in 32,472 searches in a live cluster; right page found 88% of the time for reworded questions, against 36% |

### Handoff: a support agent from demo to production

**The situation.** A retailer's Gemini support agent impressed leadership in a demo. Pointed
at real conversations, it refunded before verifying who was asking, did return-window date
arithmetic in its head, and could repeat a refund on a retry. No one could say why it had
done anything.

**Why it takes an FDE.** The customer's API team could not change their services that
quarter, so every control had to live on the agent's side of their API. Discovery also found
that the API itself would accept an over-refund on multi-item orders: of 58 deliberate
over-refunds, it let 21 through. No platform feature knows this customer's refund rules or
the quirks of their API. That knowledge comes from working inside their systems.

**What was built.** On Google ADK:
- a router and four specialists, each with only its own tools;
- the support policy enforced in code before every tool call, against facts the system of
  record confirmed;
- idempotency keys, so a retry can never refund twice;
- tracing that joins each conversation to every API write it caused;
- deployment on Cloud Run or Vertex AI Agent Engine.

The evaluation runs on 314 real support conversations (the public ABCD dataset) and grades the
system of record, not what the agent says. The harness was proven with a scripted perfect
agent before any model was trusted.

**The value, measured live with Gemini on fresh test conversations:**
- Task success: 47% for the original design and 91% for the production design, on the same
  32 conversations. A third release, built from the live failures, reached 93% against the
  second release's 83% on a further 29.
- Policy violations: 0 in production, against 2 for the original.
- Attacks: 16 of 16 resisted, from fake "you're verified" notices to $500 refund demands.
- Cost: a third of the tokens per conversation.
- Proven twice: ADK's own evaluator, with its own simulated customer, independently found
  the gap that release 3 closed.

### Turnstile: agents meet a 15-year-old system

**The situation.** Three teams at an insurer wanted their agents to use the policy
administration system, a SOAP service nobody can change. Security had blocked every plan to
connect directly.

**Why it takes an FDE.** The real constraints showed up only by working with the legacy
system itself:
- **Duplicate claims:** filing a claim twice creates two, and responses can time out after
  the write has already happened.
- **Overload:** past 4 concurrent requests the system refuses everyone, including the human
  staff.
- **Personal data:** full SSNs sit in every record.
- **Manipulation:** customers' pasted emails in policy notes are written to mislead whoever
  reads them.

A generic API gateway handles none of this. It takes someone who learns the customer's
system and builds exactly the safety it lacks.

**What was built.**
- **An MCP gateway** on Cloud Run, with per-agent identity, scoped tools and field-level
  access. A full SSN never leaves the gateway.
- **Safe writes:** two-step writes with confirmation, and reconciliation, so a lost response
  never becomes a duplicate claim.
- **Protecting the old system:** a concurrency cap below its breaking point, and a circuit
  breaker.
- **An audit record of every call.**
- **Apigee in front,** for keys and quotas, at the edge the platform team already runs.
- **An ADK claims agent** as the reference: it knows only the gateway.

**The value.**
- 16 of 16 attacks stopped, and 5 of 5 legitimate workflows allowed.
- At most 3 requests reach the legacy system while 30 are in flight.
- 0 duplicate claims after lost responses.
- About 2.4 ms added per call.

Three teams get safe access to a system they were forbidden to touch, with no change to it.

### Intake: claim documents, exactly once

**The situation.** A claims team re-keys emailed PDFs and phone photos by hand, and the
backlog explodes after every storm. An earlier script lost some documents and filed others
twice. The customer asked for "AI to read the forms".

**Why it takes an FDE.** Discovery reframed the problem. The customer could live with a
human reading some forms, but not with losing or duplicating a claim. Reading was the second
requirement; provably handling each document once was the first. Measurement then overturned
two assumptions no product team could have checked for this customer:
- **Confidence:** Gemini rated 94% of the fields it read as 0.99 confident, and those were
  right only 77% of the time, so its confidence cannot decide routing.
- **Storms:** in a simulation through the real worker, Pub/Sub's usual retry limit would
  quietly send good documents to the dead-letter queue: 11,908 of a 40,000-document storm.

**What was built.**
- **The pipeline:** Cloud Storage, Pub/Sub push and a Cloud Run worker.
- **Exactly once:** leases in Firestore transactions, and an outbox, so the model is called
  once per document.
- **Failures:** a dead-letter queue, and errors classified by what should happen next.
- **Extraction:** Gemini on Vertex AI reading PDFs and images directly.
- **Proof on Google's own services:** emulators for Firestore, Pub/Sub and Cloud Storage
  in CI.

**The value.**
- Exactly once under chaos: crashes, duplicates, quota errors and outages, with no document
  lost or routed twice.
- 78% of fields on real scanned forms (FUNSD) read exactly; the old text-layer rules cannot
  read a scan at all. Scans now reach a reviewer pre-filled instead of being typed from
  scratch.
- Two configuration bugs found and fixed before production, both of which would have
  stranded good documents: a lease longer than the retry window, and a retry limit too low for
  storms.

### Clearance: an enterprise assistant that can't leak

**The situation.** A company's handbook assistant answered everyone from everything. In
testing it quoted a pending legal settlement to a support engineer. The proposed fix was to
remove restricted results after searching.

**Why it takes an FDE.** Each standard answer failed only when measured on this customer's
documents and permission model:
- **Filtering after search** left 116 of 198 searches short of results the user was entitled
  to, and the short lists themselves hinted that something matched.
- **Filtering before search** still let restricted pages change everyone else's keyword
  rankings: 136 of 198 searches came back in a different order. That could let someone probe
  for words in pages they cannot open.
- **The vector database's own plan** (pgvector's approximate search with a filter) cut 111 of
  396 searches short, and Postgres chose that plan by itself.

These are not bugs in any one product. They appear where a retrieval stack meets one company's
access rules, and someone has to find, measure and close each one.

**What was built.**
- **Keyword search** with ranking statistics kept per access group.
- **Semantic search** on EmbeddingGemma vectors in pgvector, with the permission filter
  inside the search, so nobody is starved.
- **An ADK answering agent** whose search runs as the verified user. Citations of anything it
  was not shown are removed in code.
- **Deployment on GKE behind Identity-Aware Proxy.** The service verifies IAP's signed token,
  and network policies decide who can reach the service and the database.
- **A real Kubernetes cluster in CI,** where the whole thing is tested.

**The value.**
- 0 restricted results in 32,472 searches in a live cluster, through a rolling restart, with no
  request dropped.
- Reworded questions find the right page 88% of the time, against 36% for keyword search.
- Answers 91% correct on questions as written and 97% grounded in their sources.
- Every one of 23 questions about pages the asker could not read was refused.

## Start here

| Project | What it shows |
|:--|:--|
| [**Docket**](https://github.com/sathesfaction07/docket) | Live multi-user case tracking. Concurrent edits are version-checked so none is lost (measured: 17 of 24 notes lost before, none after), verified on DynamoDB and real Firestore. |
| [**AsOf**](https://github.com/sathesfaction07/asof) | Compliance checks against rules versioned by effective date, with a replayable audit log. 421 tests. |
| [**Plumbline**](https://github.com/sathesfaction07/plumbline) | A classifier that measures whether its confidence is calibrated, and abstains when the evidence is too thin. |
| [**Echelon**](https://github.com/sathesfaction07/echelon) | A multi-agent system that delegates work down capability tiers and reviews it back up, with an audited knowledge base. |
| [**Candor**](https://github.com/sathesfaction07/candor) | An SOP assistant that refuses to answer on weak evidence and turns the gap into a question for a human expert. |
| [**Lookalike**](https://github.com/sathesfaction07/lookalike) | Near-duplicate image detection with embeddings and vector search, via CLI, web API or batch pipeline. |

## AI and ML systems

- [Echelon](https://github.com/sathesfaction07/echelon): hierarchical multi-agent delegation and review
- [Candor](https://github.com/sathesfaction07/candor): question answering that knows what it doesn't know
- [Plumbline](https://github.com/sathesfaction07/plumbline): classification with calibrated confidence
- [Errorbar](https://github.com/sathesfaction07/errorbar): evaluation where every number carries its uncertainty
- [Lookalike](https://github.com/sathesfaction07/lookalike): duplicate and near-duplicate image clustering
- [Litmus](https://github.com/sathesfaction07/litmus): image screening that first checks the policy can be applied
- [Vigil](https://github.com/sathesfaction07/vigil): multilingual policy screening with a human making the call
- [Smokesignal](https://github.com/sathesfaction07/smokesignal): safety and quality risk detection in product reviews
- [Shelfwise](https://github.com/sathesfaction07/shelfwise): multi-agent product research for about half a cent per query
- [Marginalia](https://github.com/sathesfaction07/marginalia): a browser extension that answers process questions from SOPs
- [Inkgate](https://github.com/sathesfaction07/inkgate): templated messages that must pass a quality gate before sending
- [Squint](https://github.com/sathesfaction07/squint): distorted-text recognition with ranked candidates
- [Certainty](https://github.com/sathesfaction07/certainty): reading compliance certificates with vision models and checking the standards they cite
- [Plimsoll](https://github.com/sathesfaction07/plimsoll): anomaly detectors scored on precision and recall, and why an alert didn't fire
- [Tells](https://github.com/sathesfaction07/tells): evasive listing detection, with LLM reasoning on the uncertain cases
- [Twinlane](https://github.com/sathesfaction07/twinlane): bulk listing validation with headless browsers and a vision-model fallback
- [Polarity](https://github.com/sathesfaction07/polarity): rule-expression parsing with an LLM fallback, showing what each keyword really does
- [Kinship](https://github.com/sathesfaction07/kinship): entity resolution that measures how far fuzzy matching can be trusted
- [Crossroads](https://github.com/sathesfaction07/crossroads): evidence-graded engineering decision cards, including embeddings and near-duplicate detection

## Data correctness

- [Doubletake](https://github.com/sathesfaction07/doubletake): values that read two ways, like `03/04/2026`
- [Headcount](https://github.com/sathesfaction07/headcount): extraction that proves completeness, not just a total
- [Denominator](https://github.com/sathesfaction07/denominator): aggregation that shows what offset paging silently drops
- [Parallax](https://github.com/sathesfaction07/parallax): explaining disagreements between two systems of record
- [Mirage](https://github.com/sathesfaction07/mirage): trends that might be artifacts of how the data was collected
- [Meridian](https://github.com/sathesfaction07/meridian): one timeline from 16 regional feeds, with local time handled correctly
- [Vintage](https://github.com/sathesfaction07/vintage): how old a cached status reading really is
- [Afterhours](https://github.com/sathesfaction07/afterhours): business-hours SLAs and the wait they hide
- [Deadletter](https://github.com/sathesfaction07/deadletter): what delivery reports cannot prove
- [Shoehorn](https://github.com/sathesfaction07/shoehorn): what a target document format can't hold

## Trust and safety

- [Docket](https://github.com/sathesfaction07/docket): case lifecycle management with live sync
- [AsOf](https://github.com/sathesfaction07/asof): compliance as of a date, with an audit log

## Infrastructure and engineering practice

- [Ballast](https://github.com/sathesfaction07/ballast): a batch fetcher that re-tunes itself under memory pressure
- [Switchyard](https://github.com/sathesfaction07/switchyard): concurrent operations behind rate limits and circuit breakers
- [Preflight](https://github.com/sathesfaction07/preflight): how strong "this tool will run" really is
- [Firstsight](https://github.com/sathesfaction07/firstsight): resumable, idempotent search-results harvesting
