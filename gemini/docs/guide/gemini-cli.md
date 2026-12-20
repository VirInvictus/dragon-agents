# The gemini CLIs: two products, one machine

The distilled operator page for Google's agent CLIs on this machine.
Every claim is sourced in the research appendix
[research/antigravity-cli-2026-12-19.md](research/antigravity-cli-2026-12-19.md)
(section numbers and [S-n] source ids refer to it); the merged
citation table is [references.md](references.md). The lane is
research-only: this page is prose the lane ships, no edition exists,
and the 2026-12-19 design dispatch declined one (revisit conditions
in [../../AGENTS.md](../../AGENTS.md)).

## The two-CLI split

Two products, never conflated:

| | `gemini` (open source) | `agy` (Antigravity CLI) |
|---|---|---|
| Installed | 0.74.0 (stable 0.74.1) | 1.6.0 |
| Auth | oauth-personal | Google account plan quota |
| Model | `gemini-3.1-pro-preview` | Gemini 4 Neon (High) |
| Quota model | 1,000 requests/day free login | work-based, 5-hour/weekly windows |
| Settings | `~/.gemini/settings.json` | `~/.gemini/antigravity-cli/settings.json` |
| Source | open repo, active | closed binary, public issue tracker |

For unpaid and Google One tiers the OSS CLI was replaced by agy on
2026-06-18; both binaries remain alive and independent (report §1).
The settings files are separate, the data homes are separate
(`~/.gemini/` versus `~/.gemini/antigravity-cli/`), and the docs
homes are separate (geminicli.com versus antigravity.google/docs).

## Version floor and release truth

Keep agy at or above **v1.5.31**: the background-task log rewrite
bug (issue #1641) amplified a 25 MB log into 287 GB in 3.5 hours and
was live through v1.5.30; the fix landed in v1.5.31 and the installed
1.6.0 carries it (report §4.5). Treat `agy changelog` as the release
source of truth: the docs changelog page lags the release train by at
least two versions (it ended at 1.5.30 while the binary reported
1.6.0), and what 1.6.0 changed is itself unrecorded.

## Models worth knowing

The Gemini 4 family (report §2.1): Carbon is the flagship
($4/$20 per M), Neon the balance pick ($3/$15, 1M API but 512K
in-product, default for new conversations on plans that include it),
Hydrogen and Helium the fast pair ($1.50/$7.50 each; Helium is the
Free/Plus default and shipped 2026-12-18). API billing counts
thinking tokens and internal tool instructions; caching is implicit
only at a 95% read discount; cache writes start costing 1.25x base
input on 2027-01-12.

Effort: most models run Low/Medium/High, with Extra High on Neon,
Helium, and Hydrogen; the local binary accepts six `--effort` values,
a superset the docs do not explain per-model. Selection runs through
`/model`, `--model`, or settings, and model changes mid-run leave the
old model finishing its current turn. Scripting wrinkle: settings
carry the display-name form ("Gemini 4 Neon (High)") while flags take
identifiers (`gemini-4-neon`) — know which surface you are talking to.

## Quota: work-based, capacity-gated, one pool

Plan quota correlates with work done, not request count; Free/Plus
refresh weekly (Helium and Hydrogen only) while Pro/Ultra refresh on
5-hour windows up to a weekly cap, and every model including paid
third-party ones draws from one shared pool. Limits are
"primarily determined by available capacity" and change without
notice (report §2.5). Three operator rules follow:

- **Observe before and after waves**: `agy usage --json` around any
  parallel or unattended run; `/usage` and `/credits` interactively.
- **Keep `useG1Credits` off** unless overrun billing is a deliberate
  choice; it gates AI-credit spending past baseline quota.
- **Know the hidden-consumer signature** (issue #1886): safety
  pre-check failures escalated tool calls to a heavy reviewer model,
  billing roughly 2.6x normal burn against plan quota and invisible
  in `/usage`; escalations appear to have stopped server-side around
  2026-12-04 without official closure. Quota draining faster than
  visible turns justify is that signature until proven otherwise;
  single read-only commands instead of chained shell reduce
  pre-check triggers.

## Headless: the driver pattern

For any scripted use (report §4.1): `-p` runs one turn;
`--input-format stream-json` drives multi-turn sessions in one
process (explicitly faster than repeated `--continue` launches —
startup is paid once and the conversation stays warm); `--json-schema`
returns parseable structured output; `--print-timeout` time-boxes;
`--settings` overrides per seat without touching the file. The
envelope carries `status`, `usage` (thinking and cache counts), and
`duration_seconds`. The failure contract is documented and small:
exit 0 success, exit 1 malformed stream input, exit 2 control-event
misuse; non-zero failures put the reason on stderr and in
`status`/`error`. Headless has no prompts — set `--mode` explicitly,
because since v1.5.7 an unset agent mode means auto mode.

## Permissions posture

Scoped rules, never blanket approval (report §4.1, §4.5):
`permissions.allow` entries like `command(git)` or
`command(regex:npm run (build|lint|test))` pre-authorize exact tools;
`toolPermission: proceed-in-sandbox` plus `enableTerminalSandbox:
true` keeps auto mode reversible. Never `--dangerously-skip-permissions`
in automation — the HN record documents that failure mode. The trap
that bites scripts: soft-denied tools still exit 0 with a stderr
notice naming the tool, so parse stderr, not just the exit code.

## Context and cost practice

Standing hygiene (report §4.2, §4.4): `/compact` at milestones
(optionally with a next-step instruction), fresh threads per task,
`/rewind`, `/fork`, `/resume` for experiments, and
`agy conversations compact` for offline hygiene. Effort policy:
default levels for routine work, xhigh reserved for audit-grade
tasks, and no effort changes mid-thread (the prefix-cache-miss
mechanism behind that last rule is secondhand, but the hygiene is
harmless either way). Cost levers in order: model tier (the fast
pair is a third of Carbon's price), effort level, and the
Orchestrator pairing; all Gemini 4 API billing counts thinking
tokens, so effort is spend.

## Skill budgets, if roster content ever ports

The skill format follows agentskills.io, and the budgets are hard
(report §3.5): a 24,000-byte preloaded body truncated from the
bottom, descriptions under 1,024 characters, and a shared
20,000-token customization budget across skills, subagents,
workflows, and MCP tools that evicts largest-first. Anything ported
from the dragon-agents roster fits inside those ceilings or it does
not load whole.

## The OSS gemini CLI, briefly

Pin models with `GEMINI_MODEL` when reproducibility matters
(precedence: `--model` > env > settings > default auto); enable
`general.checkpointing.enabled` if it sees scripted use (shadow git
snapshots, `/restore`); the free login tier counts 1,000
requests/day. It has model routing with fallback — which agy lacks
in headless and on BYOK keys — but is explicitly "not optimized for
Gemini 4 Neon" and locked out of the newest models (report §2.6,
§5).

## Fleet maturity, in one paragraph

The assessment inputs live in the report (§5); the edition decision
they fed was declined on 2026-12-19 with revisit conditions recorded
in [../../AGENTS.md](../../AGENTS.md). The short version: subagents
(markdown-defined, worktree-isolated, flash/pro tiers, 10-level
nesting) are the credible foundation; `/swarm` is preview-grade and
explicitly quota-hungry; per-subagent effort does not exist; one
Google account is one quota pool across every surface; and the
closed-source platform risk is real, with the May-June 2026
transition as precedent.
