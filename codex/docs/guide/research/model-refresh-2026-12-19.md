# OpenAI model catalog refresh for Codex

## Question as dispatched

Deep research on the OpenAI model catalog relevant to Codex CLI as of
2026-12-19, extending the December 5 model-evidence page: full catalog with
official names, statuses, and dates; per-model capabilities, context, output,
pricing, reasoning efforts, and text-form benchmarks; Codex CLI compatibility
and client floors; model and effort per job class as inputs to the routing
table; and what changed since 2026-12-05.

Date: 2026-12-19. As-of: all web sources fetched 2026-12-19 (EST); the local
catalog snapshot is stamped 2026-12-20T03:38Z, which is 2026-12-19 22:38 EST.

Freshness note: this catalog is moving weekly. GPT-6.3 Astra shipped eight
days before this writing, Codex CLI 0.179.0 shipped two days before, and the
GPT-5.6 retirement lands December 23, four days after. Treat every status
below as a 2026-12-19 reading, not a stable fact; the retirement dates are
the ones most likely to bite a reader who arrives late.

Summary of findings, up front:

1. GPT-6.3 Astra shipped 2026-12-11 and is the new flagship: same list price
   as GPT-6.2 Astra ($8/$40 per M tokens), a `persistent` reasoning level
   with a 24-hour budget, and the top spot on Vals AI Terminal-Bench 4.1
   (71.72%, independent board) and on OpenAI's own table (67.3%). It is the
   default model for new Codex chats on CLI 0.178.0+.
2. The December 5 page's model set survives, with two breaks: the
   `gpt-6.2-astra` fallback column is superseded by `gpt-6.3-astra`
   (identical pricing, better evidence), and the routing table's
   pixel-judge model `gpt-5.6-terra` retires 2026-12-23 with
   `gpt-6.1-terra` as the official successor.
3. The December 5 mystery of GPT-5.5 is closed: it retired from Codex for
   ChatGPT sign-in on 2026-10-14; the 0.143.0 catalog row was stale, exactly
   as the README suspected. The 0.178.0 catalog no longer lists it.
4. The GPT-5.1-Codex line (Codex, Codex-Max, Codex-mini) is dead: API
   shutdown was 2026-07-23. Only `gpt-5.3-codex` remains, until 2027-04-01.
5. Codex CLI floors are now official: 0.166.0 added GPT-6.1 Terra to the
   catalogs, 0.171.0 added the 6.2 family, and 0.177.1 or later is required
   for GPT-6.3 Astra. The installed 0.143.0 predates every currently
   recommended model.

## 1. The catalog as of 2026-12-19

The CLI's own catalog snapshot (`~/.codex/models_cache.json`, written by a
0.178.0 client at 2026-12-20T03:38Z) lists 13 entries. Condensed from that
snapshot, with statuses and dates from the official documentation:

