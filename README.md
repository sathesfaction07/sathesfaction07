# Hi, I'm Sanket Sathe

### I take a problem from the first conversation to software that keeps working.

I find out what's really going wrong, work out what's worth building, build it, fit it into the way people already work, and
look after it once it's running. Sometimes the answer is AI. Often it's something simpler.

That work is usually split between several people, and problems hide in the gaps between them. The request was misunderstood.
The design didn't fit. Nobody watched after launch. Everything looks solved, and it isn't. I do the whole journey, so there
are fewer gaps to hide in.

<p>
  <a href="#the-same-way-of-working-in-43-projects">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-dark-narrow.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-light-narrow.svg">
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-dark-wide.svg">
      <img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-light-wide.svg" width="860" alt="Eight steps: understand the problem, 4 projects. Question the brief, 6. Compare the options, 5. Build AI that acts, 5. Fit it into real work, 5. Automate the dull part, 5. Get the details right, 8. Keep it running, 5.">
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
| **Keep it running** | After it passed, I kept trying to break it. I found two ways past my own rules, and closed both. |

**The result:** 29 of 32 test customers handled correctly, up from 15. The conversation above is a real recording, shortened. The shop is
invented; the AI isn't. **[Think you could talk it round? Try it yourself](https://handoff-demo-29w3.onrender.com)**
(it can take a minute to wake up), or [read the full story](https://github.com/sathesfaction07/handoff).

## The same way of working, in 43 projects

Every project needs most of these steps, but a different one is usually the hard part. So that's how they're sorted. The figure on each card was
measured in a test, by the project named beside it. Open a line under the cards to see the projects.

<p>
  <a href="#the-same-way-of-working-in-43-projects">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-1-dark-narrow.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-1-light-narrow.svg">
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-1-dark-wide.svg">
      <img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-1-light-wide.svg" width="860" alt="I start with the customer's problem, not the technology. What a team asks for and what it needs are often two different things, so I find out before I build. Intake, 11,908 → 0: documents given up on when 40,000 arrived in an hour, twice what the system could handle. I ask if it's worth building, and if it's ready. The right answer to the wrong question is still a waste of money. So is launching too soon. Holdout, 2 of 3 stopped: new AI versions turned down before launch. One scored 91%. Read properly, it was 69%.">
    </picture>
  </a>
</p>

<details>
<summary><b>Understand the problem:</b> Intake, Blueprint, Deadletter, Mirage</summary>

- [**Intake**](https://github.com/sathesfaction07/intake): An insurance team asked for AI to read claim forms. What it needed was to stop losing them. So every form is tracked from arrival to decision, and unclear ones go to staff with the details filled in.
- [**Blueprint**](https://github.com/sathesfaction07/blueprint): Each new assistant was being built from nothing. Now one file describes what it may do and for whom, and the kit produces the assistant, its safety checks and a handover guide.
- [**Deadletter**](https://github.com/sathesfaction07/deadletter): After a product recall, the request was to use bounced emails to see who wasn't told. In the test, only 2 of 26 outcomes could be known by the deadline. No bounce doesn't mean the message was seen.
- [**Mirage**](https://github.com/sathesfaction07/mirage): Staff kept asking about returns, so the request was to suggest a new guide. One already existed. A longer one would only have been harder to search.

**Worked with:** Google ADK · Gemini · Cloud Run · Pub/Sub

</details>

<details>
<summary><b>Question the brief:</b> Holdout, Afterhours, Litmus, AsOf, Plumbline, Errorbar</summary>

- [**Holdout**](https://github.com/sathesfaction07/holdout): Should the new version replace the old one? The rules were set before the test. Of three new versions, one was good enough: 94% right, up from 74%. The other two were turned down. One had scored 91%, until every reply was read and the true score was 69%.
- [**Afterhours**](https://github.com/sathesfaction07/afterhours): Promise a reply in one working hour instead of eight, and the longest wait drops only from 72 hours to 65. The weekend is the problem, not the promise.
- [**Litmus**](https://github.com/sathesfaction07/litmus): Before asking an AI to follow a policy, check the policy. A sample one had 15 problems, including two rules that give opposite answers for the same product.
- [**AsOf**](https://github.com/sathesfaction07/asof): Was this product allowed under the rules on that date? Rules change, so it keeps a record that can be replayed. In 3,288 checks, it never passed a product that nobody had checked.
- [**Plumbline**](https://github.com/sathesfaction07/plumbline): How much can you let an AI decide alone? One that claimed 95% confidence was right 83% of the time. This looks for the point where its answers are safe to accept unchecked. In that test there wasn't one, and it said so.
- [**Errorbar**](https://github.com/sathesfaction07/errorbar): Is the new AI version better, or just lucky? It refuses to show a score without its margin of error. Still being built.

**Worked with:** Success measures set in advance · fair testing · go or no-go decisions · plain-language reporting

</details>

<p>
  <a href="#the-same-way-of-working-in-43-projects">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-2-dark-narrow.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-2-light-narrow.svg">
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-2-dark-wide.svg">
      <img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-2-light-wide.svg" width="860" alt="I compare the options before choosing one. The popular design gets picked, and its price shows up later. I try them side by side first. Tally, 29 → 0: wrong figures given as the answer, in 46 questions about company sales. I build AI that acts on its own, and knows where to stop. It can be wrong quickly, and sound sure about it. So it gets a clear job, firm limits and checks. Handoff, 70% less AI: used per conversation, while handling almost twice as many customers correctly.">
    </picture>
  </a>
</p>

<details>
<summary><b>Compare the options:</b> Tally, Clearance, Certainty, Marginalia, Crossroads</summary>

- [**Tally**](https://github.com/sathesfaction07/tally): I gave the same 46 questions about company sales to three designs. AI alone got 8 right. AI with written definitions got 39. AI that picks from agreed definitions, while code does the sums, got 45.
- [**Clearance**](https://github.com/sathesfaction07/clearance): Staff must never be shown a page they can't open. The obvious fix, hiding results after the search, left gaps in 116 of 198 searches. Checking permission before the search left none.
- [**Certainty**](https://github.com/sathesfaction07/certainty): Reads safety certificates, from clean files to phone photos, and lists what is missing. Three reading services can be swapped without changing anything else, so cost and quality are a choice.
- [**Marginalia**](https://github.com/sathesfaction07/marginalia): Answers staff questions about procedures while they work, instead of a wait of up to a day for an expert. It starts with free keyword search and moves up to smarter search when that's worth paying for.
- [**Crossroads**](https://github.com/sathesfaction07/crossroads): Five decisions engineering teams often get wrong, written as short guides. Every claim is marked as tested, seen in real use, or only reasoned.

**Worked with:** Search over company documents · PostgreSQL with pgvector · BigQuery · ChromaDB · Amazon Textract · Google Document AI

</details>

<details>
<summary><b>Build AI that acts:</b> Handoff, Echelon, Candor, Shelfwise, Smokesignal</summary>

- [**Handoff**](https://github.com/sathesfaction07/handoff): A shop's assistant paid refunds it shouldn't, and the shop's order system couldn't be changed. I put a checkpoint between the two, so a refund that breaks the rules can't happen, whatever the AI decides.
- [**Echelon**](https://github.com/sathesfaction07/echelon): A team of AI agents that works like a company: managers split up the job and review what comes back, point by point, with evidence. Six pieces of software it built are there to read.
- [**Candor**](https://github.com/sathesfaction07/candor): An assistant that would rather say "I don't know" than guess. It writes a precise question for an expert, saves the answer, and can use it when the question comes up again.
- [**Shelfwise**](https://github.com/sathesfaction07/shelfwise): Four agents find products, read the reviews, compare prices and recommend one. Two of the four never use AI, because sums don't need it. A search can cost as little as half a cent.
- [**Smokesignal**](https://github.com/sathesfaction07/smokesignal): Reads customer reviews for signs of danger, such as a battery catching fire, and emails an alert for the serious ones. Costs under half a cent a product, and stops at a daily spending limit.

**Worked with:** Google ADK · LangGraph · Claude and Amazon Nova on AWS Bedrock

</details>

<p>
  <a href="#the-same-way-of-working-in-43-projects">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-3-dark-narrow.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-3-light-narrow.svg">
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-3-dark-wide.svg">
      <img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-3-light-wide.svg" width="860" alt="I fit AI into the systems a business already has. The old system usually can't be changed, and its weak spots are real. So the protection goes around it. Turnstile, 16 of 16: attacks stopped when AI was let into a 15-year-old system. All 5 normal tasks still worked. I automate the repetitive work. People shouldn't spend their days on work a program can do. They should get the cases that need thought. Upshift, 1 → 11 of 22: old programs updated with no one's help: the standard tool alone, then with what I built.">
    </picture>
  </a>
</p>

<details>
<summary><b>Fit it into real work:</b> Turnstile, Vigil, Tells, Lookalike, Squint</summary>

- [**Turnstile**](https://github.com/sathesfaction07/turnstile): Three teams wanted AI on a 15-year-old insurance system, and security refused all three. I built one guarded door: each assistant shows who it is, sees only what its job needs, and files nothing without a person's yes.
- [**Vigil**](https://github.com/sathesfaction07/vigil): Checks product listings in eight languages. Free word checks run first and the AI reads what they found, so its answer comes with reasons. A person always makes the decision.
- [**Tells**](https://github.com/sathesfaction07/tells): Catches sellers who get a product approved and then swap the photos. It pulls the history together from separate systems, and can ask the AI for a second view only when the evidence is mixed.
- [**Lookalike**](https://github.com/sathesfaction07/lookalike): Finds the same product photo on different listings, even cropped. Reviewers move a slider to make the match stricter or looser and see the groups change at once. Designed for half a million photos.
- [**Squint**](https://github.com/sathesfaction07/squint): Reads badly distorted text in images, for looking up licences in a public register. It offers its best few readings instead of one confident guess, and can run without sending anything outside.

**Worked with:** MCP · Apigee · Claude · Gemini · Amazon Titan, Rekognition and Comprehend · FAISS · Redis · Flask · Docker

</details>

<details>
<summary><b>Automate the dull part:</b> Upshift, Twinlane, Firstsight, Headcount, Inkgate</summary>

- [**Upshift**](https://github.com/sathesfaction07/upshift): An AI agent updates old programs by itself. It can't touch the tests, and it can't say "done" while one fails. With it, 11 of 22 real programs were updated with no one's help. The standard tool alone managed 1.
- [**Twinlane**](https://github.com/sathesfaction07/twinlane): Checking 500 product pages by hand is more than 40 hours of clicking. This checks five at a time, sends simple ones down a faster route, and gives reviewers a colour-coded spreadsheet.
- [**Firstsight**](https://github.com/sathesfaction07/firstsight): Collects search results for many products and regions at once, a job estimated to drop from two hours to about 20 minutes. It remembers when each product first appeared. Tested on sample pages, not a live site.
- [**Headcount**](https://github.com/sathesfaction07/headcount): Collects item codes from emails, web pages and files. It found 84 of 90, rejected 26 lookalikes, and worked out that the missing six were on a page that never arrived.
- [**Inkgate**](https://github.com/sathesfaction07/inkgate): Writes standard letters and checks each one before it goes out. My first version gave a letter starting "Hello {merchant_name}" 80 out of 100 and let it pass. Now one such fault stops the letter, whatever the score.

**Worked with:** Google ADK · Python · Playwright · DynamoDB · Excel and CSV reports

</details>

<p>
  <a href="#the-same-way-of-working-in-43-projects">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-4-dark-narrow.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-4-light-narrow.svg">
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-4-dark-wide.svg">
      <img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/cards-4-light-wide.svg" width="860" alt="I get the details right. Small errors give no warning. They turn up later, in someone's report. Docket, 17 → 0: notes lost without warning, out of 24, when eight people typed at once. I keep things running, and notice when they aren't. Things break after launch day, often in silence. An alarm nobody trusts is no better. Plimsoll, 69 → 13: false alarms, while catching five times as much of the real trouble.">
    </picture>
  </a>
</p>

<details>
<summary><b>Get the details right:</b> Docket, Kinship, Doubletake, Meridian, Polarity, Denominator, Parallax, Shoehorn</summary>

- [**Docket**](https://github.com/sathesfaction07/docket): A shared case tracker to replace a spreadsheet. In a test with eight people typing at once, the simple version said "saved" and lost 17 of 24 notes. This one keeps a note or tells you it didn't.
- [**Kinship**](https://github.com/sathesfaction07/kinship): Finds records about the same company when its name is spelled differently. One method scored higher, but gave a different answer each time the rows were shuffled. I kept the one you can repeat.
- [**Doubletake**](https://github.com/sathesfaction07/doubletake): Is 03/04/2026 in March or April? A usual date reader got 39 dates wrong without a word. This got none wrong, and set aside the 48 it couldn't be sure of.
- [**Meridian**](https://github.com/sathesfaction07/meridian): Puts events from 16 regions in the right order, though their clocks can be 17 hours apart and some hours happen twice a year.
- [**Polarity**](https://github.com/sathesfaction07/polarity): Shows what each word in a complicated filter rule really does, and what an edit changed. Checked against 800 random rules, it was never wrong, and sometimes more cautious than it had to be.
- [**Denominator**](https://github.com/sathesfaction07/denominator): Combines data from several sources. When one doesn't answer, it says "at least 13" instead of "13".
- [**Parallax**](https://github.com/sathesfaction07/parallax): Two systems disagree about the same item. Of 14 differences, the records alone could explain only 2. It says so, instead of calling them all conflicts.
- [**Shoehorn**](https://github.com/sathesfaction07/shoehorn): Shows what is lost when a document is converted to another format. In 13 of 23 test documents, the layout lost meaning and a simple check saw nothing wrong.

**Worked with:** Python · FastAPI · React · SQL · DynamoDB · Firestore · automated testing

</details>

<details>
<summary><b>Keep it running:</b> Switchyard, Ballast, Plimsoll, Preflight, Vintage</summary>

- [**Switchyard**](https://github.com/sathesfaction07/switchyard): Runs many jobs at once without knocking over the service they depend on. When that service struggles, it holds back, then sends one test request before letting the rest through.
- [**Ballast**](https://github.com/sathesfaction07/ballast): A large download that slows itself down when memory runs low, and stops cleanly before the disk fills. It saves its place, so a stopped job carries on where it left off.
- [**Plimsoll**](https://github.com/sathesfaction07/plimsoll): Warns when a number has really changed. The plan was to replace a simple limit with clever statistics. In testing, the simple limit won by five to one, so that's what it recommends.
- [**Preflight**](https://github.com/sathesfaction07/preflight): Says how sure you can be that a program will start, before you start it. It also finds the broken ones that an ordinary list quietly leaves out.
- [**Vintage**](https://github.com/sathesfaction07/vintage): Shows how old the information on your screen could be. In its test, old copies made a product seem to change status twice when it hadn't. This raised no such false alarms.

**Where things stand:** My eight main projects are tested automatically on every change. Three have their cloud setup written as code, ready but not switched on. Two are tested on a real, temporary Kubernetes cluster. The shop demo linked on this page is live.

**Worked with:** GitHub Actions · Docker · Kubernetes · Terraform · Google Cloud and AWS

</details>

## Does it work?

What should be different afterwards is somebody's day: less dull work, fewer nasty surprises, and people still making the
decisions that matter. None of that counts until it's proven, so I measure before and after.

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
<td width="50%" valign="top"><h3>0 in 3,288</h3>product safety checks said "compliant" when nobody had checked anything. <a href="https://github.com/sathesfaction07/asof"><b>AsOf</b></a></td>
<td width="50%" valign="top"><h3>39 → 0</h3>dates misread. When a date could mean two things, it says so instead of guessing. <a href="https://github.com/sathesfaction07/doubletake"><b>Doubletake</b></a></td>
</tr>
</table>

<sub>Every figure here is a test result, and each project's page explains its test. The software is real, the companies are invented, and the data is public or made up. No real company
has used these versions yet. Handoff's figure is from its second release; I later found and closed two holes that test had missed.</sub>

**I'm looking for a team to do this with next.**
