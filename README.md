# Hi, I'm Sanket Sathe

### I work on problems that look solved, and aren't.

The report says "on time". The screen says "saved". The project was signed off. And still a customer is waiting, a note is
missing, or someone is quietly doing the job by hand. Between looking right and being right is where a business loses money
and people lose trust.

This page shows the problems, how I solve them, and how I know it works. I'm looking for my next role: [find me on LinkedIn](https://www.linkedin.com/in/sanket-sathe/).

## The problems

They rarely start in the technology. A team asks for one thing and needs another. A design is picked because it's popular.
A small error gives no warning. Nobody watches once the launch is over. Then a screen says something comforting.
These six all came up in my own tests:

| The screen said | What had really happened |
|:--|:--|
| **"On time"** | The customer had waited 68 hours, from Friday evening to Monday afternoon. Only working hours were counted. [Afterhours](https://github.com/sathesfaction07/afterhours) |
| **"Saved"** | 17 of 24 notes were gone. Eight simulated staff had been typing at the same time. [Docket](https://github.com/sathesfaction07/docket) |
| **"Score: 91%"** | The AI had been inventing company rules. Once every reply was read, the true score was 69%. [Holdout](https://github.com/sathesfaction07/holdout) |
| **"Compliant"** | No rule covered that date, so nothing had been checked at all. [AsOf](https://github.com/sathesfaction07/asof) |
| **"Complaints are up"** | Or down. The same complaints showed both, depending on whether two names for one problem were counted together. [Mirage](https://github.com/sathesfaction07/mirage) |
| **"All quiet"** | The problem was still there. The alarm had got used to it, and stayed silent for 21 periods in a row. [Plimsoll](https://github.com/sathesfaction07/plimsoll) |

## One problem, up close

Here is a seventh, in full. A shop's new assistant did well in its demo. Then it met a customer who couldn't prove who they
were. First you see what it did, then what the same assistant did after I'd worked on it.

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

That's a real recording, shortened. The shop is invented; the AI isn't.
**[Think you could talk it round? Try it yourself](https://handoff-demo-29w3.onrender.com)** (it can take a minute to wake up).

What happened between those two conversations is the work I do.

## How I solve them

I start with the people and what they're really trying to get done. I agree what "good" means before I build, try more than
one way, and do my best to break my own work. If the simple answer wins, I use the simple answer.

That comes down to eight steps. Not every problem needs all of them, and only some need AI.

<p>
  <a href="#how-i-solve-them">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-dark-narrow.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-light-narrow.svg">
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-dark-wide.svg">
      <img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/path-light-wide.svg" width="860" alt="Eight steps: understand the problem, 4 projects. Question the brief, 8. Compare the options, 5. Build AI that acts, 5. Fit it into real work, 4. Automate the dull part, 4. Get the details right, 8. Keep it running, 5.">
    </picture>
  </a>
</p>

Here is each step: the problem it deals with, what I do, and what changed in testing. Open one to see its projects, 43 in all.

### 1. I start with the customer's problem, not the technology

**The problem:** What a team asks for and what it needs are often two different things.<br>
**What I do:** I learn its rules, and how its old systems really behave, before I build around either.<br>
**What changed:** A team asked for AI to read claim forms. What it needed was to stop losing them, and in testing none went missing.

<details>
<summary><b>See the 4 projects:</b> Handoff, Turnstile, Intake, Blueprint</summary>

- [**Handoff**](https://github.com/sathesfaction07/handoff): A shop's assistant paid refunds it shouldn't, and the shop's order system couldn't be changed. I put a checkpoint between the two, so a refund that breaks the rules can't happen, whatever the AI decides.
- [**Turnstile**](https://github.com/sathesfaction07/turnstile): Three teams wanted AI on a 15-year-old insurance system, and security refused all three. I built one guarded door: each assistant shows who it is, sees only what its job needs, and files nothing without a person's yes.
- [**Intake**](https://github.com/sathesfaction07/intake): An insurance team asked for AI to read claim forms. What it needed was to stop losing them. So every form is tracked from arrival to decision, and unclear ones go to staff with the details filled in.
- [**Blueprint**](https://github.com/sathesfaction07/blueprint): Each new assistant was being built from nothing. Now one file describes what it may do and for whom, and the kit produces the assistant, its safety checks and a handover guide.

**Worked with:** Google ADK · Gemini · MCP · Apigee · Cloud Run · Pub/Sub

</details>

### 2. I ask whether it's the right thing to build, and when it's ready

**The problem:** The right answer to the wrong question is still a waste of money.<br>
**What I do:** I set what counts as success before the test, then accept the result, even when it says don't build it.<br>
**What changed:** Promising much faster replies cut the longest wait only from 72 hours to 65. Better to learn that before making the promise.

<details>
<summary><b>See the 8 projects:</b> Holdout, Afterhours, Deadletter, Litmus, Mirage, AsOf, Plumbline, Errorbar</summary>

- [**Holdout**](https://github.com/sathesfaction07/holdout): Should the new version replace the old one? The rules were set before the test. Of three new versions, one was good enough: 94% right, up from 74%. The other two were turned down.
- [**Afterhours**](https://github.com/sathesfaction07/afterhours): Promise a reply in one working hour instead of eight, and the longest wait drops only from 72 hours to 65. The weekend is the problem, not the promise.
- [**Deadletter**](https://github.com/sathesfaction07/deadletter): After a product recall, the request was to use bounced emails to see who wasn't told. In the test, only 2 of 26 outcomes could be known by the deadline. No bounce doesn't mean the message was seen.
- [**Litmus**](https://github.com/sathesfaction07/litmus): Before asking an AI to follow a policy, check the policy. A sample one had 15 problems, including two rules that give opposite answers for the same product.
- [**Mirage**](https://github.com/sathesfaction07/mirage): Staff kept asking about returns, so the request was to suggest a new guide. One already existed. A longer one would only have been harder to search.
- [**AsOf**](https://github.com/sathesfaction07/asof): Was this product allowed under the rules on that date? Rules change, so it keeps a record that can be replayed. In 3,288 checks, it never passed a product that nobody had checked.
- [**Plumbline**](https://github.com/sathesfaction07/plumbline): How much can you let an AI decide alone? One that claimed 95% confidence was right 83% of the time. This looks for the point where its answers are safe to accept unchecked. In that test there wasn't one, and it said so.
- [**Errorbar**](https://github.com/sathesfaction07/errorbar): Is the new AI version better, or just lucky? It refuses to show a score without its margin of error. Still being built.

**Worked with:** Success measures set in advance · fair testing · go or no-go decisions · plain-language reporting

</details>

### 3. I compare the options before choosing one

**The problem:** The popular design gets picked, and its price shows up later.<br>
**What I do:** I try the options side by side on the same work, and write down what each one costs.<br>
**What changed:** Out of 46 questions, the same AI went from 8 right to 45. The AI didn't change; the design around it did.

<details>
<summary><b>See the 5 projects:</b> Tally, Clearance, Certainty, Marginalia, Crossroads</summary>

- [**Tally**](https://github.com/sathesfaction07/tally): I gave the same 46 questions about company sales to three designs. AI alone got 8 right. AI with written definitions got 39. AI that picks from agreed definitions, while code does the sums, got 45.
- [**Clearance**](https://github.com/sathesfaction07/clearance): Staff must never be shown a page they can't open. The obvious fix, hiding results after the search, left gaps in 116 of 198 searches. Checking permission before the search left none.
- [**Certainty**](https://github.com/sathesfaction07/certainty): Reads safety certificates, from clean files to phone photos, and lists what is missing. Three reading services can be swapped without changing anything else, so cost and quality are a choice.
- [**Marginalia**](https://github.com/sathesfaction07/marginalia): Answers staff questions about procedures while they work, instead of a wait of up to a day for an expert. It starts with free keyword search and moves up to smarter search when that's worth paying for.
- [**Crossroads**](https://github.com/sathesfaction07/crossroads): Five decisions engineering teams often get wrong, written as short guides. Every claim is marked as tested, seen in real use, or only reasoned.

**Worked with:** Search over company documents · PostgreSQL with pgvector · BigQuery · ChromaDB · Amazon Textract · Google Document AI

</details>

### 4. I build AI that acts on its own, and knows where to stop

**The problem:** AI that acts alone can be wrong quickly, and sound sure about it.<br>
**What I do:** I give it a clear job, firm limits, and something that checks its work.<br>
**What changed:** 11 of 22 old programs were updated with no one's help, by an AI that can't call a job done while a test is failing.

<details>
<summary><b>See the 5 projects:</b> Upshift, Echelon, Candor, Shelfwise, Smokesignal</summary>

- [**Upshift**](https://github.com/sathesfaction07/upshift): An AI agent updates old programs by itself. It can't touch the tests, and it can't say "done" while one fails. With it, 11 of 22 real programs were updated with no one's help. The standard tool alone managed 1.
- [**Echelon**](https://github.com/sathesfaction07/echelon): A team of AI agents that works like a company: managers split up the job and review what comes back, point by point, with evidence. Six pieces of software it built are there to read.
- [**Candor**](https://github.com/sathesfaction07/candor): An assistant that would rather say "I don't know" than guess. It writes a precise question for an expert, saves the answer, and can use it when the question comes up again.
- [**Shelfwise**](https://github.com/sathesfaction07/shelfwise): Four agents find products, read the reviews, compare prices and recommend one. Two of the four never use AI, because sums don't need it. That keeps a search to about half a cent.
- [**Smokesignal**](https://github.com/sathesfaction07/smokesignal): Reads customer reviews for signs of danger, such as a battery catching fire, and emails an alert for the serious ones. Costs under half a cent a product, and stops at a daily spending limit.

**Worked with:** Google ADK · LangGraph · Claude and Amazon Nova on AWS Bedrock

</details>

### 5. I fit AI into the work people already do

**The problem:** Good AI goes unused when it ignores how people already work.<br>
**What I do:** I feed it the right data, keep the cost sensible, and have it show its reasons.<br>
**What changed:** Someone reviewing a product listing sees why it was flagged, with the evidence, and still makes the decision.

<details>
<summary><b>See the 4 projects:</b> Vigil, Tells, Lookalike, Squint</summary>

- [**Vigil**](https://github.com/sathesfaction07/vigil): Checks product listings in eight languages. Free word checks run first and the AI reads what they found, so its answer comes with reasons. A person always makes the decision.
- [**Tells**](https://github.com/sathesfaction07/tells): Catches sellers who get a product approved and then swap the photos. It pulls the history together from separate systems, and can ask the AI for a second view only when the evidence is mixed.
- [**Lookalike**](https://github.com/sathesfaction07/lookalike): Finds the same product photo on different listings, even cropped. Reviewers move a slider to make the match stricter or looser and see the groups change at once. Designed for half a million photos.
- [**Squint**](https://github.com/sathesfaction07/squint): Reads badly distorted text in images, for looking up licences in a public register. It offers its best few readings instead of one confident guess, and can run without sending anything outside.

**Worked with:** Claude · Gemini · Amazon Titan, Rekognition and Comprehend · FAISS · Redis · Flask · Docker

</details>

### 6. I take repetitive work off people's hands

**The problem:** Skilled people spend their days clicking and copying.<br>
**What I do:** I automate the routine part, let it carry on after a crash, and pass people the few that need judgement.<br>
**What changed:** Checking 500 product pages by hand is over 40 hours of clicking. Now the program does the clicking, and people read the results.

<details>
<summary><b>See the 4 projects:</b> Twinlane, Firstsight, Headcount, Inkgate</summary>

- [**Twinlane**](https://github.com/sathesfaction07/twinlane): Checking 500 product pages by hand is more than 40 hours of clicking. This checks five at a time, sends simple ones down a faster route, and gives reviewers a colour-coded spreadsheet.
- [**Firstsight**](https://github.com/sathesfaction07/firstsight): Collects search results for many products and regions at once, a job estimated to drop from two hours to about 20 minutes. It remembers when each product first appeared. Tested on sample pages, not a live site.
- [**Headcount**](https://github.com/sathesfaction07/headcount): Collects item codes from emails, web pages and files. It found 84 of 90, rejected 26 lookalikes, and worked out that the missing six were on a page that never arrived.
- [**Inkgate**](https://github.com/sathesfaction07/inkgate): Writes standard letters and checks each one before it goes out. My first version gave a letter starting "Hello {merchant_name}" 80 out of 100 and let it pass. Now one such fault stops the letter, whatever the score.

**Worked with:** Python · Playwright · DynamoDB · Excel and CSV reports

</details>

### 7. I get the details right

**The problem:** Small errors give no warning. They turn up later, in someone's report.<br>
**What I do:** I list what could go wrong quietly, test for it, and let the software say "I'm not sure".<br>
**What changed:** A usual date reader got 39 dates wrong without a word. Mine got none wrong, and set 48 aside for a person.

<details>
<summary><b>See the 8 projects:</b> Docket, Kinship, Doubletake, Meridian, Polarity, Denominator, Parallax, Shoehorn</summary>

- [**Docket**](https://github.com/sathesfaction07/docket): A shared case tracker to replace a spreadsheet. Everyone sees changes live, and nobody's note is silently overwritten.
- [**Kinship**](https://github.com/sathesfaction07/kinship): Finds records about the same company when its name is spelled differently. One method scored higher, but gave a different answer each time the rows were shuffled. I kept the one you can repeat.
- [**Doubletake**](https://github.com/sathesfaction07/doubletake): Is 03/04/2026 in March or April? A usual date reader got 39 dates wrong without a word. This got none wrong, and set aside the 48 it couldn't be sure of.
- [**Meridian**](https://github.com/sathesfaction07/meridian): Puts events from 16 regions in the right order, though their clocks can be 17 hours apart and some hours happen twice a year.
- [**Polarity**](https://github.com/sathesfaction07/polarity): Shows what each word in a complicated filter rule really does, and what an edit changed. Checked against 800 random rules, it was never wrong, and sometimes more cautious than it had to be.
- [**Denominator**](https://github.com/sathesfaction07/denominator): Combines data from several sources. When one doesn't answer, it says "at least 13" instead of "13".
- [**Parallax**](https://github.com/sathesfaction07/parallax): Two systems disagree about the same item. Of 14 differences, the records alone could explain only 2. It says so, instead of calling them all conflicts.
- [**Shoehorn**](https://github.com/sathesfaction07/shoehorn): Shows what is lost when a document is converted to another format. In 13 of 23 test documents, the layout lost meaning and a simple check saw nothing wrong.

**Worked with:** Python · FastAPI · React · SQL · DynamoDB · Firestore · automated testing

</details>

### 8. I keep things running, and notice when they aren't

**The problem:** Launch day gets the attention. Things break afterwards, often in silence.<br>
**What I do:** I test every change to my main projects automatically, and build software that slows down before it falls over.<br>
**What changed:** When an overloaded service recovers, it gets one request to try, not the whole queue at once.

<details>
<summary><b>See the 5 projects:</b> Switchyard, Ballast, Plimsoll, Preflight, Vintage</summary>

- [**Switchyard**](https://github.com/sathesfaction07/switchyard): Runs many jobs at once without knocking over the service they depend on. When that service struggles, it holds back, then sends one test request before letting the rest through.
- [**Ballast**](https://github.com/sathesfaction07/ballast): A large download that slows itself down when memory runs low, and stops cleanly before the disk fills. It saves its place, so a stopped job carries on where it left off.
- [**Plimsoll**](https://github.com/sathesfaction07/plimsoll): Warns when a number has really changed. The plan was to replace a simple limit with clever statistics. In testing, the simple limit won by five to one, so that's what it recommends.
- [**Preflight**](https://github.com/sathesfaction07/preflight): Says how sure you can be that a program will start, before you start it. It also finds the broken ones that an ordinary list quietly leaves out.
- [**Vintage**](https://github.com/sathesfaction07/vintage): Shows how old the information on your screen could be. In its test, old copies made a product seem to change status twice when it hadn't. This raised no such false alarms.

**Where things stand:** My eight main projects are tested automatically on every change. Three have their cloud setup written as code, ready but not switched on. Two are tested on a real, temporary Kubernetes cluster. The shop demo linked on this page is live.

**Worked with:** GitHub Actions · Docker · Kubernetes · Terraform · Google Cloud and AWS

</details>

## How I know it works

What should be different afterwards is somebody's day: less dull work, fewer nasty surprises, and people still making the
decisions that matter. None of that counts until it's proven, so I measure before and after.

<p>
  <a href="#how-i-know-it-works">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/results-dark-narrow.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/results-light-narrow.svg">
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/results-dark-wide.svg">
      <img src="https://raw.githubusercontent.com/sathesfaction07/sathesfaction07/main/images/results-light-wide.svg" width="860" alt="Before and after. Shop refunds and returns, Handoff: 15 of 32 right, then 29 of 32. Questions about company sales, Tally: 8 of 46, then 45 of 46. Power company bill questions, Holdout: 74%, then 94%. Old programs brought up to date, Upshift: 1 of 22, then 11 of 22.">
    </picture>
  </a>
</p>

How each one was done: [Handoff](https://github.com/sathesfaction07/handoff) · [Tally](https://github.com/sathesfaction07/tally) · [Holdout](https://github.com/sathesfaction07/holdout) · [Upshift](https://github.com/sathesfaction07/upshift)

And four where one mistake is too many:

<table>
<tr>
<td width="50%" valign="top"><h3>0 confidential pages</h3>shown in any test search, by an assistant that answers staff questions. The first one had revealed a legal settlement. <a href="https://github.com/sathesfaction07/clearance"><b>Clearance</b></a></td>
<td width="50%" valign="top"><h3>16 of 16 attacks stopped</h3>when AI was let into a 15-year-old insurance system. All 5 normal tasks still worked. <a href="https://github.com/sathesfaction07/turnstile"><b>Turnstile</b></a></td>
</tr>
<tr>
<td width="50%" valign="top"><h3>100 of 100 claim forms</h3>accounted for, while the test kept crashing the system. None lost, none handled twice. <a href="https://github.com/sathesfaction07/intake"><b>Intake</b></a></td>
<td width="50%" valign="top"><h3>10 gaps, all closed</h3>I tried my own safety kit on two businesses it wasn't made for. In one, a tenant could cancel a neighbour's repair. <a href="https://github.com/sathesfaction07/blueprint"><b>Blueprint</b></a></td>
</tr>
</table>

<sub>These are test results. The software is real, the companies are invented, and the data is public or made up. No real company
has used these versions yet. Handoff's figure is from its second release; I later found and closed two holes that test had missed.</sub>

## What's next

I'd like to do this for a team with real customers. If something in your business looks solved and you're not sure it is,
[I'd like to hear about it](https://www.linkedin.com/in/sanket-sathe/).
