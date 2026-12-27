# References

Every source behind this guide, merged from the two research passes of
2026-11-18 and the GLM-5.4 release-day pass of 2026-11-23. "As-of" is the date the page was fetched and read; pages
that state their own publication date carry both. Vendor-reported
numbers are labeled where they were used. The full reports,
including dead-end logs and per-source verdicts, live in
[research/](research/).

## Platform mechanics (GLM-5.3, GLM-5.3-Flash, the coding plan)

| Source | What it supported | As-of |
|---|---|---|
| docs.z.ai/guides/llm/glm-5.3 | Specs, forced thinking, effort levels, endpoints | 2026-11-18 |
| docs.z.ai/guides/llm/glm-5.3-flash | Flash specs, architecture, 3x quota, FlashX | 2026-11-18 |
| docs.z.ai/devpack/overview | Credit formula, multipliers, off-peak, tier routing | 2026-11-18 |
| docs.z.ai/devpack/notice/usage-revision (2026-07-30) | Peak/off-peak multipliers, team seats | 2026-11-18 |
| docs.z.ai/devpack/faq | Quota mechanics, no balance fallback, error 1113 | 2026-11-18 |
| docs.z.ai/devpack/usage-policy | Per-tier concurrency guidance | 2026-11-18 |
| docs.z.ai/devpack/quick-start | Protocol endpoints, key separation | 2026-11-18 |
| docs.z.ai/devpack/latest-model | Model switching, [1m] suffix, effort conversion | 2026-11-18 |
| docs.z.ai/devpack/resources/best-practice | Task shape, plan-first, session hygiene | 2026-11-18 |
| docs.z.ai/devpack/resources/memory-mechanism | Memory file sizing, rule-file splitting | 2026-11-18 |
| docs.z.ai/guides/capabilities/thinking + thinking-mode | reasoning_effort, preserved-thinking cache interaction | 2026-11-18 |
| docs.z.ai/guides/capabilities/function-calling | tool_choice auto-only, schema guidance | 2026-11-18 |
| docs.z.ai/guides/capabilities/cache | Implicit caching, hit-rate discipline, cached_tokens | 2026-11-18 |
| docs.z.ai/guides/capabilities/struct-output | JSON mode, schema-in-prompt pattern | 2026-11-18 |
| docs.z.ai/guides/overview/pricing | Cached-input prices (~19-20% of input) | 2026-11-18 |
| docs.z.ai/guides/overview/migrate-to-glm-new | Defaults, migration trap, tool_stream | 2026-11-18 |
| docs.z.ai/guides/overview/concept-param | Parameter defaults, max_tokens ceiling | 2026-11-18 |
| docs.z.ai/scenario-example/develop-tools/claude | Harness env vars, long API timeout | 2026-11-18 |
| z.ai/blog/glm-5.3 (2026-08-14) | Release facts, benchmark harness configs | 2026-11-18 |
| z.ai/blog/glm-5.3-flash (2026-08-26) | Cited via search summary + HN quotes; body JS-walled | 2026-11-18 |
| github.com/zai-org/GLM-5 (README, pushed 2026-10-15) | Effort fallback, clear_thinking guidance, serving links | 2026-11-18 |
| github.com/zai-org/GLM-5 issues #54/#142/#158/#163/#169/#170/#175 | Language bleed, oneOf tool args, low-effort QC failure, batching | 2026-11-18 |
| huggingface.co/zai-org/GLM-5.3 | Model card, bilingual training statement | 2026-11-18 |
| github.com/zai-org/ZCode (pushed 2026-11-16) | Harness config, provider schema, batch isolation | 2026-11-18 |
| github.com/musistudio/claude-code-router (pushed 2026-11-16) | Maintained multi-model routing plane with Z.ai support | 2026-11-18 |
| aihubmix.com GLM-5.3 hands-on (2026-08-14) | Verified quirks: silent fallbacks, tool_choice none, ranges | 2026-11-18 |
| artificialanalysis.ai/models/glm-5-3 and /glm-5-3-flash | Intelligence Index, cost per task, TTFT, cache discount | 2026-11-18 |
| reinvently.co.uk Featherbench page | Per-task pass rates and costs, small-sample caveats | 2026-11-18 |
| verdent.ai GLM-5.3 review | Public DeepSWE check, resolution-rate-not-efficiency verdict | 2026-11-18 |
| wagtail.org/blog/one-month-on-glm-53-flash (2026-10-02) | One-month practitioner run, 450M-token incident | 2026-11-18 |
| blog.cloudflare.com/kv-cache-exposure-remediation (2026-10-26) | Cross-tenant KV leak, host-picking lessons | 2026-11-18 |
| developer.nvidia.com GLM-5.3 serving post (2026-11-14) | Self-host throughput and tuning method | 2026-11-18 |
| HN threads via Algolia (items 49294997, 49449507) | Practitioner sentiment, congestion and looping reports | 2026-11-18 |
| reddit.com r/SillyTavernAI 1vsokwq (2026-08-19) | Minimal server-side prompt extraction | 2026-11-18 |
| reddit.com r/cursor 1uhnvid (search-summary only) | GLM-5.2 language-drift reports | 2026-11-18 |
| github.com/zai-org/GLM-4.5 + resources | Lineage: parsers, thinking-mode history | 2026-11-18 |
| github.com/zai-org/GLM-skills, zai-coding-plugins, MetaGLM repos | Ecosystem freshness verdicts | 2026-11-18 |
| docs.z.ai/devpack/overview + devpack/credits-pack (re-read 2026-12-26) | Credits Pack overflow layer (10k/30k/70k, 3 per calendar month, 2-month validity, auto-deduction order, excess waived, off-peak applies), Reset Card distinction, first-party promo dates 2026-11-24 to 2027-01-31 (extended, verified live 2026-12-26) with the struck standing Flash table | 2026-12-26 |
| docs.z.ai/devpack/latest-model (re-read 2026-12-19) | 1M context requires `[1m]` plus `CLAUDE_CODE_AUTO_COMPACT_WINDOW=1000000` | 2026-12-19 |
| zcode.z.ai/en/changelog | 4.1.2 two-tier default (5.4 main agent, Flash default subagents), 3.19.1 reply-language setting, 4.2.1 resume-drift acknowledgment, 4.2.0 booster packs | 2026-12-19 |
| github.com/zai-org/GLM-5 issues #177/#187/#188/#190 | Long-horizon rigor, multilingual degradation, tool-argument omission, the max_tokens budget floor (~5k thinking tokens on high/max) | 2026-12-19 |
| github.com/zai-org/feedback issues #1808/#1809/#1839/#1841/#1844/#1846 | ~900k context brick, compaction self-rescue failure, OAuth staleness, campaign claim bugs, 5.4 slowness, claim-succeeded-without-crediting | 2026-12-19 |
| jia.je coding-plan knowledge base (updated 2026-12-19) | CNY tier prices, promo corroboration, upgrade-refreshes-points asymmetry, 512k client-context recommendation | 2026-12-19 |

