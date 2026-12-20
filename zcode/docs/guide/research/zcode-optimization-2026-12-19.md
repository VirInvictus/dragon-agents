# ZCode and GLM optimization delta: verification, deltas, and gaps (2026-12-19)

**Date:** 2026-12-19. **As-of:** every source below was fetched live on
2026-12-19 (EST); GitHub and marketplace API timestamps are quoted as recorded
by those APIs. Publication dates are given where the page states one.

**Question as dispatched:** the optimization DELTA for ZCode and the GLM model
line as of 2026-12-19, against an appendix already carrying three strong
reports refreshed or vetted on 2026-12-18: spot-check their load-bearing
claims, capture everything that changed since that pass, and hunt the
optimization practices the arsenal still misses.

**Freshness note.** This is a one-day delta over the 2026-12-18 refresh, so the
source overlap with [refresh-2026-12-18-sources.md](refresh-2026-12-18-sources.md)
is deliberate: the same official pages are re-fetched to verify, and they count
here only where this pass extracted something new from them. The single most
important dispatched question, GLM-5.5 shipping status, was checked against six
primary surfaces today (docs index, pricing page, OpenRouter, HuggingFace, the
GLM-5 GitHub repo, the Z.ai blog surface via search) plus secondhand coverage
of the Reuters timing report.

---

## Findings first

1. **Every load-bearing claim of the 12-18 pass holds today.** Credit
   multipliers, tier credits, off-peak 0.5x, GLM-5.4 PAYG pricing, all six
   dispatched issue states, the Artificial Analysis 5.4 headline, and the
   marathon-thinking admission: unchanged. Two items were upgraded rather than
   merely held: the Flash half-credit promo is now stated first-party with
   exact dates (November 24 to December 24), and Lite's USD price ("starting
   at just 18 USD per month") now appears on the official overview page where
   the 12-18 pass had USD figures only secondhand.
2. **GLM-5.5 has not shipped as of 2026-12-19.** No docs page, no pricing row,
   no OpenRouter entry, no weights, no repo activity, no blog post. Reuters
   (November 26, relayed secondhand) reported a missed November target and a
   possible Q1 2027 slip; Z.ai's rebuttal channel says December is still the
   plan. Twelve days remain in the December window. Treat it as a watch item
   with a concrete re-check trigger, not a planning input.
3. **The biggest new optimization-relevant bug is GLM-5 issue #190** (filed
   2026-12-17): on the low/high/max ladder, `low` answered a moderately hard
   arithmetic prompt incorrectly, while `high` and `max` need roughly 5k output
   tokens of thinking before any answer, so a 4,000-token `max_tokens` cap
   produces empty responses (`stop_reason: max_tokens`) and in agent sessions
   `high` "frequently loops instead of converging." The ladder currently has
   no level that is both correct and reliably non-empty on mid-weight tasks.
   Practical rule until it changes: never cap `max_tokens` below about 8k when
   running `high` or `max`, and read an empty completion as a budget symptom
   before blaming the endpoint.
4. **The plan grew an official overflow product.** Credits Pack: 10k/30k/70k
   credit add-ons, at most 3 purchases per calendar month, 2-month validity,
   auto-deducted after plan credits (earliest-expiring first), and a request
   that exceeds all remaining pack credits has the excess waived. ZCode 4.2.0
   added in-app purchase of these "booster packs." The guide's current
   "depleted quota just waits for the next window" line is now incomplete.
5. **The Flash promo ends in five days and the official table already shows
   both states.** The multiplier table renders struck-through 2.3/0.56/8 above
   live 1.15/0.28/4, with the note "From November 24 to December 24, all usage
   of GLM-5.3-Flash will be charged at 50% of the original quota consumption
   rate, effectively doubling your available quota." After December 24, Flash
   quota headroom halves back to 3x GLM-5.3; wave sizing and the fast-tier
   routing math that assumed 6x effective quota should re-check the table that
   day.
