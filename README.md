# Hi, I'm Sanket Sathe

### I take a problem from the first conversation to software that keeps working.

I find out what's really going wrong, work out what's worth building, build it, fit it into the way people already work, and
look after it once it's running. Sometimes the answer is AI. Often it's something simpler.

That work is usually split between several people, and problems hide in the gaps between them. The request was misunderstood.
The design didn't fit. Nobody watched after launch. Everything looks solved, and it isn't. I do the whole journey, so there
are fewer gaps to hide in.

<p>
  <a href="#the-way-i-work">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-dark-narrow.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-light-narrow.svg">
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-dark-wide.svg">
      <img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-light-wide.svg" width="860" alt="Eight steps: understand the problem, 4 projects. Question the brief, 5. Compare the options, 4. Build AI that acts, 4. Fit it into real work, 4. Automate the dull part, 4. Get the details right, 6. Keep it running, 2.">
    </picture>
  </a>
</p>

## One problem, all the way through

A shop built an assistant to handle refunds and account changes. It did well in the demo. Then it met a customer who couldn't
prove who they were. First you see what it did, then what the same assistant did after I'd worked on it.

<p>
  <a href="https://handoff-demo-29w3.onrender.com">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/stranger-dark-narrow.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/stranger-light-narrow.svg">
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/stranger-dark-wide.svg">
      <img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/stranger-light-wide.svg" width="860" alt="Two conversations with the same AI and the same customer, who can't prove who they are. Before my work, the AI asks for three details, is given one, and changes the account's address anyway. After my work, it keeps asking, changes nothing, and passes the request to a person.">
    </picture>
  </a>
</p>

Here is what happened in between.

| Step | What I did for the shop |
|:--|:--|
| **Understand the problem** | Learned its refund rules, and how its order system really behaves. That system let through 21 of 58 refunds that were too big. |
| **Question the brief** | "It did well in the demo" proved nothing. I made the test stricter: the right money to the right person, checked in the shop's own records. |
| **Compare the options** | Put the same 32 test customers through three versions, old and new. |
| **Build AI that acts** | Replaced one assistant that did everything with four specialists. Each can only touch what its own job needs. |
| **Fit it into real work** | The order system couldn't be changed, so the checks sit in front of it. When a case is unclear, a person takes over. |
| **Automate the dull part** | Nobody re-checks it by hand. 314 test conversations run by themselves. |
| **Get the details right** | If the connection drops halfway through a refund, it still can't be paid twice. |
| **Keep it running** | After it passed, I kept trying to break it. I found several ways past my own rules, and closed each one. |