## GLM-5.4 release (2026-11-23)

| Source | What it supported | As-of |
|---|---|---|
| docs.z.ai/guides/llm/glm-5.4 | Plan availability, modalities, 1M/128K limits, effort vocabulary, the marathon-thinking admission | 2026-11-23 |
| z.ai/blog/glm-5.4 | Loop architecture (28 layers x 2 iterations, 750B scale), hybrid KV cache, 30B ablation claims, API and weights gated on a security assessment | 2026-11-23 |
| docs.z.ai/devpack/overview | Credit multipliers 4.6/1.1/16, exactly two-thirds of GLM-5.3's; off-peak 50% | 2026-11-23 |
| docs.z.ai/devpack/latest-model | All Coding Plan tiers serve 5.4; glm-5.4[1m]; effort remap table; 5.4-and-Flash multimodal statement | 2026-11-23 |
| docs.z.ai/guides/overview/pricing | No GLM-5.4 API row on release day; GLM-5.3 family prices for contrast | 2026-11-23 |
| news.ycombinator.com item 50609685 | Benchmark-absence reaction; lineage overthinking measurements (118k to 274k output tokens, 5.1 to 5.2); the AA 32-versus-23 effort reference for 5.3 | 2026-11-23 |
| github.com/zai-org/GLM-5 #183; zai-org/feedback #1628, #1629, #1630 | Day-one 5.4 endpoint bugs (529 on anthropic-beta headers; a deterministic 429 on one system-prompt string; reconnect stalls) and the interactive-latency report | 2026-11-23 |
| huggingface.co zai-org listing API; openrouter.ai models API | No weights and no OpenRouter listing on release day | 2026-11-23 |
| Reddit day-one threads (titles and summaries only; bodies blocked) | Coding-strong, writing-weak sentiment; thinking-loop reports; all single-source | 2026-11-23 |

## Harness and fleet literature