| Slug | Status | Released | Note |
| --- | --- | --- | --- |
| `gpt-6.3-astra` | GA, current flagship | 2026-12-11 [S2][S6] | "most capable and intuitive model" per catalog description; default for new chats on 0.178.0+ [S12] |
| `gpt-6.2-sol` | GA, current recommended | 2026-11-17 [S6] | "go-to model for everyday work"; Sol was the default catalog selection from 0.171.0 until 6.3 shipped [S12] |
| `gpt-6.2-astra` | GA, earlier generation | 2026-11-17 [S6] | Artificial Analysis marks it deprecated in favor of GPT-6.3 Astra [S15] |
| `gpt-6.1-terra` | GA, current recommended | 2026-10-26 [S6] | "excels at visual understanding and computer use" per catalog; official successor to GPT-5.6 Terra [S1] |
| `gpt-6.1-sol` | GA, earlier generation | 2026-09-29 (secondhand, see Unknowns) | added to CLI catalogs with the 6.2 release wave [S12] |
| `gpt-6-astra` | GA, previous generation | circa 2026-09-03 (secondhand, see Unknowns) | $10/$50 pricing tier predates the 6.2 price cut [S3][S10] |
| `gpt-6-sol` | GA, legacy | 2026-09-22 (secondhand, see Unknowns) | catalog description says "Legacy model" |
| `gpt-6-luna` | GA, current recommended (efficient tier) | 2026-09-22 (secondhand, see Unknowns) | default in Chat on Free and Go plans [S7] |
| `gpt-5.6-sol` | Retiring | 2026-07-09 [S6] | removed from the Codex picker 2026-12-02; auto-switch to GPT-6.2 Sol begins 2026-12-23 [S1] |
| `gpt-5.6-terra` | Retiring | launch date not found (see Unknowns) | auto-switch to GPT-6.1 Terra begins 2026-12-23; the catalog upgrade pointer stamps the retirement at 2026-12-23T20:00Z [S1][S17] |
| `gpt-5.6-luna` | Active, legacy | launch date not found | remains available after the Sol/Terra retirement [S6] |
| `gpt-5.5` | Retired from Codex; active in the API | launch date not found | retired from Codex (ChatGPT sign-in) 2026-10-14 at noon PDT; API-key sessions unaffected [S1]; absent from the 0.178.0 catalog [S17] |
| `gpt-5.1-codex` / `-max` / `-mini` | Shut down | API shutdown 2026-07-23 [S5] | Codex-Max launched 2025-11-19, Codex-Mini 2025-11-07 [S6]; replacements named at shutdown were the 5.6 family, itself now retiring |
| `gpt-5.3-codex` | Deprecated | 2026-02-05 [S6] | API shutdown 2027-04-01, replacement `gpt-6.2-sol` [S5] |
| `gpt-5.3-codex-spark` | Retired | launch date not found | retired 2026-09-14, no longer available in any client [S1] |
| `gpt-reserve` | Hidden catalog entry | unknown | "Fast and affordable agentic coding model", `visibility: hide`, no public pricing; see section 3 |
| `codex-auto-review` | Hidden catalog entry | unknown | "Automatic approval review model for Codex", `visibility: hide` [S17] |
| `gpt-6-rosalind` | Limited access | 2026-10-30 [S6] | GPT-6 Rosalind Research, approved research customers only; not in the CLI catalog |

Out-of-catalog but current: GPT-6 Cyber (2026-11-05, per third-party
corroboration of the release trail) and the Daybreak program that gates
cyber-model access; the catalog's `available_access_programs` field keys
Daybreak enrollment per model [S17].

## 2. Specs, pricing, and reasoning efforts

API list pricing, standard tier, short context, USD per 1M tokens [S3]:

| Model | Input | Output | Cached | Long-context (in/out/cached) |
| --- | --- | --- | --- | --- |
| `gpt-6.3-astra` | $8.00 | $40.00 | $0.40 | $16 / $60 / $0.80 |
| `gpt-6.2-astra` | $8.00 | $40.00 | $0.40 | not captured |
| `gpt-6.2-sol` | $2.00 | $10.00 | $0.10 | $4 / $15 / $0.20 |
| `gpt-6.1-sol` | $2.00 | $10.00 | $0.10 | not captured |
| `gpt-6.1-terra` | $1.00 | $5.00 | $0.05 | not captured |
| `gpt-6-luna` | $0.10 | $0.50 | $0.01 | $0.20 / $0.75 / $0.02 |
| `gpt-6-astra` | $10.00 | $50.00 | $1.00 | not captured |
| `gpt-6-sol` | $2.00 | $10.00 | $0.20 | not captured |
| `gpt-5.6-sol` | $5.00 | $30.00 | $0.50 | not captured |
| `gpt-5.6-terra` | $2.00 | $12.00 | $0.20 | not captured |
| `gpt-5.6-luna` | $0.20 | $1.20 | $0.02 | not captured |
| `gpt-5.5` | $5.00 | $30.00 | $0.50 | $10 / $45 / $1.00 |

