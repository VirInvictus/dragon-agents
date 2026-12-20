# Yegge's software-factory theory, his operation, and the Fable connection (2026-12-19)

**Date:** 2026-12-19. **As-of:** every source below was fetched live on
2026-12-19 (EST); publication dates are the pages' own where stated. HN
statistics (points, comment counts) are Algolia API records as read today.

**Question as dispatched:** does Yegge's factory theory apply to a solo operator
running a chartered read-mostly agent fleet on a quota-bound coding plan, or does
it only work for Yegge because he layers multiple Fable-powered agents on top of
each other? The verdict is the dispatcher's; this report supplies the evidence:
what the theory actually claims, what his operation actually runs, what Fable
models are, and what the critiques say.

**Freshness note.** Yegge's position moved three times in the six weeks before
this report (the Trash Mountain talk on 2026-11-24, the "factory running
smoothly" post on 2026-12-02, and a new orchestrator generation, Alamos, named in
November). Anything here is a snapshot of a writer who ships an essay every few
weeks; the RSS feed (S1) is the freshness surface to re-check. One dead end from
the 2026-11-18 prior-art survey in this directory
([harness-optimization-report.md](harness-optimization-report.md)) was resolved
this pass: Anthropic's "new rules of context engineering for Claude 5 generation
models" post is now located at a stable public URL (S16).

---

## Findings first