6. **New model surface, not on the plan:** GLM-5.3-FlashX-Legal ("GLM-Legal"),
   a legal-domain variant built on the Flash foundation (mid-training plus RL
   across "tens of thousands" of legal task environments), announced at
   z.ai/blog/glm-legal with Harvey LAB 19.2% all-pass (+12.5 points over its
   base, independently evaluated by Vals) and parity claims on LegalBench and
   PLawBench. It is in the chat-completions enum and priced at FlashX rates on
   the API; the FlashX family remains excluded from the coding plan.
7. **GLM-5.4 spread to third-party hosting:** OpenRouter (listing timestamp
   decodes to 2026-12-02, matching a same-day HN submission) and Mistral Cloud
   (official Mistral news page, submitted to HN 2026-12-14). Relevant to
   BYO-provider seats and price comparisons, with one anomaly: today OpenRouter
   lists glm-5.3 at $0.0697/M input and $1.4/M output and Flash at
   $0.042/$0.184, far below the official PAYG table ($1.4/$4.4 and
   $0.15/$0.50), while glm-5.4 matches official exactly. Single source,
   unexplained; verify before routing PAYG traffic on price grounds.
8. **A live free-quota campaign is running with claim bugs.** "Weekend Build
   100M" batch claims opened December 18 (23:00 Beijing time) and December 20;
   feedback #1846 (filed today) records a batch-1 claim returning success with
   quota never credited, and #1841 reports the claim banner disappearing after
   a Coding Plan purchase. Earlier rounds gave 300M Flash tokens (r/ZaiGLM)
   and 100M GLM-5.4 tokens in ZCode (official X post, December 5, login-walled;
   reached via its HN record). Free quota is real; crediting is flaky enough
   that the operator should verify the balance landed before sizing a wave on
   it.