| Source | What it supported | As-of / published |
|---|---|---|
| anthropic.com/research/multi-agent-research-system | 90.2% gain, 15x/4x tokens, 80% variance, delegation rules, evals, resume-from-checkpoint | 2025-06-13 |
| anthropic.com/engineering/building-effective-agents | Workflows vs agents, simplest-solution rule | 2024-12-19 |
| anthropic.com/engineering/effective-context-engineering-for-ai-agents | Context rot, attention budget, JIT context, compaction, subagent 1-2k summaries | 2025 (undated) |
| anthropic.com/engineering/claude-code-best-practices | Deterministic vs non-deterministic layers, CLAUDE.md <200 lines, budgets, /usage | living doc, read 2026-11-18 |
| anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills | Code-vs-tokens economics, progressive disclosure | read 2026-11-18 |
| claude.com/blog/steering-claude-code (2026-06-18) | Seven-method table, subagents zero-context-cost, hooks bypass compaction | 2026-06-18 |
| code.claude.com/docs/en/sub-agents | Frontmatter, silent field-ignore, 15k description warning, concurrency 20 + do-not-retry, depth 3 | living doc, read 2026-11-18 |
| code.claude.com/docs/en/checkpointing | Checkpoint limits (subagent and shell changes not restored) | living doc, read 2026-11-18 |
| cognition.com/blog/dont-build-multi-agents (2025-06-12) | Share-context principles, single-threaded agent | 2025-06-12 |
| cognition.com/blog/multi-agents-working (2026-04-22) | Writes single-threaded, clean-context reviewer (2 bugs/PR, 58% severe) | 2026-04-22 |
| ampcode.com/how-i-use-amp (2025-05-15) | Small threads, 100k blur, new-thread advice | 2025-05-15 |
| opencode.ai/docs/agents | Deny-rule permissions, launch allowlist, config schema | living doc, read 2026-11-18 |
| cursor.com/docs/subagents and /docs/rules | Context-limit design rationale, faster-model parallel search, rules discipline | living doc, read 2026-11-18 |
| geminicli.com/docs/core/subagents | @-forcing, per-agent overrides | living doc, read 2026-11-18 |
| learn.chatgpt.com/docs/agent-approvals-security | Sandbox vs approval layers | living doc, read 2026-11-18 |
| manus.im Context Engineering post (2025-07-18) | KV-cache hit rate, 100:1 ratio, prefix rules, keep-errors-in, todo recitation | 2025-07-18 |
| github.com/humanlayer/12-factor-agents | Contact-humans-with-tools, launch/pause/resume, compact errors | read 2026-11-18 |
| humanlayer.dev writing-a-good-claude-md (2025-11-25) | Instruction budget 150-200, ignore-reminder injection | 2025-11-25 |
| uber.com efficient-software-factory (2026-08-27) | Cost equation, -34%/-52%, subagent-model top lever, 400k cap, MCP 50-70k, cache TTL split | 2026-08-27 |
| arxiv.org/abs/2510.04618 (ACE, 2025-10-06) | Evolving playbooks, brevity bias, context collapse | 2025-10-06 |
| platform.claude.com/docs/en/api/rate-limits | 429/retry-after vs 529 overloaded | living doc, read 2026-11-18 |
| saastr.com Replit incident coverage | DB deletion under prompt-only prohibition, fabricated fix | incident 2025-07 |
| gitclear.com AI code quality 2025 + 2026 (incl. the 2026 maintainability-gap research page) | Duplication and copy/paste trend data; 623M changes analyzed, dup +81%, copy/paste 15.7% of changed lines, error-masking +47% | 2025-02-04, 2026 |
| github.com/hesreallyhim/awesome-claude-code | Ecosystem index | read 2026-11-18 |
| ghuntley.com/ralph (2025-07-14) | Loop-technique boundary case | 2025-07-14 |
| vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals (2026-01-27) | Always-loaded index 100% vs skills 79% | 2026-01-27 |
| dev.to analysis of the 80% system-prompt cut (2026-07-28) | Secondary/single-source for that claim | 2026-07-28 |
| agents.md | Open instruction-format adoption | read 2026-11-18 |
| github.com/jezweb/roo-commander (archived 2026-05-04) | Boomerang delegation and its long-context failure | archived |

## The factory-theory pass (2026-12-19)