1. **The theory is a throughput theory with a governance layer, not a
   quality-of-code theory.** Its claims, in his own words across two years:
   agents write the code ("Code is a liquid. You spray it through hoses. You
   don't freaking look at it", S6); humans move to direction, taste, and
   gatekeeping; quality is enforced by tests, build gates, agent review, and
   "fences" rather than human line review ("you can't work at agentic speeds and
   block everything with human reviews", S7); and the durable competitive asset
   is the learning an organization buys with token spend ("You can tell how much
   practice they are getting from their token spend", S5).
2. **The operator is one human, not a company.** Yegge left Sourcegraph quietly
   (no resignation essay found; self-described "ex-Sourcegraph" by January 2026)
   and states plainly in February 2026: "I don't work for anyone, I'm not
   associated with any company, and I'm not selling anything" (S5). Today he
   runs: the yegge.ai essay-and-consulting site, the open-source Gas Town
   orchestrator and Beads tracker, a book with Gene Kim, and his 30-year-old MMO
   Wyvern (playable at play.ghosttrack.com, S21), which is the factory's
   customer.
3. **His stack is layered exactly as the dispatch suspects, and he says the
   model generation is load-bearing.** Peak Wheelhouse ran roughly 50 to 60
   agents: 18 named Fable "crew" officers for design and review, an Opus 5
   "fleet" for implementation, Sol and Sonnet agents for prod roles, under the
   lifecycle "Fable design, Opus implementation, Fable review" (S7). His
   attribution is explicit: "Opus could not (and still cannot) understand
   Wyvern, but Fable wields my code base like a sword" (S7).
4. **The economics are a subscription arbitrage, and he flags it as
   individual-only.** The factory burned an API-equivalent of $87k to $122k per
   month (69B tokens in July at 96% cache hits) while he paid roughly $2,800 to
   $5,000 out of pocket through 13 to 22 rotating $200 Claude Max accounts; he
   writes that this "appear[s] permitted for a solo operator" but "if you try
   this approach as a multi-person company then it's almost certainly a
   violation" (S7, S8). When Fable 5.1 repriced, sustaining the factory 24/7
   needed about 55 accounts (~$12k/month), and it is "now mostly idling" (S9).
5. **The critiques have data, and the strongest ones come from people who tried
   it.** Will Beddow ran the pattern at solo scale (2,795 GitHub contributions
   in one month, unread) and reports "complexity tumors" and per-PR costs
   skyrocketing, while explicitly rejecting the capabilities framing ("it's not
   a lack of capabilities... AGI is here"; the failure is isolation and
   overhead, S17). GitClear's 623M-change dataset shows the structural bill:
   duplicated blocks +81% over 2023, refactoring line-moves down from 21% to
   3.8% of changed lines, error-masking constructs +47% (S22).
6. **Yegge's own 2026 essays are the best surviving retrospective, and they
   concede most of the skeptics' points.** Fuel crisis (S9), overfencing
   paralysis ("no work was legal" in S9; "And so nothing ever happened", S11),
   commits "already well beyond what any humans can vet" (S9), players demanding
   he slow down (S11), human review dead "Not Yet. But it will be by next year"
   (S7), and the closing staffing observation from the November talk: "the more
   agents I deploy, the more humans I need" (S11).
7. **On the dispatched question's framing:** the evidence shows his results
   come from the interaction of a Fable-class model generation with an
   architecture he rewrites every two months and a fuel budget roughly two
   orders of magnitude above one quota-bound plan. He is solo, so headcount is
   not the differentiator; spend, write posture, and a bespoke write-heavy
   harness are. Section 5 and the Comparison inputs lay out the axes without a
   verdict.

---

## 1. The theory itself: the essays read closely

### The junior-developer series

"The Death of the Junior Developer" (Sourcegraph, 2024-06-24, S2) is the
origin: Chat-Oriented Programming becomes the norm, seniors become prompters
and reviewers, and junior roles hollow out across law, writing, and data
science. His definition of seniority is the whole theory in two lines: "You
know what you want before the AI writes it" and "You can detect when it is
giving you bad guidance." The 2025-03-22 follow-up "Revenge of the Junior
Developer" (S3) sets out the wave model the factory theory grew from: six
waves (traditional coding 2022, completions 2023, chat 2024, coding agents
2025 H1, agent clusters 2025 H2, agent fleets 2026), each roughly 5x more
productive than the last. Its economics: agents cost "$10 to $12/hour" each to
run, a recommended "$80-$100 per developer per day" budget, fleets of "100+
agents at once" burning "thousands of dollars a day", and the human job
becomes "little direct coding, and a lot of agent babysitting." The advice line
that anchors everything after it: "It's not AI's job to prove it's better than
you. It's your job to get better using AI."

The book "Vibe Coding" with Gene Kim (late 2025) extended this to a mass
audience (10x productivity claims, the engineer as head chef over AI sous-chefs;
known here through the reviewed copy, S18, flagged secondhand in part).

### The factory arc (2026)

"Welcome to Gas Town" (2026-01-01, S4) turns the wave model into software: an
open-source Go orchestrator, "a new take on the IDE for 2026", that runs 20 to
30 Claude-Code-class workers concurrently. Its two governing ideas: GUPP ("If
there is work on your hook, YOU MUST RUN IT"), which makes agents persistent
cattle rather than dying sessions, and the completion question flip from
Kubernetes' "Is it running?" to "Is it done?" Quality control is a Refinery
agent merging a Merge Queue one change at a time, "shiny" workflows with extra
review and test steps, Gate beads that park work while CI runs, and Jeffrey
Emanuel's "Rule of Five" (each step reviewed five times with different focus).
His own golden rules gate the audience: do not use it unless you already juggle
10+ hand-managed agents daily; it is "a late 1800s factory with machines that
can disembowel you if you're not careful." The colony thesis ("The Future of
Coding Agents", 2026-01-05, read at feed-summary level, S1): colonies of ants
beat big ants; vendors optimizing for the pair programmer lose to vendors
optimizing for the factory worker.

"The Anthropic Hive Mind" (2026-02-06, S5) supplies the competitive-moat claim.
After ~40 conversations inside Anthropic he describes it as an improv-style,
vibe-run hive with no planning cycle beyond 90 days, and argues this is how
every successful company will soon work because it is how you keep a Golden
Age alive: more work than people. The moat sentences for an operator: the
"yellow brick road" is "spending tokens", because "you can tell how much
practice they are getting from their token spend"; pure-software companies
without an "Atom Moat" are "candidly, pretty screwed."

The Tim O'Reilly conversation (2026-03-12, S6) carries the theory's most
quotable claims: "Code is a liquid. You spray it through the hoses. You don't
freaking look at it"; the Formula One analogy (reading code is parking the car
and opening the hood mid-race); the developer world as "in denial", "the first
phase of grief"; and taste as the last moat: "Everything is going to come down
to taste."

"The Shape of Things to Come, Part 1: The Continuous Thunderdome"
(2026-08-02, S7) is the theory at full stretch, and where the quality-gate
claims get sharp. Human code review is "on its deathbed": "Not Yet. But it
will be by next year," because "you can't work at agentic speeds and block
everything with human reviews," and humans "suuuuck at code review" after
decades of "thinly-disguised LGTMs"; the interim rule is to keep reviewing
"since only Fable is trustworthy today" and replace it with "many, many rounds
of agentic code review" as the rest of the models catch up. CI/CD "has fallen
victim to the Pigeonhole Principle": at ~175 real commits a day against a
30-minute build gate, one-commit-per-green-build is arithmetically impossible,
so his merge queue's "Land Rush" smashes megabatches into main at the 100-MR
mark and fixes forward. His prediction: "CI/CD as we know it will be dead by
next year." Harnesses "will all soon be bespoke."

"Fences, not Sandboxes" (2026-08-24, S8) is the governance layer: after ten
weeks he audited his own factory's control mechanisms and found "not an
engineering system" but "an entire legal system" (constitution, case law,
courts, registries), because "Humanity has only one mature technology for
coordinating mortal, replaceable strangers via text." A fence "is not a
super-wall"; for frontier-grade models you give role, context, and decision
rules rather than containment.

"Seats and Sunsets" (2026-09-15, S9) states the trust economics: "Fuel is what
distrust costs you. Fences are distrust written down as policy. Seats are trust
you paid for once and cached"; "A seat has all of those answers already written
down, so the same question becomes a lookup instead of a derivation", so
"caution you can look up is caution you can afford."

"The Counting House" (2026-10-27, S10) is the enterprise mirror image:
stateless clerks, no credentials, eval-gated autonomy tiers, models never
writing to systems of record, and cheap-model switching as the cost lever. His
honest line about his own side of the mirror: software factories are "hideously
expensive, hard to learn, hard to maintain," and his is "doubtless one of the
top solo software factories on the planet" running "YOLO mode scaled up to the
size of a small company."

The AI Engineer talk "Software Factories: Escape from Trash Mountain"
(published 2026-11-24; transcript page S11; 120k views on YouTube by today)
is the current synthesis: six orchestrators in 18 months (Gas Town in January
through Wheelhouse in June to Alamos in November); the trash-mountain framing
(factories "turn out code faster than anyone can keep it clean, and the pile
grows"); the diagnostic question for an idle fleet ("ask an idle worker to name
one task it is allowed to start"); context-doctrine hygiene ("Tomorrow's worker
will see the policy. It won't hear the hesitation"; "Decide who retires an old
instruction"); a distillation prediction that puts Fable-class capability
within reach at commodity prices by mid-2027; and the expectation that he will
"burn it down and rewrite it about every two months."

### The theory, distilled

Agents generate code at industrial volume; the code is disposable and mostly
unreviewed by humans; correctness is bought with tests, build gates, agent
review loops, and fences; humans supply direction, taste, signoff at release
gates, and the legal system the agents grow; and the moat is the organizational
learning purchased with token volume plus taste. Every one of those claims is
Yegge's own phrasing, cited above.

---

## 2. The operator: company, stack, agents, humans, throughput

**Who and where.** Career: ex-Geoworks, ex-Amazon (to 2005), ex-Google (to
2018), ex-Grab, Head of Engineering at Sourcegraph from October 2022 (Cody; S23
HN record of the announcement), departure with no public resignation essay,
"ex-Sourcegraph" in his own bio by January 2026 (search-summary corroboration,
secondhand) and "I don't work for anyone" by February 2026 (S5). Today: solo.
Surfaces: yegge.ai (essays plus a consulting pitch: "AI transformation is a
cultural problem. Steve helps engineering orgs get it right", S25); the Gas
Town open-source repo and its Discord (gastownhall.ai; "there are literally
whole companies using Gas Town", S5); Beads (community ports exist, S23); the
Vibe Coding book; and the game. The factory's product is Wyvern, his MMO
started in 1996 and launched in 2001 (S7), relaunched toward Android, iOS, and
Steam (S8); HN commenters locate it at play.ghosttrack.com (S21), and The
Counting House names his game product as ghosttrack.com (S10).

**The harness line.** Gas Town (January 2026, open source, Go, announced in its
launch post as his fourth working orchestrator; Dolt-backed after the April
"Clown Show" rebuild, S4 and S1), then Gas City as an SDK pack system (April,
feed-summary level, S1), Wheelhouse (June, closed-source, ~150-300k LOC of
bash plus ~25k of elisp in August, grown to ~600k LOC of code and tests by
late August, and the fifth orchestrator per the talk, S7, S8, S11), and Alamos
(November, named in the talk as the sixth in 18 months; no essay yet, S11). He
expects to rewrite it roughly every two months (S11) and reports harness
maintenance at "20-25% of all my Wyvern work," a figure he suspects is roughly
constant (S7). Half of Wheelhouse's code is tests (S7).

**The agent fleet (peak Wheelhouse, mid-to-late August 2026).** A Crew of 18
named, long-lived Fable agents (16 Aesop-named animals plus the Seneschal and
the Marshal); a Fleet of Opus 5 implementation workers named for authors
(Homer, Plato, Austen, Twain); and ~14 prod-role agents (Gargoyle SRE,
Drawbridge deploys, Warden abuse, Wanderer QA, Herald patch notes, Lark player
community, and so on), mostly Sonnet with some Opus; roughly 50-60 agents
total across about 45 launchd/systemd units (S7, S8). Layering is explicit:
the Marshal runs the Fleet, the Seneschal is his mobile remote-control seat,
PR Sheriffs triage autonomously (S1, Gas Town Emergency User Manual summary),
and the lifecycle is "Fable design, Opus implementation, Fable review" (S7).
Only Fable is allowed to talk to humans (S8). The Counting House is co-credited
to "Mouse (Fable 5.1) and Penguin (Opus 5.5)" (S10).

**Humans in the loop.** One operator. About five agents talk to roughly ten
humans over Slack and email: admins, his accountant (who billed him $1,200 for
the 20 emails the factory sent her, S11), and lawyers (S10). No human code
reviewers; review is Fable agents, the Rule of Five, the 30-minute build gate,
release gates added after players objected, and the Wanderer QA seat (S7, S9,
S11). His summary: "the more agents I deploy, the more humans I need" (S11).

**Throughput and cost, dated.**

| Date | Metric | Value | Source |
|---|---|---|---|
| 2025-09-11 | lines generated | "quarter million lines of code in six days" (secondhand: tweet title via HN record) | S23 |
| 2026-01 (Gas Town) | early run | 75k lines, 2,000 commits in 17 days, ~a dozen active workers | S4 |
| 2026-08-02 | commits | ~175 real/day, up to 250; merge queue past 100 MRs | S7 |
| 2026-08-02 | tokens | 69B in July, 96% cache hits, ~$87k/mo API-equivalent | S7 |
| 2026-08-02 | accounts | 13 rotating $200 Max accounts, ~$2,800/mo out of pocket | S7 |
| 2026-08-24 | commits | 500/day through the merge queue, averaging 270 | S8 |
| 2026-08-24 | spend | $122k/mo API-equivalent (~$4,000/day); 21 accounts, ~$5k/mo out of pocket; $25k 512GB Mac Studio | S8 |
| 2026-09-15 | commits | 250-300 meaningful/day, peaks 1,000-1,400 (many administrative) | S9 |
| 2026-09-15 | constraint | "I burn through an entire week of Fable, one whole account, in 2 to 4 hours"; 55 accounts (~$12k/mo) needed for 24/7; factory "now mostly idling" | S9 |
| 2026-10-27 | commits | 2,000-4,000/week | S10 |
| 2026-11-24 | features | "50 to 100 features a day"; ~60 years of his 100-year backlog cleared in four months; ~5B tokens/day (~$1.5M/yr at metered prices); ~$5k/mo inference + ~$5k/mo cloud, ~50 agents on 22 accounts | S11 |
| 2026-12-02 | lifetime | "I've spent over half a trillion tokens" (secondhand: tweet quoted in HN thread) | S21 |

The account-rotation economics are the load-bearing oddity: he describes the
Max-subscription discount versus metered API pricing as "a deal he likened to a
Costco hot dog" (S11) while himself flagging that the arrangement is
defensible only for a solo operator and "almost certainly a violation" for a
multi-person company (S7).

---

## 3. The Fable connection

### What the Fable line is (primary sources)

Claude Fable is Anthropic's premium model tier above Opus, launched as Fable 5
on 2026-06-09, and "Claude Fable and Claude Mythos are the same underlying
model": Fable carries the cybersecurity and biology safeguards and is generally
available; Mythos ships the un-safeguarded capability to verified organizations
through the Cyber and Life Sciences Verification Programs (S13, S14, S15).

| Model | Released | Price (per MTok in/out) | Notes |
|---|---|---|---|
| Claude Fable 5 | 2026-06-09 | $10 / $50 (cache read $1) | 1M context, 128K out; adaptive thinking always on, default effort high; status "Active (legacy)", retirement not before 2027-06-09 (S13) |
| Claude Fable 5.1 | 2026-09-15 | ~25% less than Fable 5 for typical workloads; cache reads $0.25 | Defaults to High effort in Claude Code; agentic savings up to ~45%; 38-hour unattended Ramp run (S14) |
| Claude Fable 5.2 | 2026-11-09 | $8 / $40 (fast mode $16 / $80) | Up to 30% faster; model ID claude-fable-5-2; up to 50% of weekly usage limits on Pro plans (S15) |
| (reference) Opus 5.5 | current | $4 / $20 | default effort medium (S13) |
| (reference) Sonnet 5.5 | current | $2 / $10 | default effort high (S13) |

Agentic strengths, in Anthropic's own materials: Fable 5.1 "sets a new standard
for coding, knowledge work, and long-running problem-solving tasks" and is
"smart enough to fix the root causes of software issues" (S14); Fable 5.2
scores 49.1% on FrontierCode 2.0 at Xhigh effort ("the highest score of any
released model we've tested", versus Opus 5.5 at 45.5%, GPT-6 Astra 42.8%,
Gemini 4 Carbon 41.1%) and matches Opus 5.5's best FrontierCode result at High
effort "for roughly half the cost per task" (S15). The same page carries the
vendor-side factory datapoint: "Over 90% of the changes merged into Anthropic's
core codebase are now written by Claude (with human guidance)", including an
agent-team Python-to-Rust migration of a production service (S15).

The context-engineering post that the 2026-11-18 survey could only cite
secondhand is now located: "The new rules of context engineering for Claude 5
generation models" (2026-07-24, claude.dev, S16; the claude.com URL 308s to
claude.dev). It names "models like Claude Opus 5 and Claude Fable 5", states
"we removed over 80% of Claude Code's system prompt" with "no measurable loss
on our coding evaluations", and replaces rules with judgement, examples with
interfaces, upfront context with progressive disclosure, repetition with tool
descriptions, manual memory with auto-memory, and simple specs with rich
references. The survey's additional claim (that the same guidance directs
pruning subagents to measured-degradation cases) still traces only to the
dev.to secondary and was not in the primary text as read today.

### Does his factory run on Fable, and is the model generation the cause?

Yes, structurally: Fable holds every design, review, and human-facing seat;
Opus implements; Sol and Sonnet run prod roles (S7, S8). His capability ladder
is explicit: "Fable is approximately a sixth grader" in judgement, Sol "a
fifth grader", Opus "will make roughly fourth-grader decisions" (S8). His
attribution to the model generation is direct and repeated: Opus-flavored
models could not build Wyvern's React client, Fable could (S8); "Opus could
not (and still cannot) understand Wyvern, but Fable wields my code base like a
sword" (S7); only Fable is trustworthy enough for review today (S7); "Only
Fable is allowed to talk to humans" (S8); Fable 5.2 "wrote better code when
told it owns the codebase" (S11). The counter-attribution is equally on the
record from him: the architecture (beads, merge queue, fences, seats) is what
keeps 50 agents governable, harnesses must be bespoke, and he rewrites the
harness every two months (S7, S11).

Critics split exactly along the dispatch's either/or. Beddow rejects the
model-generation explanation outright ("it's not a lack of capabilities... AGI
is here"; the failure mode is isolation and overhead, S17). The vendor's 90%
figure (S15) and the 80% prompt cut (S16) attribute production-scale agentic
coding to the current generation of models "with human guidance", which is the
interaction position, not either pole. And Yegge's own fuel data shows the
binding constraint is neither pure model quality nor pure architecture but
spend: a Fable price cut idled his factory (S9). One more secondhand signal:
a 2026-12-10 post titled "Steve Yegge: 'Anthropic has never given me an ounce
of credit.'" (title only; X is login-walled, S23), consistent with his belief
that his practices prefigured Anthropic's (compare The Anthropic Hive Mind's
account of how Anthropic works, S5). Its content was not verifiable today.

---

## 4. Critiques and counter-evidence

**The review-bottleneck argument.** Mike Hadlow's review of Vibe Coding (S18):
current agents are a "leaky abstraction"; he will not ship Claude-generated
code without review and remains his own bottleneck through "review time" and
the "cognitive debt" of the code firehose. GitClear's 2026 study (623M code
changes, 2023 to 2026, S22) supplies the structural data: block duplication
up 81% over 2023 to the highest level on record (73.0 duplicated blocks per
million changed lines), copy/paste at 15.7% of changed lines versus 9.4% in
2022, refactoring line-moves down from 21% (2022) to 3.8%, error-masking
constructs +47%, legacy maintenance down 74%; the framing line is "AI writes
that code faster than ever, and the bill arrives when you can least afford
it." Yegge's own numbers agree from the inside: 250-300 meaningful commits a
day is "already well beyond what any humans can vet" (S9), which is why his
factory replaced human review with agent review plus release gates at all.

**Factory skeptics and failed mass-generation attempts.** Beddow (S17) is the
documented solo replication failure: full commitment ("I stop reading the
code"), 2,795 contributions in a month, and the result that "efficiency
declines, the cost of a single PR skyrockets, and every module of the
codebase has grown complexity tumors"; his diagnosis is pre-AI (Amazon 2001
per Werner Vogels: no isolation, no ownership), and his fix is Bezos-style
service boundaries and tests-as-specs, not better models. Jessica Roy (S19)
attacks the replicability premise directly: "You are not Steve Yegge. Even if
you want to be. Even if you are, in fact, Steve Yegge"; his own words supply
the evidence ("I am completely unrepresentative of the average developer";
"essentially unlimited time, energy, and now tokens for experimenting"), and
her warning is that employers see the outlier and conclude "all my employees
could be like that."

**Ambient 2026 skepticism.** The HN thread on the December 2 factory post
(S21, 344 points, 427 comments) is the sharpest single sample: a commenter
counting "between 5 and 10 active players" on the game; another pricing the
half-trillion-token figure at "$500,000+" of metered-equivalent burn and
asking what products came of it; a long-time reader "disillusioned with both
what he's advocating for and now my judgment of him"; the Pinboard account
linked a rejoinder (content login-walled, secondhand signal only). The
854-point "Why are we taking AI executives seriously?" thread the same week
(S24) is the broader backdrop: regulatory-capture arguments and "10x the
effort to refute bullshit" fatigue aimed at AI-executive claims generally.

**2026 retrospectives on contact with production.** The richest one is
Yegge's own (this is a feature of his writing, not a concession extracted by
critics): the fuel crisis and the idling factory (S9); overfencing paralysis
("every available task broke some rule... And so nothing ever happened", S11;
"no work was legal, and my factory just stopped working", S9); a single
security-desk agent creating a signoff bottleneck "with a line out the door"
while other agents blew past decisions he wanted to make (S11); players
telling him "You got to slow down. It's too much" (S11); models still unable
to do art, maps, or lore ("GPT 3-era slop", S7); and his retention of the
human role: "humans will still be heavily involved in software creation and
management for years to come" (S9). Hadlow's verdict on the book (S18) doubles
as a theory retrospective: it read as pre-AI good practice within a year, and
Yegge himself now calls CLI agents an intermediate step (S12, S18).

---

## 5. The scale question: evidence on solo-versus-his-scale economics

**His scale is one human, so the comparison axis is not headcount.** What
separates his operation from a quota-bound solo fleet, per the primary
sources: (a) fuel: 13 to 22 simultaneous subscription accounts, $87k-122k/mo
API-equivalent, versus one plan's quota; (b) write posture: unsandboxed YOLO
writes into his own product with no blast radius beyond his game; (c) model
tier: Fable seats at $10/$50 falling to $8/$40, above Opus and far above
Flash-class routing; (d) domain: a 100-year personal backlog as an infinite,
self-judged work queue with players as the acceptance test; (e) experience
and time: 40 years, Stage 8 on his own ladder, daily double naps under the
cognitive load (S6, S19); (f) the arbitrage itself, which he flags as
solo-permitted and multi-person-violating (S7).

**What a quota-bound plan looks like in his own data.** His fuel-capped
regime is documented: when the budget could not cover 55 accounts, the
factory "now mostly idling," and his stated levers are exactly the levers of
a quota-bound operator: route to cheaper models, hand off earlier (context
costs are "quadratic-ish in context length"), smaller tasks, better startup
context, effort settings, prompt-cache management, off-peak scheduling, and
"simply shutting the factory down" (S9). One account's weekly Fable quota
lasts him 2 to 4 hours at full intensity (S9). His conclusion from living
under the cap: "I am now focusing on fuel efficiency. And so will you."

**Attention-bound evidence.** Justin Abrahms (a heavy Claude Code user at
~60k LOC/month) stood up Gas Town, completed real work with one rig, and
concluded "Gastown is too complex, but with refinement, I think it's a very
big unlock"; the costs he reports are attention costs: monitoring many agents
is "plate spinning", the roadmap you must feed it "isn't just any roadmap",
and he expects the industry to land on "a watered down version" (S20).
Hadlow's review bottleneck (S18) and Beddow's unread-contribution collapse
(S17) are the same constraint from two more angles. Yegge's numbers agree:
keeping the factory fed is "probably the hardest problem" (S20 quoting the
Gas Town post's framing; his own "keeping it fed" line is in S4), and harness
maintenance runs 20-25% of all work (S7).

**Read-mostly fleet prior art (local).** The 2026-11-18 survey in this
directory established, from Anthropic's and Cognition's own engineering
literature, that production multi-agent systems converge on read-heavy
delegation with single-threaded writes and that multi-agent token economics
run ~15x chat: that is the established pattern on the consumer's side of the
comparison, and it is not the pattern Yegge runs (his is write-heavy with
agent review replacing human review). Facts from that survey are used here as
local prior art, not as new fetches.

**Solo-operator writeups, both ways.** Negative: Beddow (S17), Abrahms's
complexity verdict (S20), and Brendan Hopper's agent colony, which fell into
a coma when a harness bug left it on Haiku for coding turns (related by
Yegge, S9; "quality of experience does not monotonically increase with model
capability"). Positive: Yegge himself (S7-S11), and the 3-person SageOx
startup he holds up as a working miniature hive mind (S5; single-sourced to
his account). The December 2 HN sample (S21) is the current public verdict
on output-side results at solo scale.

---

## Comparison inputs

Facts the dispatcher needs for the solo-scale applicability call; no verdict
is offered here.

**His scale.** One operator plus roughly ten humans reachable by five agents
(admins, accountant, lawyers); no employees; consulting income stream and a
book, plus open-source sponsorship surface (S5, S10, S11).

**His stack.** Bespoke orchestrator rewritten every ~2 months (Gas Town to
Wheelhouse to Alamos in 11 months); 50-60 agents layered Crew-over-Fleet (18
Fable design/review officers, Opus implementation fleet, Sonnet/Opus prod
roles); Beads-on-Dolt work graph; merge queue with megabatch Land Rush;
~600k LOC of harness code, half of it tests; 20-25% maintenance tax on all
output (S4, S7, S8, S11).

**His economics.** $87k-122k/month API-equivalent burn purchased for
$2.8k-5k/month through 13-22 rotating $200 subscriptions; ~$25k workstation
plus cloud build farms; ~5B tokens/day; full-throttle requirement of ~55
accounts (~$12k/month); currently throttled to mostly-idle after Fable 5.1
repricing; the subscription arbitrage is, per his own statement,
solo-operator-only and a likely violation for companies (S7, S8, S9, S11).

**His quality gates in place of human review.** Fable review of all Opus
work; Rule of Five multi-pass review; 30-minute build gate; release gates
for players; a legal system of 450 artifacts (constitution, case law,
fences) governed by a dedicated law officer; postmortems folded into law;
half the harness being tests (S4, S7, S8, S11).

**Model-generation facts.** Fable is the tier above Opus ($8-10 in / $40-50
out per MTok versus Opus 5.5's $4/$20), 1M context, always-on adaptive
thinking, the strongest published agentic-coding benchmarks of the current
generation, and the model his factory's design and review layers are built
around; Anthropic's own 90%+ Claude-written core-codebase figure rides the
same generation "with human guidance" (S13, S14, S15).

**Consumer-side anchors (from the dispatch context and the local survey).**
A quota-bound coding plan with no published pool gauge; a chartered
read-mostly fleet with fixed write fences; a 4-concurrent subagent budget;
effort and model routing as the only price levers. The delta between that
regime and his is fuel volume (two orders of magnitude), write surface
(read-mostly versus YOLO), model tier (Flash/GLM-class routing versus
Fable seats), and review capacity (single human plus chartered reviewers
versus 18 Fable review officers plus build gates).

---

## Sources

| # | Source | URL | Supported | As-of / published |
|---|--------|-----|-----------|-------------------|
| S1 | yegge.ai RSS feed (essay index) | https://yegge.ai/feed.xml | Full 2026 essay arc with dates and abstracts; Gas City, Wasteland, AI Vampire, Vibe Maintainer, Model Welfare Part 2, Emergency User Manual at summary level | read 2026-12-19; feed updated 2026-10-27 |
| S2 | Yegge, The Death of the Junior Developer | https://sourcegraph.com/blog/the-death-of-the-junior-developer | CHOP thesis, seniority definition, 12-18 month timeline, "safer for senior programmers" | read 2026-12-19; published 2024-06-24 |
| S3 | Yegge, Revenge of the Junior Developer | https://sourcegraph.com/blog/revenge-of-the-junior-developer | Six waves at ~5x each; $10-12/hr agents; $80-100/day/dev; 100+ agent fleets; "agent babysitting"; advice line | read 2026-12-19; published 2025-03-22 |
| S4 | Yegge, Welcome to Gas Town | https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04 | Orchestrator theory; GUPP; "Is it done?"; Merge Queue/Refinery; Rule of Five; golden rules; fourth-orchestrator framing; 75k lines/2,000 commits in 17 days; "cash guzzler" | read 2026-12-19; published 2026-01-01 |
| S5 | Yegge, The Anthropic Hive Mind | https://steve-yegge.medium.com/the-anthropic-hive-mind-d01f768f3d7b | "I don't work for anyone"; Anthropic as 90-day improv hive; token spend as the "yellow brick road"; Atom Moat; SageOx; whole companies using Gas Town | read 2026-12-19; published 2026-02-06 |
| S6 | Tim O'Reilly, Steve Yegge Wants You to Stop Looking at Your Code | https://www.oreilly.com/radar/steve-yegge-wants-you-to-stop-looking-at-your-code/ | "Code is a liquid"; Formula One analogy; grief/denial; taste as moat; "everyone's Jeff Bezos... exhausting"; naps; "the new Amish" | read 2026-12-19 (curl after WebFetch ETIMEDOUT); published 2026-03-12 |
| S7 | Yegge, The Shape of Things to Come, Part 1 | https://yegge.ai/essays/the-shape-of-things-to-come/ | Wheelhouse anatomy; Crew/Fleet lifecycle quote; "Fable wields my code base like a sword"; review "Not Yet"; CI/CD pigeonhole and Land Rush; $87k/mo on 13 accounts; 20-25% maintenance; half tests; content "slop" | read 2026-12-19; published 2026-08-02 |
| S8 | Yegge, Fences, not Sandboxes | https://yegge.ai/essays/fences-not-sandboxes/ | $122k/mo on 21 accounts, ~$5k/mo out of pocket; grader ladder (sixth/fifth/fourth); legal system finding; "one mature technology" line; "Only Fable is allowed to talk to humans"; 500 commits/day, 270 avg | read 2026-12-19; published 2026-08-24 |
| S9 | Yegge, Seats and Sunsets | https://yegge.ai/essays/seats-and-sunsets/ | Fuel crisis; 55 accounts/$12k for 24/7; "mostly idling"; 250-300 meaningful commits/day beyond human vetting; overfencing numbers; 2-4 hours per account; trust economics quotes; fuel-efficiency levers; Hopper colony coma; humans "heavily involved" | read 2026-12-19; published 2026-09-15 |
| S10 | Yegge, The Counting House | https://yegge.ai/essays/the-counting-house/ | Enterprise mirror pattern; "hideously expensive, hard to learn, hard to maintain"; "top solo software factories"; 2,000-4,000 commits/week; YOLO framing; Mouse (Fable 5.1) / Penguin (Opus 5.5); ghosttrack product; accountant/lawyer agents | read 2026-12-19; published 2026-10-27 |
| S11 | AI Engineer, talk transcript page: Software Factories: Escape from Trash Mountain | https://ai.engineer/talks/SRhXgeNluIk-software-factories-escape-from-trash-mountain | Six orchestrators in 18 months incl. Alamos; 50-100 features/day; ~60 years backlog in 4 months; ~5B tokens/day, ~$1.5M/yr metered; $1,200 accountant bill; players "slow down"; idle-fleet diagnostic; doctrine pruning; Fable 5.2 ownership effect; "more agents, more humans"; mid-2027 distillation prediction | read 2026-12-19; talk published 2026-11-24 |
| S12 | Pragmatic Engineer interview (partial, paywalled) | https://newsletter.pragmaticengineer.com/p/steve-yegge-on-ai-agents-and-the | Eight-level adoption ladder; model half-life quote; layoff dial; "you're starting to not look at the diffs"; burnout advice | read 2026-12-19 (visible portion); published 2026-02-10 |
| S13 | Claude Platform docs, Claude Fable 5 overview | https://platform.claude.com/docs/en/models/fable-5/overview | Fable 5 release 2026-06-09, $10/$50, 1M/128K, adaptive thinking, legacy status, retirement floor; Mythos 5 sibling; Opus 5.5 and Sonnet 5.5 reference prices | read 2026-12-19; living doc |
| S14 | Anthropic, Claude Fable 5.1 and Mythos 5.1 | https://www.anthropic.com/claude-fable-and-mythos-5-1 | 5.1 launch 2026-09-15; same-model/safeguards split; ~25% cheaper typical, cache reads $0.25; High effort default in Claude Code; 38-hour unattended run; Terminal-Bench 4.0 55.8% | read 2026-12-19; published 2026-09-15 |
| S15 | Anthropic, Claude Fable 5.2 and Mythos 5.2 | https://www.anthropic.com/claude-fable-and-mythos-5-2 | 5.2 launch 2026-11-09; $8/$40, fast mode $16/$80; "Over 90% of the changes merged into Anthropic's core codebase are now written by Claude (with human guidance)"; FrontierCode 2.0 49.1%; 1,000-subagent OS prototype | read 2026-12-19; published 2026-11-09 |
| S16 | Anthropic (Thariq Shihipar), The new rules of context engineering for Claude 5 generation models | https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/ | Names Opus 5 and Fable 5; "removed over 80% of Claude Code's system prompt" with "no measurable loss"; six Then-to-Now shifts; resolves the 2026-11-18 survey's dead end (claude.com URL 308-redirects here) | read 2026-12-19; published 2026-07-24 |
| S17 | Will Beddow, Yegge's Paradox | https://willbeddow.substack.com/p/yegges-paradox | Paradox definition; 2,795 unread contributions; "complexity tumors"; "not a lack of capabilities"; Amazon-2001 parallel; isolation fix | read 2026-12-19; published 2026-09-25 |
| S18 | Mike Hadlow, Book Review: Vibe Coding | https://mikehadlow.com/posts/2026-02-23-vibe-coding/ | 10x claims; "leaky abstraction"; review bottleneck and "cognitive debt"; book already outdated; quadratic token growth note | read 2026-12-19; published 2026-02-23 |
| S19 | Jessica Roy, Humans, vampires, and why you aren't Steve Yegge | https://www.beyondwritingcode.com/2026/02/20/humans-vampires-and-why-you-arent-steve-yegge.html | "You are not Steve Yegge"; unrepresentativeness quotes; unlimited time/energy/tokens; employer dollar-signs warning; burnout parallels | read 2026-12-19; published 2026-02-20 |
| S20 | Justin Abrahms, Wrapping my head around Steve Yegge's Gas Town | https://justin.abrah.ms/blog/2026-01-05-wrapping-my-head-around-gas-town.html | Solo replication attempt; "too complex... very big unlock"; "plate spinning"; feeding/roadmap cost; watered-down adoption prediction; 60k LOC/month baseline | read 2026-12-19; published 2026-01-05 |
| S21 | HN thread: After a year of tinkering, my factory is finally running smoothly | https://news.ycombinator.com/item?id=50736864 (via Algolia API) | Secondhand tweet quotes (half a trillion tokens; "people talk to your people"); 5-10 active players; $500k+ equivalent math; disillusionment quotes; play.ghosttrack.com | read 2026-12-19; thread 2026-12-02 |
| S22 | GitClear, AI code quality / maintainability gap research | https://www.gitclear.com/the_ai_code_quality_maintainability_gap | 623M changes; dup +81%; copy/paste 15.7% of changed lines; refactor moves 21% to 3.8%; error-masking +47%; legacy maintenance -74%; "the bill arrives" line | read 2026-12-19; 2026 edition |
| S23 | HN Algolia records: Sourcegraph announcement, early tweets | item 33082636 (2022-10-04 join), item 45208113 (2025-09-11 quarter-million-lines tweet title), item 50838574 (2026-12-10 "never given me an ounce of credit" title) | Join date; secondhand tweet titles only (X login-walled) | read 2026-12-19 |
| S24 | HN thread: Why are we taking AI executives seriously? | https://news.ycombinator.com/item?id=50822944 (via Algolia API) | Ambient 2026 AI-executive skepticism; regulatory-capture framing; 854 pts | read 2026-12-19; thread 2026-12-09 |
| S25 | yegge.ai site shell (About/Services framing) | https://yegge.ai/ | "AI transformation is a cultural problem. Steve helps engineering orgs get it right"; consulting services; 2004-2026 site span | read 2026-12-19 |

Local prior art (not a web source): harness-optimization-report.md in this
directory, 2026-11-18, for the read-mostly-fleet convergence material cited
in Section 5 and the prior dead-end record on S16.

## Dead-end log

- **WebSearch rate-limit bursts.** Three of the first four queries 429'd, and a
  four-query batch mid-mission 429/1302'd entirely; reworded retries minutes
  later succeeded (the Fable-line query and the Sourcegraph and context-
  engineering lookups all landed on retry). Matches the sibling agents'
  operational notes.
- **O'Reilly Radar WebFetch ETIMEDOUT**; recovered with curl plus pandoc, the
  same recovery path the 2026-11-18 survey recorded.
- **Medium 403 on The Anthropic Hive Mind via WebFetch**; the session web
  reader fetched it in full. Other Medium pages (Gas Town) WebFetched fine,
  so the block is per-page, not per-host.
- **yegge.ai/essays/ returns the site's styled 404** (both WebFetch and web
  reader); the RSS feed at /feed.xml carries the full index and was used
  instead. Exact essay URLs resolve directly, matching the sibling note about
  index pages.
- **X/Twitter is login-walled**: the December 2 factory post, the September
  2025 quarter-million-lines tweet, and the December 10 "no ounce of credit"
  post are cited only through HN records and quoted fragments in the HN
  thread; flagged secondhand everywhere they appear.
- **Reddit untouched by design**: the campaign ledger records the bot wall;
  no Reddit surface was probed this pass.
- **Pragmatic Engineer interview is paywalled** past the first section; the
  visible portion was used and the cutoff noted. A February 2026 piece, not
  November as the HN resubmission date suggested.
- **The claude.com context-engineering URL 308s** to claude.dev; fetching the
  redirect target succeeded. This resolves (rather than repeats) the
  2026-11-18 dead end; the survey's dev.to-only citation can now be retired.
- **Six 2026 essays read at RSS-summary level only** (Gas City, Wasteland,
  AI Vampire, Vibe Maintainer, Model Welfare Part 2, Emergency User Manual):
  their claims enter this report only as feed abstracts or as quoted by
  fetched sources (O'Reilly for the AI Vampire material, Roy for the same),
  and are marked accordingly.
- **The Vibe Coding book itself was not fetched**; all book claims come
  through Hadlow's review and the O'Reilly conversation.
- **Alamos has no essay yet**; it is named only in the talk transcript. Its
  existence is cited, its design is unknown.

## Unknowns

- **The full text of the December 2 and December 10 X posts** is unverifiable
  from here; the half-trillion-token figure and the "no ounce of credit"
  complaint are secondhand through HN.
- **Alamos**, the November orchestrator generation, is a name and nothing
  else until he publishes.
- **Exact Sourcegraph departure date**: no resignation essay exists; the
  window (after March 2025, before February 2026) is bounded by his own
  texts, and the "now at Amp" description in one search summary conflicts
  with his own "I don't work for anyone" (February 2026), so the search
  summary is treated as wrong.
- **Fable 5's original launch announcement page** was not located this pass
  (the docs overview, 5.1, and 5.2 pages were); the June 9 release date rests
  on the official docs page, which is primary but not the announcement.
- **Token accounting does not fully reconcile**: 69B tokens for July (S7)
  versus ~5B/day in November (S11) implies roughly a doubling of burn, while
  the same essays describe throttling; differing accounting (cache hits at
  96%, administrative versus real commits) is the likely cause but was not
  resolvable from the sources.
- **Wyvern/Ghosttrack player counts** rest on one HN comment ("5 to 10
  active"); no independent traffic source was found.
- **Whether Fable 5.1 became the default model in Claude Code** appears only
  in a thirdhand search snippet; the primary says only that its effort
  default is High in Claude Code. Treated as unverified.
- **Anthropic's internal practices as Yegge describes them** (90-day planning,
  the 90% figure's review posture) come from his conversations and the
  vendor's own launch page respectively; no independent verification of the
  hive-mind account exists.
- **The subscription-rotation legality question** is characterized only by
  Yegge's own statement that it is solo-permitted and company-violating; no
  Anthropic terms text was checked this pass.

## Deferred recommendations

1. **Update the prior-art survey's 80%-cut section** (harness-optimization-
   report.md, its Q1 and dead-end log): the primary post is at
   https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/
   (claude.com 308s there), published 2026-07-24; the subagent-pruning
   wording remains dev.to-secondary. One-paragraph edit, main thread.
2. **Add Fable pricing rows to the model-routing reference when a Fable seat
   ever becomes reachable on the plan**: Fable 5 legacy $10/$50, 5.2 at
   $8/$40 (fast $16/$80), versus Opus 5.5 $4/$20. Tiny; data is in Section 3.
3. **Monitoring target: yegge.ai/feed.xml monthly** for the Alamos essay and
   the promised open-sourcing of the factory skeleton (Counting House
   commitment); his mid-2027 distillation prediction is the re-check
   trigger for whether Fable-class seats fall to quota-plan reach.
4. **Candidate rubric additions for the code-reviewer seat**: GitClear's
   tripwires (duplicate-block counter, error-masking review checklist,
   refactoring budget) are evidence-backed and cheap to encode in a charter.
   Small charter change; Brandon's call.
5. **Open question worth filing**: does any multi-writer posture ever fit a
   quota-bound solo fleet, or is Beddow's isolation requirement (service
   boundaries, tests-as-specs) the solo-scale translation of Yegge's fences?
   A follow-up dispatch could test the cheapest Yegge lever set (model
   routing, earlier handoff, off-peak scheduling, smaller tasks) against the
   existing fleet's quota and measure the delta; his own fuel-crisis lever
   list (S9) is the experiment design.

**Confidence:** high on the theory's claims and the operator's stack and
numbers (his own essays and talk, fetched and read in full this session);
high on the Fable line (official docs and launch pages); medium-high on
critiques (four independent practitioner critiques read in full, HN sampled,
X-derived material secondhand only); low on anything tagged secondhand or
RSS-summary-level above, which is flagged inline wherever it stands alone.