9. **The ZCode platform did not release after 4.2.1** (December 15; build
   11467, runtime 0.18.4 per feedback #1843), and the open-source CLI repo has
   been untouched since December 7 (v4.0.0 remains its latest release). But
   the changelog carries optimization-relevant facts the 12-18 pass did not
   distill: 4.1.2 (December 1) automatically pairs a GLM-5.4 main agent with
   GLM-5.3-Flash default subagents; 4.2.0 (December 8) ships the booster-pack
   purchase path and an anti-repetition fix for "agents get stuck in
   repetition during output or thinking"; 3.19.1 (November 22) adds a
   reply-language setting and more accurate rate-limit retry waits; 4.2.1
   fixes the reasoning level drifting after a workflow auto-resumes.
10. **Fresh known-issue workarounds for the operator kit:** OAuth sessions go
    stale roughly every two days and only a credentials wipe recovers
    (feedback #1839); server-side context limits tightened for at least one
    account, with a 392,848-token request rejected (error 1210) after a
    906k-token request had previously passed, and the client neither
    auto-compacts nor labels the session, leaving it permanently unusable
    (feedback #1808); the compaction self-rescue itself can fail by sending
    the full over-limit context in the summary request (feedback #1809).

---

## 1. Verification: the 12-18 claims against today's surfaces

| Claim as carried on 2026-12-18 | Verdict today | Evidence |
|---|---|---|
| GLM-5.3 multipliers 6.9 / 1.7 / 24 | **Holds** | F1, multiplier table unchanged |
| Flash multipliers 2.3 / 0.56 / 8 | **Holds as the standing values; promo overlay live** (table renders struck 2.3/0.56/8 above 1.15/0.28/4) | F1 |
| GLM-5.4 multipliers 4.6 / 1.1 / 16 | **Holds** | F1 |
| Tier credits Lite 2,000/10,000, Pro 12,000/60,000, Max 28,000/140,000 | **Holds** | F1 |
| Off-peak 50% of standard credits; peak weekdays 14:00-18:00 SGT | **Holds** (wording identical) | F1 |
| Flash half-credit promo ending 2026-12-24 | **Upgraded to first-party**: official note "From November 24 to December 24" | F1 |
| GLM-5.4 PAYG $1.4 input / $0.26 cached / $4.4 output | **Holds** | F3 |
| GLM-5 issues #142, #163 (language bleed) | **Holds open** | F8 |
| GLM-5 issues #169 (oneOf empty args), #170 (low-effort false QC) | **Hold open** | F8 |
| Feedback #1628, #1629, #1630 | **Hold open** | F9 |
| GLM-5.4 estimated allowance about 1.5x GLM-5.3 weekly tokens | **Holds** (allowance table ratios 1.50-1.52x in every cell) | F1 |
| Marathon-thinking limitation text on the 5.4 docs page | **Holds verbatim** | F4-adjacent fetch of guides/llm/glm-5.4.md |
| AA GLM-5.4 "up to 37 on the Intelligence Index" | **Holds** (meta description unchanged) | F19 |
| GLM-5.5 unshipped | **Holds** (six primary surfaces silent today) | F3, F7, F12, F13, GLM-5 repo, blog search |
| USD plan prices (Lite $18 / Pro $80 / Max $168) secondhand | **Partially upgraded**: "Starting at just 18 USD per month" now on the official overview; Pro/Max USD remain secondhand (CNY 538/1,078 corroborated by F15) | F1, F15 |
| "ZCode/AutoClaw 1.5x usage" line on the tools page (flagged ambiguous in the 5.3 report) | **Line no longer present** on the tools page fetched today; the ambiguity is moot, and the 5.3-era promo reading wins | tools page re-fetch (dead-end-adjacent; logged below) |

## 2. Deltas since 2026-12-18

### 2.1 GLM-5.5

Not shipped. Checked today: docs.z.ai's llms.txt index (no page), the pricing
page (no row), OpenRouter's model API (no entry), HuggingFace's zai-org
listing (newest weights remain the 2026-08-25 GLM-5.3 set), the GLM-5 GitHub
repo (last pushed 2026-10-15), and the blog surface via search (newest model
posts remain GLM-5.4, GLM-Legal, and AutoClaw items). The timing dispute is
unchanged since the 12-18 pass recorded it: Reuters (2026-11-26) reported the
3T-parameter model (size secondhand) missed a November target and could slip
to Q1 2027 or later, citing two anonymous sources and pointing at US chip
export curbs and anti-distillation crackdowns; Z.ai's community channel
rebutted that December is still the target (F16 relays both sides). Nothing in
the last day moves either way. The plan-relevant stance: do not pre-route
anything to 5.5; re-check the docs index and the pricing page on any
December-weekday morning, and expect the announcement to hit the plan
overview's multiplier table and latest-model page simultaneously.

### 2.2 Platform and model-line changes

- **No new ZCode release.** 4.2.1 (December 15) is the latest desktop release;
  the open-source CLI repo (zai-org/ZCode) last pushed December 7 with v4.0.0
  as its newest GitHub release (F10, F11).
- **Credits Pack** (new to the corpus; official page F2): described in finding
  4. The page also distinguishes it from a Reset Card (a Reset Card zeroes
  used credits in the current cycle and shifts the window; a pack adds new
  credits on top) and notes packs bill with the same rules as plan credits,
  including the 50% off-peak discount. Prices for the packs are not on the
  public page.
- **GLM-5.3-FlashX-Legal**: described in finding 6. The OpenRouter listing's
  `created` timestamp decodes to 2026-11-02, AutoClaw availability was
  announced December 3, and the blog page itself carries no publication date;
  the model was absent from every prior report in this appendix.
- **GLM-5.4 on Mistral Cloud and OpenRouter** (F13, F14, F17): third-party
  surfaces now exist for the audit-tier model. The OpenRouter price anomaly
  for 5.3/Flash (finding 7) is today's only pricing surprise and remains
  single-source; note also that OpenRouter's cache-read price for 5.3
  ($0.0689/M) equals its input price, so the first-party endpoint's 81% cached
  discount does not carry over there, which changes the arithmetic for
  cache-heavy agent loops even if the sticker prices are real.
- **Weekend Build 100M and AutoClaw perks** (F9, F17, F18): described in
  findings 8 and 10. The Start Plan trial allowances are visible in the bug
  report's account state: GLM-5.4 at 3M tokens/day plus Flash at 5M/day on a
  China-region trial until December 22 (single report, one region).
- **New issue flow in both trackers** (F8, F9): #190 (effort ladder; the
  load-bearing new bug, finding 3), #187 (multilingual degradation across
  5.1/5.2/5.3, open, edited 2026-11-30), #188 (tool calls intermittently omit
  one argument field then repeat the broken call, open since 2026-12-06), and
  #177 (long-horizon rigor complaints: uncontrolled root-cause conclusions,
  completion declared before acceptance; open since 2026-10-28). Feedback
  additions: #1844 (5.4 slowness on a paid plan, filed today; the default-max
  complaint again), #1845 (AutoClaw BYOK "API key" failures on runtime 2.8.3),
  #1847 (daily check-in POST 404), #1839, #1808, #1809 (workaround kit,
  finding 10), #1841 and #1846 (campaign claims), #1843 (session library does
  not notice external writes until re-focus), #1810 (duplicate Linux launcher
  entries when an AppImage manager already provides them), #1842 (Yandex
  browser flagging ZCode Sites apps).