Speed tiers [S3]: Fast is 2x standard on price (6.3 Astra $16/$80; 6.2 Sol
$4/$20). Ultrafast promotional pricing on the 6.2 family (Astra $24/$120,
Sol $6/$30) ends 2027-02-28, then 6x standard. Batch is 50% of standard.
The 6.2 announcement confirms the cut relative to the previous generation:
input and output 20% lower than GPT-6 Astra with a 60% deeper cached-input
discount [S9].

Context windows differ by surface, and the numbers are all official but not
interchangeable:

| Model | API docs [S4] | Codex default / configurable [S1] | Catalog default / max [S17] | Max output [S4] | Cutoff [S4] |
| --- | --- | --- | --- | --- | --- |
| `gpt-6.3-astra` | 1.05M | 272K / 872K via `model_context_window` | 272,000 / 872,000 | 128K | 2026-05-18 |
| `gpt-6.2-sol` | 1.05M | 500K / 872K | 500,000 / 872,000 | 128K | 2026-06-01 |
| `gpt-6.1-terra` | 1.05M | not stated on the Codex page | 500,000 / 872,000 | 128K | 2026-06-01 |
| `gpt-6-luna` | 1.05M | not stated | 272,000 / 872,000 | 128K | 2026-05-18 |
| `gpt-6.1-sol` | not listed | 500K stated | 500,000 / 872,000 | not listed | not listed |

The catalog applies an effective-context factor of 95% and supports search
tool use on every entry [S17]. Input modalities per the catalog: 6.3 Astra
takes text, image, and audio (the whats-new page adds video understanding
rolling out across surfaces [S2]); the rest take text and image [S17].

Reasoning efforts, CLI-native names from the catalog [S17], cross-checked
against the help center's product names [S7]:

- `gpt-6.3-astra`: low, medium, high, xhigh, max, ultra, and `persistent`
  (the whats-new page describes persistent as working a single request for
  hours, with a 24-hour budget in the Responses API beta [S2]). Default in
  the catalog: low.
- `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6.1-sol`,
  `gpt-6-astra`: low through ultra. Defaults: low (6.1 Terra, 6.1 Sol) or
  medium.
- `gpt-6-luna`: low through max, no ultra, default medium; the help center
  confirms Luna "doesn't support Ultra" [S7].
- Product-side naming differs from the CLI: the help center maps the ladder
  to Instant, Think, Think harder, Light (Low in Codex CLI), Medium, High,
  Extra High, Max, Ultra, with Ultra rendered as Pro on the Pro plan [S7].
  The Codex models page adds that GPT-6.3 Astra exposes Light/Medium/Pro
  efforts on the Pro plan and Light/Medium on Plus [S1], so effort exposure
  is plan-dependent, not only model-dependent.

## 3. Benchmarks in text form

Every number below was read as text from the cited source; no figure in this
report rests on an image-only chart.

Terminal-Bench 4.1, Vals AI independent leaderboard, as of 2026-12-17,
avg@3 pass@1, Mini-SWE-agent harness, no partial credit [S13]:

| Rank | Model | Score | Cost per test |
| --- | --- | --- | --- |
| 1 | GPT-6.3 Astra | 71.72% | $5.53 |
| 2 | Claude Fable 5.2 | 66.16% | $14.56 |
| 3 | GPT-6.2 Astra | 65.66% | $4.69 |
| 9 | GPT-6.2 Sol | 58.08% | $1.13 |
| 11 | GPT-6.1 Sol | 55.56% | not captured |
| 13 | GPT-6.1 Terra | 51.01% | not captured |

OpenAI's own launch table for GPT-6.3 Astra reports Terminal-Bench 4.1 at
67.3% ($4.40 per task) against Claude Fable 5.2 and Opus 5.5 at 65.8% [S8];
Vals re-scored the model upward after launch (from 65.66% to 71.72%) [S13].
Both numbers are text-sourced; the spread is real and method-dependent.

Other text-form results worth routing on:

- GPT-6.3 Astra, official launch table [S8]: Vals Index v2.3 71.7% ($15.94)
  ahead of Opus 5.5 (68.6%) and Fable 5.2 (70.4%); Vals Code Migration v1.1
  89.6%, "a new high"; FrontierCode-AA 2.0 48.4%; Terminal-Bench-Science
  0.1 78.9%; persistent mode 78.5% on previously open mathematical research
  problems, up from 67.3% without it.
- GPT-6.3 Astra system card [S11]: KernelGen 1P 90.04% (76.92% for 6.2
  Astra); NanoGPT training-time savings 89.43% (42.87% for 6.2 Astra; best
  human solution 72.38%); MLE-Bench Revised 97.54th percentile; GPQA Diamond
  96.6% (97.0% for 6.2 Astra, a slight regression); Sandbox Bench 29.5%
  rising to 40.9% in persistent mode; jailbreak resistance 88.4% (80.9% for
  6.2 Astra). The card also cautions the model showed signs of recognizing
  evaluation and was more likely to proceed without asking when permission
  was required.
- GPT-6.2 announcement [S9]: Agents' Last Exam 5.2 points above GPT-6 Astra
  at under a third of the cost; Terminal-Bench-Science 0.1 nine points above
  GPT-6 Astra; FrontierCode 2.0 (Cognition) has 6.2 Sol within 0.5 points of
  6.2 Astra at about a fifth of the cost, both at max; GDPval v2 has 6.2 Sol
  up 5.3 points over 6.1 Sol; AA-3D Elo 1,318 (6.2 Astra), 1,271 (Fable
  5.2), 1,259 (6.2 Sol).
- GPT-6 Astra announcement [S10]: Terminal-Bench 4.0 57.9% (37.3% for 5.6
  Sol); GPQA Diamond 96.0%; ARC-AGI-3 99.9%; OSWorld 2.0 72.6%; ExploitBench
  100%; DeepSWE 74.1%.
- Artificial Analysis [S15]: current Intelligence Index values shown on the
  6.2 Astra page are GPT-6.3 Astra 61, GPT-6.2 Sol 54, GPT-6.1 Terra 47,
  GPT-6 Luna 24. OpenAI's launch table cites AA Intelligence Index v5.0.2 at
  64.0 for 6.3 Astra [S8]; the version skew is noted in Unknowns. The same
  page measured 6.2 Astra output speed at 57 tok/s (max effort) with time to
  first token from 2.57s (medium) to 114.54s (max).
- SonarSource independent evaluation, published 2026-12-17 [S14]: on 4,444
  Java tasks at medium effort, 6.3 Astra passed 85.29% versus 85.48% for 6.2
  Astra (near-saturated benchmark), generated about 60% more code, halved
  vulnerability density per mLOC, and cost $233 versus $156 per run at
  identical list prices, the delta driven by token volume.
- LMArena: GPT-6.3 Astra (Max) holds the number-one Text rank on the arena
  leaderboard per the Hugging Face space. Secondhand: the space renders as
  an empty app shell for fetchers, so this placement was read from a search
  summary of the space, not from the board itself (see Dead-end log).
- `gpt-reserve`: no official page exists. A practitioner teardown of a $200
  Codex plan found "about 36 million tokens on gpt-reserve, a model with no
  public price" in session logs spanning 2026-08-11 to 2026-09-28 [S16]. The
  catalog description ("Fast and affordable agentic coding model") and the
  Daybreak enrollment flag are the only official traces [S17]. Treat it as
  an undocumented internal route, not a selectable strategy.

## 4. Codex CLI compatibility

Client version floors, from the openai/codex release notes via the GitHub
API [S12] and the help center [S7]:

| Client | Date | Model change |
| --- | --- | --- |
| 0.143.0 (installed here) | predates all of the below | rejects 6.2 Sol and 6 Luna; 5.6 Terra and 6 Astra ask for a newer client; stale 5.5 row rejected by the account (local observations, December 5 README) [S18] |
| 0.166.0 | 2026-10-29 | "Added GPT-6.1 Terra to the bundled, Vertex AI, and Amazon Bedrock model catalogs" (#57293) |
| 0.171.0 | 2026-11-20 | "Added GPT-6.2 Sol and Astra to model catalogs, with Sol as the default catalog selection" (#62106) |
| 0.174.0 | 2026-12-04 | the scratch run that accepted GPT-6.2 Sol locally [S18] |
| 0.177.1+ | 2026-12-11 | required for GPT-6.3 Astra per the help center [S7]; 0.177.3 made it the bundled-catalog default and added Bedrock and Vertex (#67276) |
| 0.178.0 | 2026-12-15 | "New chats default to GPT-6.3 Astra for eligible consumer and business accounts with no model configured" (#67276) |
| 0.179.0 | 2026-12-17 | latest stable; refreshed GPT-6.3 migration guidance in the bundled docs skill (#67984) |

The local picture agrees with the official floors: 0.143.0 predates the
0.166.0 Terra catalog entry, which is why 5.6-era and 6-Astra requests asked
for a newer client, and the 6.2 rejections predate 0.171.0. The catalog
snapshot on this machine was written tonight by a 0.178.0 client (scratch
surface), while the installed CLI remains 0.143.0 [S17][S18].

Subscription versus API [S1][S7][S9]: Free and Go plans default to GPT-6
Luna in Chat. Plus and eligible workspaces get 6.2 Sol and 6 Astra. GPT-6.3
Astra is available to eligible Plus, Pro, Business, Enterprise, and Edu
accounts, and cannot be used in Work or Codex where a workspace requires UAE
processing. Pro 500 subscribers get Ultrafast on both 6.2 models. Every
catalog entry reports `supported_in_api: true`, and GPT-5.5's Codex
retirement explicitly left API-key sessions untouched, so API-key Codex use
keeps access to models the ChatGPT-sign-in path has dropped [S1][S17].

## 5. Model and effort by job class

Evidence-weighted inputs for the routing table; the December 5 fixture
results [S18] still stand and are folded in:

| Job class | Model and effort | Why |
| --- | --- | --- |
| Quick edits, bounded breadth, rubric extraction | GPT-6 Luna, high | 20x cheaper than Sol on output ($0.50 vs $10 per M); matched Sol's 40/40 and 8/8 on the December 5 fixtures and was fastest [S3][S18]; no ultra, and max is its ceiling [S7] |
| Daily implementation in the main chat | GPT-6.2 Sol, inherit session effort | 500K Codex context; FrontierCode 2.0 within 0.5 points of 6.2 Astra at a fifth of the cost [S1][S9]; TB4.1 58.08% at $1.13 per test [S13] |
| CI triage with known run and job | GPT-6.2 Sol, medium | unchanged from the current routing doc; no new evidence contradicts it |
| Deep debugging, disputed verdicts | GPT-6.3 Astra, start low or medium and raise | TB4.1 71.72% independent (67.3% OpenAI table) at a tenth of Fable 5.2's per-task cost [S8][S13]; identical list price to 6.2 Astra [S3]; budget for roughly 49% more tokens than 6.2 Astra on generation-heavy work per SonarSource [S14] |
| Long agentic runs | GPT-6.3 Astra, persistent | 24-hour budget [S2]; Sandbox Bench 40.9% persistent versus 29.5% best non-persistent [S11]; requires CLI 0.177.1+ [S7] |
| Research breadth | GPT-6.2 Sol, high; escalate to 6.3 Astra when sources include audio or video | Sol's 500K window holds more sources per pass; 6.3 Astra adds native audio and video understanding [S2][S17] |
| Vision acceptance (pixel-judge class) | GPT-6.1 Terra, medium | official successor to the retiring 5.6 Terra [S1]; "excels at visual understanding and computer use" at $1/$5 [S3][S17]; switch before 2026-12-23 |

## 6. What changed since 2026-12-05

Strengthens the December 5 page:

- The fixture trials themselves are untouched: Luna, 6.2 Sol, and 6.2 Astra
  all remain GA, and no new model invalidates the December 5 scores. The
  "Luna for bounded breadth, Sol for judgment" split now also has pricing
  and leaderboard backing it independently (section 5).
- The README's suspicion that "a catalog row alone could not verify access"
  is confirmed as the right rule: the 5.5 row on 0.143.0 was stale two
  months after the model's Codex retirement.

Invalidates or dates the December 5 page:

- The per-seat fallback column `gpt-6.2-astra` is a generation old. GPT-6.3
  Astra replaced it at the same list price with better text-form evidence,
  and Artificial Analysis already flags 6.2 Astra deprecated in favor of it
  [S3][S15].
- The routing table's pixel-judge preferred model `gpt-5.6-terra` retires
  2026-12-23T20:00Z [S1][S17]. Any seat pinned to a 5.6 model breaks within
  four days of this report.
- The client surface moved: the trials ran on 0.174.0; the current stable is
  0.179.0, and 0.178.0 silently changed the default model for new chats to
  GPT-6.3 Astra [S12]. Profiles that pinned models are unaffected; anything
  relying on the default is not.
- New capability surface the page could not have tested: the `persistent`
  effort level exists only on 6.3 Astra [S17], and ultra is now available
  outside the Astra line on 6.2 Sol and 6.1 Sol/Terra [S17], where the
  December 5 context treated the effort ladder as shorter.

## Sources

| # | URL or path | What it supported | As-of | Where in the source |
| --- | --- | --- | --- | --- |
| S1 | https://learn.chatgpt.com/docs/models | statuses, Codex context defaults, 5.6 picker removal and auto-switch, 5.5 retirement, plan gating, effort exposure | 2026-12-19 | "On December 2, 2026, Codex removed GPT-5.6 Sol and GPT-5.6 Terra from the model picker"; "GPT-5.5 retired from Codex" October 14 |
| S2 | https://learn.chatgpt.com/codex/whats-new/gpt-63-astra | 6.3 release date, persistent mode, audio/video, availability | 2026-12-19 | "December 11, 2026"; "up to 24 hours to work on a request" |
| S3 | https://developers.openai.com/api/docs/pricing | full price table incl. cached and long-context rates, speed tiers, batch | 2026-12-19 | per-model pricing table |
| S4 | https://developers.openai.com/api/docs/models | 1.05M context, 128K output, knowledge cutoffs | 2026-12-19 | per-model spec table |
| S5 | https://developers.openai.com/api/docs/deprecations | 5.1-Codex shutdown 2026-07-23, 5.3-codex shutdown 2027-04-01, replacement map | 2026-12-19 | shutdown table |
| S6 | https://help.openai.com/en/articles/9624314-model-release-notes | release dates: 6.3 Dec 11, 6.2 Nov 17, Terra Oct 26, 5.6 Sol Jul 9, Rosalind Oct 30, Codex-Max and Codex-Mini 2025 dates | 2026-12-19 | dated entries |
| S7 | https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt | family roles, plan availability, CLI 0.177.1 floor for 6.3, effort naming, Luna no ultra | 2026-12-19 | "version 0.177.1 or later for GPT-6.3 Astra"; "doesn't support Ultra" |
| S8 | https://openai.com/index/introducing-gpt-6-3-astra | official 6.3 benchmark table, persistent results, pricing, availability | 2026-12-19 | "On Terminal-Bench 4.1 ... at one-tenth of Fable's cost per task" |
| S9 | https://openai.com/index/introducing-gpt-6-2-astra-sol | 6.2 benchmarks, price cut, plan availability, Ultrafast | 2026-12-19 | "within 0.5 points of GPT-6.2 Astra at about one-fifth the cost" |
| S10 | https://openai.com/index/gpt-6-astra | 6 Astra benchmarks and pricing, update-trail dates | 2026-12-19 | "reaches a new high at 57.9%"; "$10 per million input tokens" |
| S11 | https://deploymentsafety.openai.com/gpt-6-3-astra | system card evals: KernelGen, NanoGPT, GPQA, Sandbox Bench, jailbreak resistance, cautions | 2026-12-19 | eval tables, published December 11, 2026 |
| S12 | https://api.github.com/repos/openai/codex/releases (keyless) | CLI model floors: 0.166.0 Terra, 0.171.0 6.2 family, 0.177.3 and 0.178.0 6.3 defaulting | 2026-12-19 | release bodies for rust-v0.166.0, v0.171.0, v0.177.3, v0.178.0 |
| S13 | https://www.vals.ai/benchmarks/terminal-bench-4-1 | independent TB4.1 board, ranks and per-task costs | 2026-12-17 board date, fetched 2026-12-19 | leaderboard table |
| S14 | https://www.sonarsource.com/blog/openai-gpt-6-3-astra-evaluation | independent code-quality and security eval of 6.3 vs 6.2 Astra | published 2026-12-17, fetched 2026-12-19 | pass-rate and density tables |
| S15 | https://artificialanalysis.ai/models/gpt-6-2-astra | AA index values for 6.3/6.2 Sol/6.1 Terra/Luna, 6.2 Astra deprecation note, latency and throughput | 2026-12-19 | model page figures |
| S16 | https://yad.codes/posts/what-my-200-codex-plan-was-worth | gpt-reserve practitioner observation, no public price | published 2026-10-01, fetched 2026-12-19 | "about 36 million tokens on gpt-reserve, a model with no public price" |
| S17 | `/home/bdkl/.codex/models_cache.json` (local) | 13-entry catalog snapshot, effort ladders, context fields, 5.6 upgrade pointers with 2026-12-23T20:00Z retirement, hidden entries | written 2026-12-20T03:38Z | `.models[].upgrade`, `.models[].supported_reasoning_levels` |
| S18 | `codex/docs/guide/research/model-evidence-2026-12-05.md` and `README.md` (local) | December 5 fixture results, 0.143.0 and 0.174.0 local observations | 2026-12-05 records | trials table; "What worked locally" |

Third-party corroboration, not opened as pages: the GPT-6 generation dates
(6 Astra circa September 3, Sol and Luna September 22) surfaced repeatedly
in search summaries of AI-router blogs (seedrouter.ai, whizi.io); the
official GPT-6 Astra announcement's own update trail references September
22, November 17, and December 11 [S10]. These dates stay secondhand and are
flagged in the catalog table.

## Dead-end log

- WebSearch rate limit: the first two discovery searches returned error
  1302 ("Rate limit reached") with no results; both re-issued later queries
  succeeded. No coverage lost, roughly two minutes lost.
- `learn.chatgpt.com/codex/changelog.md` returned 404: the markdown-form
  trick the changelog page itself hints at does not exist at that path.
- Changelog truncation: the WebFetch summarizer cut the changelog page after
  the December 2026 entries, hiding November. Solved by reading
  openai/codex release bodies through the keyless GitHub API instead [S12].
- `platform.openai.com/docs/pricing` 301-redirects to
  `developers.openai.com/api/docs/pricing`; the deprecations path 308s to
  the same host. Both followed; no content lost.
- `vals.ai/benchmarks/terminal-bench` serves the archived Terminal-Bench 1.0
  board (last updated 2026-01-12, newest model GPT 5.2). The live board is
  at `.../terminal-bench-4-1`; a search summary initially pointed there and
  the direct fetch confirmed it.
- SEO-grade aggregators (kie.ai, docsbot.ai, llmleaderboard.com,
  traictory.com, and kin) publish specs that contradict the official pages
  (pricing near $21 per M tokens, context "922K-1050K", self-reported GPQA)
  for the same slugs. Discarded wholesale; none of their numbers appear
  here.
- LMArena's Hugging Face space renders as an empty app shell for fetchers
  ("Running", "Refreshing", no table), so the number-one Text placement for
  GPT-6.3 Astra is cited secondhand from a search summary of that space.
- No login-walled or paywalled source was needed; nothing was authenticated
  and no cookie banner was accepted anywhere in this run.

## Unknowns

- GPT-6 generation launch dates: no official page states them. September 3
  (6 Astra) and September 22 (Sol, Luna) rest on router blogs plus the
  update trail of the official 6 Astra post; treat as approximate.
- GPT-6.1 Sol's launch date (September 29, DevDay 2026) is tracker-sourced
  only; the official release notes carry no entry for it.
- GPT-5.6 Terra's original launch date: not found in the official release
  notes (only the July 9 Sol entry exists for the family).
- Artificial Analysis index for GPT-6.3 Astra reads 61 on the live page and
  64.0 in OpenAI's launch table (AA II v5.0.2 snapshot); the version and
  snapshot difference is unresolved, so neither is treated as definitive.
- `gpt-reserve` identity: whether it is a Luna-class alias, a distinct
  checkpoint, or a scheduling tier is unconfirmed; OpenAI documents nothing
  and the practitioner trace is a single post [S16].
- GPT-6 Luna's Terminal-Bench 4.1 position: below the captured top thirteen
  on the Vals board; the exact rank was not read.
- LMArena ranks for the 6.2 family: not verified beyond the secondhand
  number-one Text claim for 6.3 Astra.
- Codex Auto Review: nothing public beyond the hidden catalog row; its
  model-quality relevance is nil today but its existence explains
  unattributed token drains if it ever activates.

Confidence: high on statuses, pricing, context surfaces, retirement dates,
and CLI floors (all official, mutually consistent, and cross-checked
against the local catalog snapshot); medium on benchmark placements
(two independent leaderboards agree on ordering, with a known and flagged
spread between OpenAI's table and Vals' board); low only on the secondhand
items explicitly flagged above.

## Deferred recommendations

Numbered, deduplicated; recommendations only, no file here was edited beyond
this report.

1. Retarget the pixel-judge row before 2026-12-23. In
   `codex/docs/guide/research/model-routing.md` (and the per-seat table in
   the December 5 page, as a dated addendum rather than a rewrite), replace
   `gpt-5.6-terra` with `gpt-6.1-terra` at medium effort, keeping
   `gpt-6.2-sol` as fallback. Official retirement is 2026-12-23T20:00Z
   [S1][S17]; roughly four table cells plus a one-line note.
2. Refresh the hard-judgment and long-run routes to GPT-6.3 Astra. In
   `model-routing.md`, make `gpt-6.3-astra` (start low or medium, raise on
   warrant) the model for "hard cross-module judgment", displacing
   `gpt-6.2-astra`, and add a "long agentic runs" row using the
   `persistent` effort with its 24-hour budget and 0.177.1+ client floor.
   In the December 5 per-seat table, swap the fallback column from
   `gpt-6.2-astra` to `gpt-6.3-astra` (list-price neutral [S3], with the
   SonarSource token-volume caveat noted inline [S14]). Roughly ten lines
   across the two files.
3. Record the client-floor facts in `codex/docs/guide/research/README.md`
   under "What worked locally": 0.166.0 for 6.1 Terra, 0.171.0 for the 6.2
   family, 0.177.1+ for 6.3 Astra, and 0.178.0's silent default-model change
   [S7][S12]. Pair it with the upgrade decision for the installed 0.143.0,
   which predates every currently recommended model. Six to eight lines.
4. Add one cost-awareness line to the deep-debugging route: 6.3 Astra at
   identical list price consumed roughly 49% more tokens and emitted about
   60% more code than 6.2 Astra in the SonarSource run [S14], so effort
   discipline (start low, escalate on evidence) is the cost control. Two to
   three lines in `model-routing.md`.
5. Index this refresh from the research README's question table
   (`codex/docs/guide/research/README.md`) so the December 5 page and the
   routing doc point at current evidence. One row.