Merged from [research/yegge-factory-theory-2026-12-19.md](research/yegge-factory-theory-2026-12-19.md) (the report carries the full 25-row table with per-source verdicts; the gitclear row above now also covers that pass's 2026 research page).

| Source | What it supported | As-of / published |
|---|---|---|
| yegge.ai/feed.xml | Essay index and dates for the 2026 factory arc | read 2026-12-19; feed updated 2026-10-27 |
| sourcegraph.com/blog/the-death-of-the-junior-developer | CHOP thesis, seniority definition, 12-18 month timeline | 2024-06-24 |
| sourcegraph.com/blog/revenge-of-the-junior-developer | Six waves at ~5x each, agent pricing, 100+ agent fleets | 2025-03-22 |
| steve-yegge.medium.com: Welcome to Gas Town; The Anthropic Hive Mind | Orchestrator theory, GUPP, Merge Queue/Refinery, hive framing, Atom Moat | 2026-01-01, 2026-02-06 |
| yegge.ai essays: The Shape of Things to Come; Fences, not Sandboxes; Seats and Sunsets; The Counting House | Operator throughput and account rotation (13-22 accounts), fuel-efficiency levers, overfencing numbers, enterprise mirror | 2026-08-02 through 2026-10-27 |
| ai.engineer talk: Software Factories, Escape from Trash Mountain | Six orchestrators in 18 months, ~5B tokens/day, mid-2027 distillation prediction | 2026-11-24 |
| platform.claude.com Fable 5 overview; anthropic.com Fable 5.1 and 5.2 announcements | Fable line prices and dates ($10/$50; $8/$40, fast $16/$80); Opus 5.5 $4/$20 reference | living doc; 2026-09-15; 2026-11-09 |
| claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models | The 80% system-prompt cut's primary text; resolves the 2026-11-18 dead end (claude.com 308-redirects here) | read 2026-12-19; published 2026-07-24 |
| willbeddow.substack.com, Yegge's Paradox | The isolation counter-frame (service boundaries, tests-as-specs) | 2026-09-25 |
| oreilly.com (Stop Looking at Your Code); mikehadlow.com (Vibe Coding review); beyondwritingcode.com (You Aren't Steve Yegge); justin.abrah.ms (Gas Town wrap) | The skeptical record: taste as moat, cognitive debt, unrepresentativeness, solo adoption cost | 2026-01 through 2026-03 |
| news.ycombinator.com items 50736864 and 50822944 (via Algolia) | Factory-operator sentiment; ambient AI-executive skepticism | 2026-12-02, 2026-12-09 |

## Unknowns worth re-checking

- Whether the GLM-5 open bugs in the register (#142/#163 language
  bleed, #169 oneOf tool arguments, #170 low-effort QC, #177
  long-horizon rigor, #187 multilingual degradation, #188 tool-arg
  omission, #190 the budget floor) and the open feedback set
  (#1808/#1809/#1839/#1841/#1844/#1846) are fixed; all were open at
  fetch time (2026-12-19).
- A public per-tier rate-limit table: login-walled; only
  project-concurrency guidance is public.
- Cache TTL: unpublished ("reasonable time limits").
- Peak/off-peak framing: the overview (50% off-peak) and the revision
  notice (1x/3x) agree on the ratio but not the absolute base;
  reconcile against the dashboard before scripting schedules.
- RESOLVED 2026-12-19: the primary text of Anthropic's "80%
  system-prompt cut" post lives at
  claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/
  (the claude.com URL 308-redirects there); the dev.to analysis
  remains the secondary quotation of record.
- Quantified fleet-pruning studies: none published; the criterion in
  the literature is measured degradation.
- GLM-5.4: every benchmark score (none published on release day), the
  effort-versus-quality trade-off on 5.4, API pricing and general
  availability (security-assessment gated), weights date and license.
- GLM-5.4 per-task token burn versus GLM-5.3 on real audit dispatches:
  the audit-pilot metric, measured in the usage gauge's per-day model
  lines, not published anywhere.
- Whether Yegge's fuel-efficiency levers (cheaper-model routing,
  earlier handoff, smaller tasks, off-peak scheduling, cache
  discipline) measurably extend this fleet's quota: untested. The
  experiment design is Seats-and-Sunsets' lever list against Beddow's
  isolation requirements, in
  [research/yegge-factory-theory-2026-12-19.md](research/yegge-factory-theory-2026-12-19.md).

## Refresh guidance

Re-run the research quarterly, or immediately on any plan-tier
revision notice, model release, harness version jump, or promo end
date; the next promo end is 2027-01-31, when the Flash half-credit
promo is currently scheduled to expire (the originally scheduled
December 24-25 re-check window passed; the re-read of 2026-12-26
found the window extended to that date rather than reverted, so
reversion mechanics remain unpublished). Monitoring target: yegge.ai/feed.xml
monthly, for the promised Alamos essay and factory-skeleton
open-sourcing, and as the re-check trigger for whether Fable-class
seats ever fall to plan reach. The two highest-churn sections of this
guide are the peak/off-peak mechanics and the open-bug register;
everything else (fences, gates, context craft, routing principles)
has been stable across every source's publication date.
