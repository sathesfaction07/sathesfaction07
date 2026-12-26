# Hi, I'm Sanket

I take AI and data tools that work in a demo and make them safe to use in a real business.

Many AI projects look finished when the demo goes well. Then they meet the company's old computer
systems, its own rules, and the question of who is allowed to see what. My projects are about that
stage: finding what would go wrong, fixing it, and measuring whether the fix worked.

There are three parts below:

1. **[Seven customer engagements](#seven-customer-engagements)**: larger projects, each built around
   one company's problem.
2. **[A tool for this kind of work](#a-tool-for-this-kind-of-work)**: a kit that gives the next
   engagement a head start.
3. **[Smaller projects](#smaller-projects)**: each answers one everyday business question.

## What is a forward deployed engineer?

Most software companies build one product and sell the same thing to everyone. A **forward
deployed engineer (FDE)** works alongside one customer instead. They learn how that business runs,
find out why the product doesn't work there yet, build the missing piece, and show that it works.

It is like buying a good kitchen. The factory makes the cabinets, but somebody still has to come to
your house, find the crooked wall and the pipe in the wrong place, and make it all fit.

**A problem needs an FDE when three things are true:**

| | In plain words |
|:--|:--|
| The tool works, but not here | The AI does well in a demo, then fails on this company's systems or rules |
| The cause is inside the company | An old system nobody can change, or rules about who may see what. Someone has to go in and find it |
| A mistake is expensive | Money, private data or customers are at stake, so "it seems to work" is not enough |

## Seven customer engagements

| Project | The problem, in one line | What happened |
|:--|:--|:--|
| [**Handoff**](#handoff) | An AI customer-service assistant gave refunds without checking who was asking | In a test with 32 simulated customers, handled 29 correctly, up from 15 |
| [**Turnstile**](#turnstile) | An insurer's teams wanted AI to use a 15-year-old system that breaks easily | Stopped 16 of 16 attacks and let all 5 normal tasks through |
| [**Intake**](#intake) | Insurance claim forms were being lost, or filed twice | In a test with constant breakdowns, all 100 documents were accounted for, none handled twice |
| [**Clearance**](#clearance) | A company's AI assistant showed staff confidential pages | No confidential page shown in about 29,000 test searches |
| [**Upshift**](#upshift) | Old software needs updating and nobody has the time | 11 of 22 real programs updated: 10 by the AI, 1 by a standard tool |
| [**Tally**](#tally) | Managers ask for the same number and get different answers | Answered 45 of 46 questions correctly, against 8 for an AI left to work it out alone |
| [**Holdout**](#holdout) | Staff keep rewording an AI assistant's instructions, and nobody knows if it got better | One of three new versions was good enough to use. The best automatic one scored 91%, but made up rules |

**What is real and what is not.** The customers are invented, based on common situations. I played
both sides: I set up the customer's problem and then solved it. The software is real, and so are the
test results. The data is either public (real support chats, scanned forms, a company handbook) or
made up. Nothing here has run inside a real company yet.

### Handoff

**An AI customer-service assistant that is safe to put in front of customers**

- **The problem.** An online shop built an AI assistant to handle refunds and returns. It impressed
  everyone in the demo. With real conversations, it refunded people before checking the order was
  theirs, got return dates wrong, and could pay the same refund twice.
- **Why it matters.** Each of those mistakes gives money away or opens someone's account to a
  stranger.
- **Why it needs an FDE.** The shop's rules were only written in the AI's instructions, and an AI can
  ignore instructions. The shop's own order system didn't catch the mistakes either: it accepted 21
  of 58 refunds that were too large. That system couldn't be changed, so someone had to learn how it
  behaved and build the checks around it.
- **What I built.** A checkpoint between the AI and the shop's money. Before any refund, it confirms
  who the customer is and what the rules allow. If the rules say no, the refund can't happen,
  whatever the AI decides.
- **The result.** In a test with 32 simulated customers, it went from 15 handled correctly to 29. Two
  of the three failures refunded the wrong item, so I added a rule for that, and it didn't happen in
  the next 29. It also resisted all 16 attempts to trick it. Later I tried to beat it myself, and found two
  ways that those tests had missed: being refunded twice for one item, and changing another customer's
  account. Both are now closed.

**[Try to break it yourself](https://handoff-demo-29w3.onrender.com)** (the page can take a minute to wake up) ·
[See the project](https://github.com/sathesfaction07/handoff)

### Turnstile

**One safe door into an old system**

- **The problem.** Three teams at an insurance company wanted their AI assistants to look up policies
  and file claims. All of that lives in a 15-year-old system that nobody dares to change. The security
  team said no to all three.
- **Why it matters.** The security team was right. The system shows everyone's social security
  numbers, files a claim twice if a request is repeated, and stops working for the whole company
  when more than four requests arrive at once.
- **Why it needs an FDE.** Those weaknesses belong to this one system. No product on the shelf knows
  about them. Someone has to work with the system, find each weakness, and build protection for it.
- **What I built.** A single guarded door. Every AI assistant has to show who it is, sees only what
  its job needs, and must get a yes from a person before filing anything. The old system stays
  exactly as it was.
- **The result.** 16 of 16 attacks stopped, all 5 normal tasks still worked, and no claim was filed
  twice. This was tested with a scripted assistant, not yet with live customers.

[See the project](https://github.com/sathesfaction07/turnstile)

### Intake

**Every claim form handled once, and only once**

- **The problem.** An insurance team types claim forms into a computer by hand, from emails, scans and
  phone photos. After every storm the pile grows. An earlier attempt to automate it lost some forms
  and filed others twice, and nobody could say which.
- **Why it matters.** A lost form is a family waiting for money that isn't coming. A form filed twice
  may be paid twice.
- **Why it needs an FDE.** The team asked for "AI to read the forms". Looking at what had gone wrong
  showed a bigger need: never lose one. The AI also couldn't be trusted to know when it was unsure.
  It said it was almost certain about 94% of what it read, and was right about only 77% of that.
- **What I built.** A system that tracks each form from arrival to decision, carries on after a
  breakdown without repeating work, and passes uncertain forms to a person with the details already
  filled in.
- **The result.** I tested it with 100 documents and constant breakdowns. Every one was accounted
  for, and none was handled twice. On real scanned forms, the AI read 78% of the details exactly
  right, which is why a person still checks scans.

[See the project](https://github.com/sathesfaction07/intake)

### Clearance

**A company assistant that keeps secrets**

- **The problem.** A company built an AI assistant that answers staff questions from its internal
  documents. In testing, it told a support engineer about a confidential legal settlement. The launch
  was stopped.
- **Why it matters.** Pay, legal and personal information could reach anyone who asked the right
  question, even by accident.
- **Why it needs an FDE.** The obvious fix is to search everything and then remove the secret results.
  Measured here, that left people with missing results in 116 of 198 searches. The gaps also hinted
  that something was hidden. The right fix depends on who may read what in this company.
- **What I built.** An assistant that checks what you're allowed to read *before* it searches. For
  each person, the pages they can't open might as well not exist.
- **The result.** No confidential page was shown in test runs of about 29,000 searches or more, which
  repeat 66 questions as six different people. It refused all 23 questions about pages the person
  couldn't open. Its answers still need work: 30 of 33 were right when a question
  used the handbook's own words, but only 21 of 33 when people used theirs.

[See the project](https://github.com/sathesfaction07/clearance)

### Upshift

**Updating old software without breaking it**

- **The problem.** Programs are built on parts made by other people. When a part is replaced by a new
  version, every program using it has to be changed. A company with 40 such programs may have nobody
  free to do it.
- **Why it matters.** Old parts stop getting security fixes, and the longer the update waits, the
  harder it gets.
- **Why it needs an FDE.** This is the closest of the seven to ordinary engineering work. The FDE part is
  working out, for one company's programs, which can be updated safely by an AI, which need a person,
  and how anyone would know the difference.
- **What I built.** An AI that makes the change, with a strict referee. An update only counts if
  everything that worked before still works, and the AI can't alter the tests to make itself look good.
- **The result.** 11 of 22 real, public programs updated with no one's help: 1 by a standard tool, and
  10 more by the AI. When the AI gave up, its explanation was often wrong, so a person still needs
  to look.

[See the project](https://github.com/sathesfaction07/upshift)

### Tally

**One question, one right number**

- **The problem.** A manager asks, "What were our sales last quarter?" Two analysts give two different
  numbers. Both are sure. One counted cancelled orders and the other didn't.
- **Why it matters.** People make decisions on these numbers. An AI makes it worse, because it gives
  a wrong number in a confident sentence.
- **Why it needs an FDE.** The AI can't know what *this* company means by "sales", when its financial
  year starts, or which managers may see which regions. Someone has to sit down with the business,
  agree it, and build it in.
- **What I built.** An assistant that uses one agreed definition for each number. The AI works out what
  you're asking, but it never does the sums or types the figures itself. If a question is unclear, it
  asks.
- **The result.** 45 of 46 questions right. The same AI left to work it out alone got 8. Giving it the
  written definitions got it to 39, so agreeing what words mean was most of the gain.

[See the project](https://github.com/sathesfaction07/tally)

### Holdout

**Is the new version really better?**

- **The problem.** A power company has an AI assistant that answers questions about bills. It gets some
  wrong, so staff keep rewording its instructions. Each change fixes one question and may quietly
  break another.
- **Why it matters.** Some mistakes are serious. A customer who relies on powered medical equipment
  must be passed to a person, every time.
- **Why it needs an FDE.** Tools can now rewrite an assistant's instructions automatically. But a tool
  can't know what counts as a right answer for this company, or which mistakes are unacceptable.
  Someone has to work that out with its staff.
- **What I built.** A test nobody can prepare for. Some conversations are kept back from everyone who
  makes changes. A new version is used only if it does better on those, by more than luck, and breaks
  no safety rule.
- **The result.** The version fixed using the company's own handbook got 94% right, against 74% for the
  original. The best automatic rewrite scored 91% on the automatic check. Reading its replies brought
  that down to 69%, mostly because it told customers about rules that don't exist. The replies were
  read by an AI assistant that couldn't see which version wrote them. I then checked 20 of them myself
  and found a fault it had missed: customers who asked about an overdue bill were never told it was
  overdue. That is still to be fixed.

[See the project](https://github.com/sathesfaction07/holdout)

## A tool for this kind of work

### Blueprint

**A head start for the next AI assistant**

- **The problem.** Many companies want an AI assistant that can look things up and make changes for
  their staff or customers. Each one gets built from nothing, and the safety checks are easy to
  forget.
- **Why it matters.** A missing check can let one customer see or change another's records.
- **Who it's for.** Not the business itself, but the FDEs who build these assistants. It saves the
  repeated work, so their time goes on what is different about each customer.
- **What I built.** You describe in one file what the assistant may do, and for whom. The kit builds
  the assistant, its safety checks, and the tests that try to break them.
- **The result.** I tried it on two made-up businesses it wasn't designed for, a courier and a housing
  association. It fell short in ten ways, and in one of them a tenant could cancel another tenant's
  repair. All ten are fixed. In the latest tests with a real AI, all 66 conversations for those two
  businesses passed, and I found no wrong statement when I read them.

[See the project](https://github.com/sathesfaction07/blueprint)

## Smaller projects

These are not customer engagements. Each one takes an everyday question that is easy to answer
wrongly, and tries to answer it properly.

### "Can I trust what the AI just told me?"

- [**Candor**](https://github.com/sathesfaction07/candor): answers questions from company procedures,
  and says "I don't know, ask this person" when it isn't sure
- [**Plumbline**](https://github.com/sathesfaction07/plumbline): when an AI says it is 95% sure, checks
  whether it is really right 95% of the time
- [**Errorbar**](https://github.com/sathesfaction07/errorbar): tells you whether a new AI version is
  really better or just got lucky in the test
- [**Litmus**](https://github.com/sathesfaction07/litmus): before an AI checks product photos against
  the rules, checks that the rules make sense
- [**Echelon**](https://github.com/sathesfaction07/echelon): a team of AI assistants that share out
  work and check each other's, like staff and managers

### "Is this product or seller safe?"

- [**Smokesignal**](https://github.com/sathesfaction07/smokesignal): reads customer reviews to find the
  ones that mention danger, such as a battery catching fire
- [**Vigil**](https://github.com/sathesfaction07/vigil): spots product listings that break the rules, in
  several languages, and leaves the decision to a person
- [**Tells**](https://github.com/sathesfaction07/tells): catches sellers who get a listing approved and
  then quietly change it
- [**Lookalike**](https://github.com/sathesfaction07/lookalike): finds product photos that are the same
  or nearly the same
- [**Certainty**](https://github.com/sathesfaction07/certainty): reads safety certificates and checks
  they cover what that product needs
- [**AsOf**](https://github.com/sathesfaction07/asof): checks a product against the rules that applied on
  a given date, not just today's
- [**Deadletter**](https://github.com/sathesfaction07/deadletter): after a product recall, shows which
  customers you can't be sure were told

### "Is this number right?"

- [**Headcount**](https://github.com/sathesfaction07/headcount): "did we get all of them?", when
  collecting item codes from many places
- [**Denominator**](https://github.com/sathesfaction07/denominator): shows when records went missing
  while being copied from another system
- [**Mirage**](https://github.com/sathesfaction07/mirage): "complaints tripled!" Did they, or did more
  people start reporting them?
- [**Plimsoll**](https://github.com/sathesfaction07/plimsoll): when a number suddenly drops, works out
  whether something broke
- [**Parallax**](https://github.com/sathesfaction07/parallax): two systems disagree about the same item;
  explains why where it can
- [**Kinship**](https://github.com/sathesfaction07/kinship): works out which records are about the same
  company when the name is spelled differently

### "When did it really happen?"

- [**Doubletake**](https://github.com/sathesfaction07/doubletake): is `03/04/2026` in March or April?
  Finds out where it can, and asks where it can't
- [**Meridian**](https://github.com/sathesfaction07/meridian): puts events from 16 regions in the right
  order, despite time zones and clock changes
- [**Afterhours**](https://github.com/sathesfaction07/afterhours): "answered within four working hours"
  can still mean the customer waited 68 hours
- [**Vintage**](https://github.com/sathesfaction07/vintage): tells you how old the information on your
  screen really is

### "Can this take less time?"

- [**Docket**](https://github.com/sathesfaction07/docket): replaces a shared spreadsheet for tracking
  cases, so two people's changes don't overwrite each other
- [**Marginalia**](https://github.com/sathesfaction07/marginalia): answers staff questions about
  procedures in the browser, instead of waiting a day for an expert
- [**Inkgate**](https://github.com/sathesfaction07/inkgate): checks standard letters before they go out,
  so nobody receives "Hello {name}"
- [**Twinlane**](https://github.com/sathesfaction07/twinlane): checks hundreds of product pages that
  someone would otherwise open one by one
- [**Shelfwise**](https://github.com/sathesfaction07/shelfwise): compares products, prices and reviews
  and recommends one, for about half a cent
- [**Squint**](https://github.com/sathesfaction07/squint): reads distorted text in images

### For engineers

These solve problems behind the scenes, so the descriptions are more technical.

- [**Switchyard**](https://github.com/sathesfaction07/switchyard): runs many jobs at once without
  overloading the service they depend on
- [**Ballast**](https://github.com/sathesfaction07/ballast): a large download that slows itself down
  before the computer runs out of memory
- [**Firstsight**](https://github.com/sathesfaction07/firstsight): collects search results, resumes
  after a crash, and remembers when each item was first seen
- [**Preflight**](https://github.com/sathesfaction07/preflight): how sure can you be that a program will
  start before you start it?
- [**Polarity**](https://github.com/sathesfaction07/polarity): shows what each word in a complicated
  filter rule really does
- [**Shoehorn**](https://github.com/sathesfaction07/shoehorn): shows what gets lost when a document is
  converted to another format
- [**Crossroads**](https://github.com/sathesfaction07/crossroads): guides to five common engineering
  decisions, with the evidence for each option

Each project's own page has the technical detail: how it works, how it was tested, and what it
can't do. Every project's tests run automatically on Linux and Windows.
