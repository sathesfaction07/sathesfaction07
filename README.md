# Hi, I'm Sanket Sathe

**AI is easy to demo and hard to trust. I work on the trust.**

Here is one AI with one customer, who can't prove who they are. First the way a shop built it, then after
I'd worked on it.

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

## What I do

I build AI assistants and automation for the work that slows a business down: refunds, insurance claims,
staff questions, sales reports, product safety checks. I start by learning how the business really runs. Then I
build it. Then I do my best to break it, because otherwise a customer will.

I'm looking for a role as a **forward deployed engineer**, working side by side with a customer's team until the
technology works for them, or as an **AI engineer**. [Find me on LinkedIn](https://www.linkedin.com/in/sanket-sathe/).

## Did it work?

<p>
  <a href="#did-it-work">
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

## Six mistakes that looked fine

The dangerous ones don't look like mistakes. These are from my own tests.

**"On time."** A customer wrote at 5 pm on Friday and got an answer at 1 pm on Monday. The promise was four working hours,
so the report called it a success. The customer had waited 68 hours. [Afterhours](https://github.com/sathesfaction07/afterhours)

**"Saved."** Eight simulated staff added notes to one case at the same time. All 24 notes were reported as saved, and 17 were gone.
Now a note is either kept, or you're told it wasn't. [Docket](https://github.com/sathesfaction07/docket)

**"Score: 91%."** An AI rewrote a billing assistant's instructions, and the new version scored 91%. Then every reply was read. It had
been inventing company rules, and the true score was 69%. It didn't go live. [Holdout](https://github.com/sathesfaction07/holdout)

**"Compliant."** The product hadn't failed a single safety check. Nobody had run one: no rules covered that date, and many
systems would count that as a pass. [AsOf](https://github.com/sathesfaction07/asof)

**"Complaints are going up."** Or down. The same complaints gave both answers, depending on whether two names for one problem
were counted together. [Mirage](https://github.com/sathesfaction07/mirage)

**"Clever statistics will beat a simple limit."** That was the plan. I tested it, and the simple limit won by five to one. So that's what
the project recommends. [Plimsoll](https://github.com/sathesfaction07/plimsoll)

## Where I can help

All 43 projects, by the team they'd help. Open the one closest to yours.

<details>
<summary><b>Customer service</b> · 4 projects</summary>

Assistants that follow your rules, and an honest view of how long customers really wait.

- [**Handoff**](https://github.com/sathesfaction07/handoff): stops a refund that breaks the shop's rules, even when the AI has said yes
- [**Holdout**](https://github.com/sathesfaction07/holdout): a new version of an assistant goes live only if it is proven better and still safe
- [**Afterhours**](https://github.com/sathesfaction07/afterhours): shows the customer's real wait. A reply can count as "on time" after 68 hours
- [**Inkgate**](https://github.com/sathesfaction07/inkgate): checks each message before it goes out, so nobody receives "Hello {name}" or a promise you can't keep

</details>

<details>
<summary><b>Product safety and online marketplaces</b> · 13 projects</summary>

The area I've covered most: finding unsafe or misleading products, and helping reviewers decide faster.

**Finding the risky ones**

- [**Smokesignal**](https://github.com/sathesfaction07/smokesignal): finds the reviews that mention danger, such as a battery catching fire, for less than one cent a product
- [**Vigil**](https://github.com/sathesfaction07/vigil): spots listings that break the rules in eight languages, explains why, and leaves the decision to a person
- [**Tells**](https://github.com/sathesfaction07/tells): catches sellers who get a product approved, then swap the photos
- [**Lookalike**](https://github.com/sathesfaction07/lookalike): finds the same product photo used on different listings, even when cropped

**Checking them faster**

- [**Twinlane**](https://github.com/sathesfaction07/twinlane): checks product pages in bulk. By hand, 500 a day is more than 40 hours of clicking
- [**Certainty**](https://github.com/sathesfaction07/certainty): reads safety certificates, even phone photos, and lists what is missing for that type of product
- [**Docket**](https://github.com/sathesfaction07/docket): replaces a shared spreadsheet for tracking cases, so one person's note never silently wipes out another's
- [**Firstsight**](https://github.com/sathesfaction07/firstsight): collects search results across regions and remembers when each product first appeared
- [**Shelfwise**](https://github.com/sathesfaction07/shelfwise): compares products, prices and reviews, and recommends one for about half a cent

**Getting the rules right**

- [**AsOf**](https://github.com/sathesfaction07/asof): checks a product against the rules in force on a given date, and never reports "compliant" when nothing was checked
- [**Litmus**](https://github.com/sathesfaction07/litmus): finds where a written policy contradicts itself, before an AI is asked to follow it
- [**Polarity**](https://github.com/sathesfaction07/polarity): shows what each word in a complicated filter rule really does, and what an edit changed
- [**Deadletter**](https://github.com/sathesfaction07/deadletter): after a product recall, shows which customers you can't be sure were told

</details>

<details>
<summary><b>Insurance and paperwork</b> · 5 projects</summary>

Getting information out of forms, files and old systems, without losing any of it.

- [**Intake**](https://github.com/sathesfaction07/intake): reads claim forms, tracks each one to the end, and passes unclear ones to staff with the details filled in
- [**Turnstile**](https://github.com/sathesfaction07/turnstile): lets AI assistants use an old insurance system without seeing or changing what they shouldn't
- [**Headcount**](https://github.com/sathesfaction07/headcount): collects item codes from emails, pages and files, and says whether any are missing
- [**Shoehorn**](https://github.com/sathesfaction07/shoehorn): shows what is lost when a document is converted to another format
- [**Squint**](https://github.com/sathesfaction07/squint): reads distorted text in images, and offers its best few readings when it isn't certain

</details>

<details>
<summary><b>Staff questions and company knowledge</b> · 3 projects</summary>

Quick answers from your own documents, instead of waiting for the one person who knows.

- [**Clearance**](https://github.com/sathesfaction07/clearance): answers from the company handbook, using only the pages that person may read. It still needs work when people use their own words: 21 of 33 right
- [**Marginalia**](https://github.com/sathesfaction07/marginalia): answers questions about procedures while staff work, instead of a wait of up to a day for an expert
- [**Candor**](https://github.com/sathesfaction07/candor): says when it doesn't know, asks an expert, and can answer that question next time

</details>

<details>
<summary><b>Reports and decisions</b> · 9 projects</summary>

Numbers people can agree on, and a warning when a number isn't what it seems.

- [**Tally**](https://github.com/sathesfaction07/tally): answers questions about company figures, using one agreed meaning for each number
- [**Mirage**](https://github.com/sathesfaction07/mirage): "complaints tripled!" Checks whether they did, or whether the way they were counted changed
- [**Plimsoll**](https://github.com/sathesfaction07/plimsoll): tells you whether a sudden drop is a real problem. A simple fixed limit beat the advanced statistics here
- [**Kinship**](https://github.com/sathesfaction07/kinship): finds records about the same company when its name is spelled differently
- [**Denominator**](https://github.com/sathesfaction07/denominator): combines data from several sources, and says when some of it may be missing
- [**Parallax**](https://github.com/sathesfaction07/parallax): when two systems disagree, separates real conflicts from simple delays
- [**Doubletake**](https://github.com/sathesfaction07/doubletake): is 03/04/2026 in March or April? Works it out where it can, and says so where it can't
- [**Meridian**](https://github.com/sathesfaction07/meridian): puts events from 16 regions in the right order, despite time zones and clock changes
- [**Vintage**](https://github.com/sathesfaction07/vintage): shows how old the information on your screen could be

</details>

<details>
<summary><b>IT and AI teams</b> · 9 projects</summary>

Keeping systems running and up to date, and finding out whether an AI is as good as it claims.

- [**Upshift**](https://github.com/sathesfaction07/upshift): updates old programs, and counts an update only if everything that worked before still works
- [**Blueprint**](https://github.com/sathesfaction07/blueprint): builds a new assistant, its safety checks and its tests from one description
- [**Plumbline**](https://github.com/sathesfaction07/plumbline): checks whether an AI that says "95% sure" is right that often. In its test, it was right 83% of the time
- [**Errorbar**](https://github.com/sathesfaction07/errorbar): shows whether a new AI version is really better or was just lucky in the test
- [**Echelon**](https://github.com/sathesfaction07/echelon): a team of AI assistants that share out work and check each other's, like staff and managers
- [**Ballast**](https://github.com/sathesfaction07/ballast): a large download that slows down before the computer runs out of room, and carries on after a stop
- [**Switchyard**](https://github.com/sathesfaction07/switchyard): runs many jobs at once without overloading the service they depend on
- [**Preflight**](https://github.com/sathesfaction07/preflight): checks how likely a program is to start before you start it
- [**Crossroads**](https://github.com/sathesfaction07/crossroads): guides to five common engineering decisions, with evidence for each option

</details>

**Built with** Google ADK, Gemini, Claude, AWS Bedrock and MCP · Python, SQL, JavaScript and FastAPI · BigQuery, Firestore and
PostgreSQL · Google Cloud, AWS, Docker, Kubernetes and Terraform