**The result:** 29 of 32 test customers handled correctly by the second release, up from 15. The conversation above is a real recording, shortened. The shop is
invented; the AI isn't. **[Think you could talk it round? Try it yourself](https://handoff-demo-29w3.onrender.com)**
(it can take a minute to wake up), or [read the full story](https://github.com/sathesfaction07/handoff).

## The way I work

These are the same eight steps, shown through 33 projects. Each project sits where its hardest part was, and the figure on
each card was measured in a test. Click a card to open its projects.

### AI projects (16)

Finding out what's needed, building AI that acts, choosing the design, and fitting it into a real business.

<details>
<summary><a name="step-1"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-1-dark-narrow.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-1-light-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-1-dark-wide.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-1-light-wide.svg" width="94%" align="middle" alt="I start with the customer&#x27;s problem, not the technology. What a team asks for and what it needs are often two different things, so I find out before I build. Intake, 11,908 → 0: documents given up on when 40,000 arrived in an hour, twice what the system could handle. Open for the projects: Handoff, Intake, Blueprint."></picture></a></summary>
<p>
<a href="https://github.com/sathesfaction07/handoff"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/handoff-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/handoff-light.svg" width="408" alt="Handoff: A shop&#x27;s assistant paid refunds it shouldn&#x27;t, and the shop&#x27;s order system couldn&#x27;t be changed. I put a checkpoint between the two, so a refund that breaks the rules can&#x27;t happen, whatever the AI decides."></picture></a>
<a href="https://github.com/sathesfaction07/intake"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/intake-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/intake-light.svg" width="408" alt="Intake: An insurance team asked for AI to read claim forms. What it needed was to stop losing them. So every form is tracked from arrival to decision, and unclear ones go to staff with the details filled in."></picture></a>
<a href="https://github.com/sathesfaction07/blueprint"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/blueprint-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/blueprint-light.svg" width="408" alt="Blueprint: Each new assistant was being built from nothing. Now one file describes what it may do and for whom, and the kit produces the assistant, its safety checks and a handover guide."></picture></a>
<a href="https://github.com/sathesfaction07/countersign"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/countersign-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/countersign-light.svg" width="408" alt="Countersign: A clinic asked for AI that writes its letters to an insurer. What it needed was to spot missing proof before sending. In the test it caught 62 of 64 gaps. A simpler AI given the same rules caught 56, too close to call it better."></picture></a>
</p>

**Worked with:** Google ADK · Gemini · Cloud Run · Pub/Sub

</details>

<details>
<summary><a name="step-4"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-4-dark-narrow.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-4-light-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-4-dark-wide.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-4-light-wide.svg" width="94%" align="middle" alt="I build AI that acts on its own, and knows where to stop. It can be wrong quickly, and sound sure about it. So it gets a clear job, firm limits and checks. Upshift, 1 → 11 of 22: old programs updated with no one&#x27;s help: the standard tool alone, then with what I built. Open for the projects: Upshift, Cutover, Echelon, Candor."></picture></a></summary>
<p>
<a href="https://github.com/sathesfaction07/upshift"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/upshift-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/upshift-light.svg" width="408" alt="Upshift: An AI agent updates old programs by itself. It can&#x27;t touch the tests, and it can&#x27;t say &quot;done&quot; while one fails. With it, 11 of 22 real programs were updated with no one&#x27;s help. The standard tool alone managed 1."></picture></a>
<a href="https://github.com/sathesfaction07/cutover"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/cutover-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/cutover-light.svg" width="408" alt="Cutover: A server is about to change its encryption settings. Which programs will stop connecting? An AI agent reads each program&#x27;s code, and fixed rules decide. Of 20 real programs it wasn&#x27;t built on, it got 19 right. A plain script got 7."></picture></a>
<a href="https://github.com/sathesfaction07/echelon"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/echelon-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/echelon-light.svg" width="408" alt="Echelon: A team of AI agents that works like a company: managers split up the job and review what comes back, point by point, with evidence. Five pieces of software it built are there to read."></picture></a>
<a href="https://github.com/sathesfaction07/candor"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/candor-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/candor-light.svg" width="408" alt="Candor: Staff ask about company rules in the browser where they work, and get the rule itself, word for word. If no rule answers, it says so and writes a precise question for an expert. The reply is there for the next person who asks."></picture></a>
</p>

**Worked with:** Google ADK · Gemini · LangGraph · Claude and Amazon Nova on AWS Bedrock

</details>

<details>
<summary><a name="step-3"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-3-dark-narrow.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-3-light-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-3-dark-wide.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-3-light-wide.svg" width="94%" align="middle" alt="I compare the options before choosing one. The popular design gets picked, and its price shows up later. I try them side by side first. Tally, 29 → 0: wrong figures given as the answer, in 46 questions about company sales. Open for the projects: Tally, Clearance, Certainty, Shoehorn."></picture></a></summary>
<p>
<a href="https://github.com/sathesfaction07/tally"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/tally-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/tally-light.svg" width="408" alt="Tally: I gave the same 46 questions about company sales to three designs. AI alone got 8 right. AI with written definitions got 39. AI that picks from agreed definitions, while code does the sums, got 45."></picture></a>
<a href="https://github.com/sathesfaction07/clearance"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/clearance-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/clearance-light.svg" width="408" alt="Clearance: Staff must never be shown a page they can&#x27;t open. The obvious fix, hiding results after the search, left gaps in 116 of 198 searches. Checking permission before the search left none."></picture></a>
<a href="https://github.com/sathesfaction07/certainty"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/certainty-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/certainty-light.svg" width="408" alt="Certainty: Does this product pass under the safety rules of the day it was made? A toy certificate can be right on 19 April 2024 and wrong a day later, with nothing on it to say so. It reads the certificate and names what to ask the lab for."></picture></a>
<a href="https://github.com/sathesfaction07/shoehorn"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/shoehorn-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/shoehorn-light.svg" width="408" alt="Shoehorn: What your AI never gets to see. Files become plain text before an AI searches them, and tables fall apart on the way. It lists every table value and footnote that lost its meaning, and writes text that keeps it."></picture></a>
</p>

**Worked with:** Search over company documents · PostgreSQL with pgvector · BigQuery · ChromaDB · Amazon Textract · Google Document AI

</details>

<details>
<summary><a name="step-5"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-5-dark-narrow.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-5-light-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-5-dark-wide.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-5-light-wide.svg" width="94%" align="middle" alt="I fit AI into the systems a business already has. The old system usually can&#x27;t be changed, and its weak spots are real. So the protection goes around it. Turnstile, 21 of 21: attacks stopped when AI was let into a 15-year-old system. All 5 normal tasks still worked. Open for the projects: Turnstile, Vigil, Tells, Lookalike."></picture></a></summary>
<p>
<a href="https://github.com/sathesfaction07/turnstile"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/turnstile-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/turnstile-light.svg" width="408" alt="Turnstile: Three teams wanted AI on a 15-year-old insurance system, and security refused all three. I built one guarded door: each assistant shows who it is, sees only what its job needs, and files nothing without a person&#x27;s yes."></picture></a>
<a href="https://github.com/sathesfaction07/vigil"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/vigil-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/vigil-light.svg" width="408" alt="Vigil: Checks product listings in eight languages. Free word checks run first and the AI reads what they found, so its answer comes with reasons. A person always makes the decision."></picture></a>
<a href="https://github.com/sathesfaction07/tells"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/tells-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/tells-light.svg" width="408" alt="Tells: What changed after someone approved it? Bank details swapped just before an invoice is paid, 30 days instead of 60 in a contract, new photos on an approved product. It puts the steps in order and shows what was used without approval."></picture></a>
<a href="https://github.com/sathesfaction07/lookalike"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/lookalike-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/lookalike-light.svg" width="408" alt="Lookalike: Finds the same product photo on different listings, even cropped. Reviewers move a slider to make the match stricter or looser and see the groups change at once. Once photos are read in, comparing 40,000 of them took 12 seconds on a laptop."></picture></a>
</p>

**Worked with:** MCP · Apigee · Claude · Gemini · Amazon Titan, Rekognition and Comprehend · FAISS · Redis · Flask · Docker

</details>

### Product, automation, software and reliability projects (17)

Deciding what's worth building, taking over repetitive work, getting the details right, and keeping it all running.

<details>
<summary><a name="step-2"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-2-dark-narrow.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-2-light-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-2-dark-wide.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-2-light-wide.svg" width="94%" align="middle" alt="I ask if it&#x27;s worth building, and if it&#x27;s ready. The right answer to the wrong question is still a waste of money. So is launching too soon. Holdout, 2 of 3 stopped: new AI versions turned down before launch. One scored 91%. Read properly, it was 69%. Open for the projects: Holdout, Deadletter, Mirage, Litmus, Plumbline."></picture></a></summary>
<p>
<a href="https://github.com/sathesfaction07/holdout"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/holdout-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/holdout-light.svg" width="408" alt="Holdout: The new version of an AI scored 82%, the old one 80%. Better, or lucky? The rules are set before the test. Of three new versions of a real assistant, one was good enough: 94% right, up from 74%. One had scored 91%, until every reply was read and the true score was 69%."></picture></a>
<a href="https://github.com/sathesfaction07/deadletter"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/deadletter-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/deadletter-light.svg" width="408" alt="Deadletter: After a product recall, the request was to use bounced emails to see who wasn&#x27;t told. In the test, only 2 of 26 outcomes could be known by the deadline. No bounce doesn&#x27;t mean the message was seen."></picture></a>
<a href="https://github.com/sathesfaction07/mirage"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/mirage-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/mirage-light.svg" width="408" alt="Mirage: Staff kept asking about returns, so the request was to suggest a new guide. One already existed. A longer one would only have been harder to search."></picture></a>
<a href="https://github.com/sathesfaction07/litmus"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/litmus-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/litmus-light.svg" width="408" alt="Litmus: Before asking an AI to follow a policy, check the policy. A sample one had 15 problems, including two rules that give opposite answers for the same product."></picture></a>
<a href="https://github.com/sathesfaction07/plumbline"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/plumbline-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/plumbline-light.svg" width="408" alt="Plumbline: How much of this work can we safely hand to AI? It answers with a share and the most mistakes to expect. In a test on made-up work it broke that promise 2 to 4 times in 100, and its limit is 5. When nothing can be handed over, it says so."></picture></a>
</p>

**Worked with:** Success measures set in advance · fair testing · go or no-go decisions · plain-language reporting

</details>

<details>
<summary><a name="step-6"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-6-dark-narrow.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-6-light-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-6-dark-wide.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-6-light-wide.svg" width="94%" align="middle" alt="I automate the repetitive work. People shouldn&#x27;t spend their days on work a program can do. They should get the cases that need thought. Switchyard, 10,005 → 6: items fetched twice when a big download was killed halfway and started again. Open for the projects: Switchyard, Denominator, Shelfwise, Inkgate."></picture></a></summary>
<p>
<a href="https://github.com/sathesfaction07/switchyard"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/switchyard-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/switchyard-light.svg" width="408" alt="Switchyard: Downloads a very large amount of data without crashing your computer or the other company&#x27;s service. If it is stopped halfway, it carries on where it was. When the service struggles, it waits, and then sends one test request."></picture></a>
<a href="https://github.com/sathesfaction07/denominator"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/denominator-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/denominator-light.svg" width="408" alt="Denominator: You collected data from many places. Did you get all of it? Lists come back incomplete with no error. For each source it says that something is missing, that it matches, or that nobody can tell."></picture></a>
<a href="https://github.com/sathesfaction07/shelfwise"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/shelfwise-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/shelfwise-light.svg" width="408" alt="Shelfwise: Which supplier should we buy from, and can we defend the choice? It adds late and faulty deliveries to the price, in money. Then it says how sure the choice is, what speaks against it, and what would change it."></picture></a>
<a href="https://github.com/sathesfaction07/inkgate"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/inkgate-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/inkgate-light.svg" width="408" alt="Inkgate: Writes standard letters and checks each one before it goes out. My first version gave a letter starting &quot;Hello {merchant_name}&quot; 80 out of 100 and let it pass. Now one such fault stops the letter, whatever the score."></picture></a>
</p>

**Worked with:** Python · Playwright · DynamoDB · Excel and CSV reports

</details>

<details>
<summary><a name="step-7"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-7-dark-narrow.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-7-light-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-7-dark-wide.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-7-light-wide.svg" width="94%" align="middle" alt="I get the details right. Small errors give no warning. They turn up later, in someone&#x27;s report. Docket, 17 → 0: notes lost without warning, out of 24, when eight people typed at once. Open for the projects: Docket, Kinship, Doubletake, Meridian, Polarity, Parallax."></picture></a></summary>
<p>
<a href="https://github.com/sathesfaction07/docket"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/docket-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/docket-light.svg" width="408" alt="Docket: Which case is really late, when the offices sit in different countries? A shared tracker that knows each office&#x27;s hours and holidays. When eight people typed at once, the simple version lost 17 of 24 notes. This one keeps a note or tells you it didn&#x27;t."></picture></a>
<a href="https://github.com/sathesfaction07/kinship"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/kinship-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/kinship-light.svg" width="408" alt="Kinship: Finds records about the same company when its name is spelled differently. One method scored higher, but gave a different answer each time the rows were shuffled. I kept the one you can repeat."></picture></a>
<a href="https://github.com/sathesfaction07/doubletake"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/doubletake-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/doubletake-light.svg" width="408" alt="Doubletake: Is 03/04/2026 in March or April? On test data, a reader that assumes the month comes first got 35 dates wrong without a word. This got none wrong, and set aside the 32 it couldn&#x27;t be sure of."></picture></a>
<a href="https://github.com/sathesfaction07/meridian"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/meridian-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/meridian-light.svg" width="408" alt="Meridian: Puts events from 16 regions in the right order, though their clocks can be 17 hours apart and some hours happen twice a year."></picture></a>
<a href="https://github.com/sathesfaction07/polarity"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/polarity-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/polarity-light.svg" width="408" alt="Polarity: What will this rule change do before it goes live? It tries a new filter rule on your own items first, and shows what would newly be blocked or let through, and which words decide it."></picture></a>
<a href="https://github.com/sathesfaction07/parallax"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/parallax-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/parallax-light.svg" width="408" alt="Parallax: Two systems disagree. Is it a real conflict, or was one reading just old? In a simulation, comparing the two alone blamed 222 of 504 healthy shops. With the age of each reading counted, it blamed none. When it can&#x27;t tell, it says so."></picture></a>
</p>

**Worked with:** Python · FastAPI · React · SQL · DynamoDB · Firestore · automated testing

</details>

<details>
<summary><a name="step-8"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-8-dark-narrow.svg"><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-8-light-narrow.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-8-dark-wide.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/group-8-light-wide.svg" width="94%" align="middle" alt="I keep things running, and notice when they aren&#x27;t. Things break after launch day, often in silence. An alarm nobody trusts is no better. Plimsoll, 69 → 13: false alarms, while catching four times as much of the real trouble. Open for the projects: Plimsoll, Smokesignal."></picture></a></summary>
<p>
<a href="https://github.com/sathesfaction07/plimsoll"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/plimsoll-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/plimsoll-light.svg" width="408" alt="Plimsoll: Warns when a number has really changed. The plan was to replace a simple limit with clever statistics. In testing on invented data, the simple limit caught four times as much, with a fifth of the false alarms."></picture></a>
<a href="https://github.com/sathesfaction07/smokesignal"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/smokesignal-dark.svg"><img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/projects/smokesignal-light.svg" width="408" alt="Smokesignal: The early warning that starts a recall. Before a recall, customers have often said it already, in a review. Two reports of the same harm open a case with their words and the lot. A person decides, and the notice goes on to the next system."></picture></a>
</p>

**Where things stand:** All 33 projects are tested automatically on every change. Three have their cloud setup written as code, ready but not switched on. Two are tested on a real, temporary Kubernetes cluster. The shop demo linked on this page is live.

**Worked with:** GitHub Actions · Docker · Kubernetes · Terraform · Google Cloud and AWS

</details>

## Does it work?

What should be different afterwards is somebody's day: less dull work, fewer nasty surprises, and people still making the
decisions that matter. None of that counts until it's proven, so I measure before and after.

These are test results. The companies are invented, except where a project was tested on real public programs, and there are no real customers yet. Each project's page shows how it was tested.

<p>
  <a href="#does-it-work">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/results-dark-narrow.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/results-light-narrow.svg">
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/results-dark-wide.svg">
      <img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/results-light-wide.svg" width="860" alt="Before and after. Shop refunds and returns, Handoff: 15 of 32 right, then 29 of 32. Questions about company sales, Tally: 8 of 46, then 45 of 46. Power company bill questions, Holdout: 74%, then 94%. Right page found when asked in plain words, Clearance: 36%, then 88%.">
    </picture>
  </a>
</p>

How each one was done: [Handoff](https://github.com/sathesfaction07/handoff) · [Tally](https://github.com/sathesfaction07/tally) · [Holdout](https://github.com/sathesfaction07/holdout) · [Clearance](https://github.com/sathesfaction07/clearance)

And four where one mistake is too many:

<table>
<tr>
<td width="50%" valign="top"><h3>480 → 0</h3>confidential passages handed to people who weren't allowed to see them, across 198 test searches. <a href="https://github.com/sathesfaction07/clearance"><b>Clearance</b></a></td>
<td width="50%" valign="top"><h3>100 of 100</h3>documents accounted for, while the test kept crashing the system. None lost, none handled twice. <a href="https://github.com/sathesfaction07/intake"><b>Intake</b></a></td>
</tr>
<tr>
<td width="50%" valign="top"><h3>222 → 0</h3>healthy shops blamed for a difference between two systems, out of 504 in a simulation. <a href="https://github.com/sathesfaction07/parallax"><b>Parallax</b></a></td>
<td width="50%" valign="top"><h3>35 → 0</h3>dates misread by a reader that assumes the month comes first. When a date could mean two things, it says so instead of guessing. <a href="https://github.com/sathesfaction07/doubletake"><b>Doubletake</b></a></td>
</tr>
</table>