- **ZCode changelog extraction** (F11; new-to-corpus detail from a page the
  12-18 scan saw but did not distill): the 4.1.2 5.4-plus-Flash default
  combination, the 4.2.0 repetition fix and booster-pack purchase, the 3.19.1
  reply-language setting, and the 4.2.1 reasoning-drift-on-resume fix, plus
  PDF handling (documents over 10 pages referenced page-by-page and read on
  demand, a first-party instance of just-in-time context) and the 3.17.2
  quota-paused workflow auto-resume.

## 3. Gaps: practices the arsenal does not yet capture

1. **Quota economics beyond the formula.** The guide covers the credit
   formula, off-peak, and effort; it does not cover the overflow and campaign
   layer: Credits Pack mechanics (finding 4), the Reset Card distinction, the
   practitioner-observed rule that upgrading a plan refreshes credits
   immediately while renewal does not reset the cycle (F15, single source),
   and the recurring free-token rounds (Weekend Build, AutoClaw weekly perks
   of 40M-132M tokens) with their claim-verification duty. For a fleet
   operator these are real levers: a 10k-credit pack is half a Lite weekly
   allowance, and a successful 100M claim is a free fast-tier wave.
2. **The effort/budget interaction.** The guide says "cap max_tokens
   deliberately" and "low is the only throttle"; #190 adds the missing half:
   the cap must exceed the thinking budget (about 5k output tokens at `high`
   on a task `low` solves with 750 characters), or the model returns empty
   with `stop_reason: max_tokens`, which looks like an outage. Combined with
   #170 (false certification at low) and #1844 (default max is the slowest
   mode), the current ladder guidance should state: `low` only for trivial
   turns (wrong-answer risk), `high`/`max` with a `max_tokens` floor near 8k,
   and empty completions diagnosed as budget symptoms first.
3. **1M-context practice.** Three uncaptured facts: the official switching
   guide requires `CLAUDE_CODE_AUTO_COMPACT_WINDOW=1000000` alongside the
   `[1m]` suffix or the client compacts early (F4); a practitioner running
   1M-context 5.4 through the plan recommends a client context window of
   512,000 tokens "for better coding results" (F15, single source, flagged);
   and the server-side effective limit can sit below the advertised window
   (#1808's 392k rejection after a 906k success). Together with #1809's
   compaction-failure mode, the operational rule the guide lacks: treat the
   last ~400k of the window as unreliable, prefer fresh sessions before the
   cliff (already fleet doctrine; now with a first-party failure record), and
   never rely on auto-compaction to rescue a session already over the limit.
4. **The vendor's own routing default.** ZCode 4.1.2 pairs a GLM-5.4 main
   agent with GLM-5.3-Flash default subagents automatically. The guide's
   routing principle (fast tier for breadth, strong/audit tier for judgment)
   now has a first-party precedent from the model's own vendor, worth citing
   in model-routing.md as evidence, and worth knowing operationally: ZCode
   desktop users get the two-tier shape by default, while open-source CLI
   users must configure it.
5. **Harness-side language and loop mitigations.** ZCode's reply-language
   setting (3.19.1) is a UI-level mitigation for the documented GLM language
   drift, one level below the system-prompt rule the guide currently relies
   on; the 4.2.0 repetition fix and the 4.2.1 reasoning-drift-on-resume fix
   are the vendor patching exactly the failure classes (output loops, effort
   drift after resume) the fleet guards against with pins and wave review.
   The generalizable lesson for the guide: verify effort and language after
   any auto-resume, because the vendor's own changelog admits these drifted.
6. **Third-party surfaces and price comparison hygiene.** GLM-5.4 is now on
   OpenRouter and Mistral Cloud, and the OpenRouter 5.3/Flash sticker
   divergence (finding 7) is a live example of why PAYG routing decisions
   need a same-day price check against the first-party table rather than a
   remembered one. Cache-read economics differ by surface (OpenRouter's
   cache-read equals input price), so the cheapest sticker is not the
   cheapest loop.
7. **Domain variants as a pattern.** GLM-Legal proves Z.ai ships
   Flash-foundation domain variants at FlashX prices outside the plan. No
   roster seat needs one today; the pattern matters because a future
   domain-shaped seat (legal review of licenses, for instance) has a
   first-party candidate class to watch, and because it is the first Z.ai
   model with a named external evaluator (Vals) attached at announcement.

---

## Sources

All fetched 2026-12-19. Rows marked "new extraction" re-fetch a page the
prior reports cite and count only for what is new here.

| # | URL | Why this source | What it supported | As-of |
|---|---|---|---|---|
| F1 | https://docs.z.ai/devpack/overview.md | Official plan mechanics (new extraction) | Multipliers hold; Flash promo note with November 24 - December 24 dates; struck 2.3/0.56/8 over live 1.15/0.28/4; tier credits; off-peak; allowance table 1.5x; "starting at just 18 USD"; Credits Pack pointer | 2026-12-19 |
| F2 | https://docs.z.ai/devpack/credits-pack.md | New official page, not in any prior citation list | Credits Pack sizes 10k/30k/70k; 3/month purchase cap; 2-month validity; auto-deduction order; excess waived; refund rules; Reset Card distinction; off-peak discount applies | 2026-12-19 |
| F3 | https://docs.z.ai/guides/overview/pricing.md | Official PAYG table (new extraction) | GLM-5.4 row $1.4/$0.26/$4.4 holds; GLM-5.3-FlashX-Legal row at FlashX prices; no GLM-5.5 row | 2026-12-19 |
| F4 | https://docs.z.ai/devpack/latest-model.md | Official switching guide (new extraction) | 1M context requires `[1m]` plus `CLAUDE_CODE_AUTO_COMPACT_WINDOW: 1000000`; effort remap table unchanged; max-for-coding recommendation stands; no 5.5 mention | 2026-12-19 |
| F5 | https://docs.z.ai/guides/vlm/glm-5.3-flash.md | Official Flash/FlashX/Legal model page | `glm-5.3-flashx-legal` model ID; 1M context; FlashX not on the plan; legal training and Harvey LAB numbers; legal MCP service list | 2026-12-19 |
| F6 | https://z.ai/blog/glm-legal | Official announcement post | Harvey LAB 19.2% all-pass, +12.5 points over base; LegalBench/PLawBench parity claims; Vals independent evaluation; Flash foundation; beta API via consultation page | 2026-12-19 |
| F7 | https://docs.z.ai/llms.txt | Docs site index | No GLM-5.5 page exists; lineup tagline lists 5.4/5.3/Flash/FlashX/FlashX-Legal/5.2/5-Turbo | 2026-12-19 |
| F8 | https://api.github.com/repos/zai-org/GLM-5/issues/{142,163,169,170,183,190,187,188,177} (keyless API) | Vendor tracker, primary record | #142/#163/#169/#170 open, #183 closed completed; #190 effort-ladder report (low wrong; high/max empty at 4k budget; ~5k thinking tokens; agent-session looping); #187 multilingual degradation; #188 tool-arg omission; #177 long-horizon rigor | 2026-12-19 |
| F9 | https://api.github.com/repos/zai-org/feedback/issues/{1628,1629,1630,1808,1809,1839,1841,1843,1844,1845,1846,1847} (keyless API) | ZCode feedback tracker, primary record | #1628-1630 open; #1808 error-1210 context brick (906k passed, 392k rejected); #1809 compaction self-rescue failure; #1839 OAuth staleness and credentials wipe; #1841/#1846 Weekend Build claim bugs with Start Plan allowances (3M 5.4 + 5M Flash/day); #1843 build 11467; #1844 5.4 slowness; #1845/#1847 AutoClaw bugs | 2026-12-19 |
| F10 | https://api.github.com/repos/zai-org/{GLM-5,ZCode,zcode-plugins} and /releases (keyless API) | Repo freshness, primary record | GLM-5 pushed 2026-10-15; ZCode pushed 2026-12-07, CLI latest release v4.0.0 (2026-11-23); zcode-plugins pushed 2026-12-16 | 2026-12-19 |
| F11 | https://zcode.z.ai/en/changelog | Official platform release notes (new extraction) | 4.2.1 (Dec 15) latest; 4.1.2 5.4+Flash default combo and page-by-page PDF reads; 4.2.0 booster packs, repetition fix, memory-edit confirmation; 3.19.1 reply-language setting, rate-limit retry accuracy | 2026-12-19 |
| F12 | https://huggingface.co/api/models?author=zai-org (keyless API) | Weights surface, primary record | Newest zai-org uploads remain the 2026-08-25 GLM-5.3 set; no 5.4 or 5.5 weights | 2026-12-19 |
| F13 | https://openrouter.ai/api/v1/models (keyless API) | Third-party listing surface (new extraction) | glm-5.4 listed (created timestamp decodes 2026-12-02) at $1.4/$4.4/$0.26 matching official; glm-5.3 at $0.0697 in / $1.4 out and Flash at $0.042/$0.184, far below official (anomaly, single-source); flashx-legal present (created ~2026-11-02); no 5.5; cache-read for 5.3 equals its input price | 2026-12-19 |
| F14 | https://mistral.ai/news/glm-5-4/ | Official Mistral announcement | "GLM 5.4 is now available on Mistral Cloud"; description confirms reasoning, image input, 1M context | 2026-12-19 |
| F15 | https://jia.je/kb/en/software/coding_plan.html | Independent practitioner knowledge base, updated 2026-12-19 | CNY tier prices 118/538/1,078; promo dates and 1.15/0.28/4 corroborated; upgrade refreshes points immediately, renewal does not reset cycle; 512k client-context recommendation; team-plan token pricing 598/1,198 CNY per seat; RMB API prices | 2026-12-19 |
| F16 | https://emergent.sh/news/z-ai-glm-5-5-delayed-q1-2027-kimi-k4-may-slip and https://kju.ai/story/glm-5-5-timing-disputed-after-reuters-delay-report | Secondhand relays of the Reuters report and the dispute (Reuters itself paywalled for this pass) | GLM-5.5 missed November target; possible Q1 2027 slip; 3T size rumored; chip curbs and anti-distillation cited; Z.ai rebuttal "still December"; claims rest on two anonymous sources | 2026-12-19 |
| F17 | https://hn.algolia.com/api/v1/search_by_date?query=GLM-5.4 and /items/{50776324,50758925,50884029} (keyless API) | Practitioner-discussion index, dates items | 100M free GLM-5.4 tokens in ZCode (Dec 5, links the official X post); OpenRouter availability (Dec 2); Mistral Cloud (Dec 14) | 2026-12-19 |
| F18 | https://www.reddit.com/r/ZaiGLM/comments/1w72paz/weekend_build_time_300m_free_glm_53_flash_tokens | Community record of a prior campaign round (body not fetched; search-summary only, secondhand) | Weekend Build as a recurring FCFS series; a 300M Flash round; claim via banner after sign-in | 2026-12-19 |
| F19 | https://artificialanalysis.ai/models/glm-5-4 | Independent eval page (meta re-check) | Meta description still "scores up to 37 on the Intelligence Index"; numeric tables remain chart-images | 2026-12-19 |

## Dead-end log

- **OpenRouter endpoints API** (`https://openrouter.ai/api/v1/endpoints`):
  HTTP 404. Per-provider pricing behind the model-level stickers is not
  reachable this way, so the 5.3/Flash price divergence stays single-source
  and unexplained.
- **z.ai/blog index page:** the reader tool returned an nginx 404; the blog is
  reachable only by exact post URL (glm-legal verified directly). The 12-18
  pass hit the same class of wall on the 5.3-flash blog.
- **zcode.z.ai/en/docs/changelog:** 404. The changelog actually lives at
  `https://zcode.z.ai/en/changelog` (found via sitemap.xml).
- **Generic "ZCode optimization tips" search:** returned SEO and affiliate
  material (agentsroom.dev, treerouter, awesome-pi, coding-plan.org,
  aiedgeinsights, ustechautomations). coding-plan.org's claims contradict
  official surfaces (an "Essential" tier that does not exist in the docs, an
  AA score of 42 against AA's own "up to 37"), and one search-summary claim
  ("credits are valid one month only") was not found on the practitioner page
  it was attributed to when that page was fetched. All excluded; nothing from
  them enters the report.
- **X/Twitter (official @zcode_ai 100M-token post):** login-walled per
  charter; its existence, date, and content summary are cited through the HN
  submission record (F17) instead.
- **Artificial Analysis 5.4 body:** chart-images only; the meta description is
  the sole machine-readable layer, so "up to 37" is verified but nothing
  finer.
- **GLM-5 releases feed:** empty (the repo publishes no GitHub releases), so
  CLI-version claims rest on the ZCode repo metadata alone.
- **Reuters primary article:** not fetched directly this pass (syndication
  wall risk); both relay pages in F16 were fetched instead and carry matching
  specifics.

## Unknowns

- **Whether the Flash multipliers auto-revert on December 24** or the table is
  manually edited to new values that day; the official note gives the end
  date but not the reversion mechanics. Re-check the overview table on
  December 24-25.
- **The OpenRouter 5.3/Flash price divergence:** provider-side promo, data
  error, or units artifact; no second source found. Do not route PAYG traffic
  on those numbers without independent confirmation.
- **GLM-5.5:** ship date, parameter count (3T is secondhand), benchmarks,
  plan multipliers; everything, as of today.
- **#1808's server-side context tightening:** scope unknown (one account, one
  region, or fleet-wide); the 392k rejection threshold is a single report.
- **Credits Pack prices:** sizes and rules are public; the purchase prices are
  not on the public page (console-walled).
- **Weekend Build mechanics:** eligible models, region availability, and claim
  windows beyond what the two bug reports reveal; the campaign has no public
  docs page found this pass.
- **#190's generality:** one reporter's controlled measurements; not
  independently reproduced. The 8k max_tokens floor is a conservative rule
  from that single report, labeled as such.
- **GLM-Legal's release date:** the blog page states none; OpenRouter's
  listing timestamp (2026-11-02) and the AutoClaw announcement (December 3)
  bracket it.
- **Whether FlashX-Legal (or any FlashX variant) joins the coding plan:** the
  docs today say FlashX is not on the plan; no signal of change.

**Confidence:** high on the verification table (official pages fetched raw
today, API state checks keyless and unambiguous); high on the Credits Pack,
promo dates, and GLM-Legal facts (first-party pages); medium on the campaign
mechanics (primary bug reports plus secondhand community records); medium-low
on the OpenRouter price anomaly and the 512k context recommendation (single
sources, flagged at point of use); the GLM-5.5 section is deliberately a
negative result with a re-check trigger, not a prediction.

---

## Deferred recommendations

Numbered, deduplicated apply list for the guide pages one directory up. Sizes
are rough line counts. Recommendations only; no file but this report was
written this dispatch.

1. **platform-settings.md, endpoint-wiring/quota sections: replace the
   "depleted quota just waits" line with the overflow layer.** Add Credits
   Pack (sizes 10k/30k/70k, 3 per calendar month, 2-month validity,
   auto-deduction after plan credits, earliest-expiring first, excess
   waived, off-peak discount applies), the Reset Card distinction, and the
   upgrade-versus-renewal asymmetry (upgrade refreshes credits immediately;
   renewal does not reset the cycle; single practitioner source, dated).
   Why: the current text is now incomplete and steers a quota-capped
   operator toward waiting when an official top-up exists. Roughly 20 lines
   in "The credit formula" or a new "Quota overflow" subsection.
2. **platform-settings.md: add a dated promotions block.** Flash half-credit
   through December 24 with both multiplier sets (1.15/0.28/4 live,
   2.3/0.56/8 standing), Weekend Build and AutoClaw perk rounds as recurring
   free-quota events, and the verify-the-balance-landed rule from feedback
   #1846. Why: promotions are now the largest short-term swing in the
   fast-tier economics and the guide is silent on them. Roughly 12 lines,
   with a December 24 re-check note.
3. **platform-settings.md, reasoning-effort section: add the budget floor
   rule from issue #190.** High/max thinking alone consumes about 5k output
   tokens, so caps near 4k yield empty completions with
   `stop_reason: max_tokens`; keep `max_tokens` at or above roughly 8k on
   high/max (conservative rule from a single report, dated), and diagnose
   empty completions as budget symptoms before endpoint symptoms. Why: the
   guide currently tells operators to "cap max_tokens deliberately" without
   the floor, and the failure mode is silent. Roughly 8 lines.
4. **platform-settings.md, cache section: add 1M-context practice.** The
   `[1m]` suffix needs `CLAUDE_CODE_AUTO_COMPACT_WINDOW=1000000` on
   Claude-Code-class clients (official); a 512k client-context
   recommendation exists from one practitioner (flagged); the last ~400k of
   the window proved unreliable in feedback #1808, and auto-compaction
   failed to rescue over-limit sessions (#1808/#1809), reinforcing the
   fresh-session-before-the-cliff doctrine. Why: the guide documents the 1M
   window's existence but none of its operational edge. Roughly 10 lines.
5. **model-routing.md, evidence section: cite the vendor's own two-tier
   default.** ZCode 4.1.2 (December 1) automatically runs GLM-5.3-Flash
   subagents under a GLM-5.4 main agent when subagents are left at Default.
   One sentence plus the changelog citation; optionally a second sentence on
   5.4's third-party availability (OpenRouter since December 2, Mistral
   Cloud since December 14) for BYO-provider seats, with the price-check
   caveat. Why: the routing principle gains a first-party precedent, and the
   availability facts date-stamp the BYOK option. Roughly 6-8 lines.
6. **references.md: extend the known-bug register and refresh triggers.** Add
   GLM-5 #190 (effort ladder), #187, #188, #177 and feedback #1839 (OAuth
   wipe workaround), #1808/#1809 (context cliff), #1841/#1846 (campaign
   claims), #1844; strike the now-resolved promo-end unknown; add the new
   sources (credits-pack page, glm-legal blog and docs page, changelog,
   jia.je, the GLM-5.5 relays); add "any promo end date" to the re-research
   triggers, with December 24 as the next one. Roughly 15 lines.
7. **fleet-operations.md, budgets section: one campaign-quota paragraph.**
   Free-token rounds exist (Weekend Build, AutoClaw perks), claims can
   return success without crediting, so verify the balance before sizing a
   wave on claimed quota. Why: a free 100M claim is a full extra fast-tier
   wave, and the failure mode is silent. Roughly 5 lines.
8. **subagent-design.md, language-drift discussion: one sentence on the
   harness-level mitigation.** ZCode's reply-language setting (3.19.1) is a
   UI-level fix one layer below the system-prompt rule, and the 4.2.1
   reasoning-drift-on-resume fix is vendor acknowledgment that auto-resume
   can silently change effort; verify both after any auto-resume. Why:
   corroborates existing doctrine with first-party changelog evidence.
   Roughly 4 lines.
