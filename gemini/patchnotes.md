# gemini patchnotes

Notes for the gemini lane (Antigravity CLI and Gemini CLI research, and any
future edition work), newest at top. Dated entries only; this lane has no
version tags until an edition exists to tag.

## 2026-12-31: edition conditions checked again

The edition stays declined. [AGENTS.md](AGENTS.md) records the status of all
four conditions. The hang on a misspelled tool name is fixed in `agy` 1.6.7,
but the weekly Gemini limit was nearly used up by normal work. The README no
longer names CLI versions, which go stale.

## 2026-12-20: distilled guide page

### gemini/docs/guide/ exists: the Antigravity CLI research becomes operator guidance

The lane's first distilled page lands, mirroring the codex/ and zcode/
layout: gemini-cli.md distills the 2026-12-19 research report into the
two-CLI split, the agy version floor, models, quota mechanics, the
headless driver pattern, the permissions posture, context and cost
practice, skill budgets, and the OSS CLI subsection, with
references.md merging the report's citation table. This carries the
worklist from issue #73: the ten deferred recommendations (the
edition-decision item was already recorded 2026-12-19 by the design
verdict; the two-CLI split's remaining half is the distilled content
here; the report stays the assessment-inputs appendix). The lane is
research-only; dated entries, no version tags.

## 2026-12-19: edition design dispatch

### Antigravity CLI edition declined on the scorecard; revisit conditions recorded

The commissioned charter-architect design dispatch declined a third
dragon-agents edition for the Antigravity CLI. Frequency fails (no
recorded dispatch lane inside agy; the gemini lane was created
research-only the same day), source stability fails (closed source;
the docs changelog ends at v1.5.30 while the installed binary reports
1.6.0; quota explicitly capacity-based and changeable without notice;
the May-June 2026 Gemini-CLI-to-Antigravity replacement precedent; the
open tool-validation hang bug on the exact `tools` surface an edition
would configure), and charter fit passes with named degradations:
model selection is tier-only (inherit/flash/pro, no per-seat effort),
subagents inherit the hosting session's permission scopes so every
fence's effective ceiling is the parent's permissiveness, and the
20,000-token shared customization budget (verified live on the skills
docs page: shared across skills, subagents, workflows, and MCP tools,
largest-first eviction to name-only entries) caps any edition at a
curated subset beside the operator's existing nine cross-tool skills.
The house anatomy is structurally expressible (read-only seats via a
`tools` whitelist omitting edit_file/write_file plus
commandExecutionPolicy; the debug-report duty as charter text), so the
decline is a timing verdict, not a feasibility one. Four revisit
conditions recorded in AGENTS.md; when they fire, a six-to-eight-seat
pilot under gemini/, never a full-roster port. Probe evidence:
read-only help surfaces, keyless docs fetches of the subagents,
skills, and customization-discovery pages, directory listings, and a
keys-only settings.json read; no session run, no quota consumed, no
credential file touched. The full design annex is preserved at
[docs/guide/research/edition-design-2026-12-19.md](docs/guide/research/edition-design-2026-12-19.md).

## 2026-12-19: baseline research drop

### Antigravity CLI research lands as the lane's first file

`docs/guide/research/antigravity-cli-2026-12-19.md` (31 sources): the
two-product lineage (OSS `gemini` 0.74.x; closed-source `agy`, announced
2026-05-19, replaced Gemini CLI for unpaid tiers 2026-06-18, installed
1.6.0 with the v1.5.31 disk-write fix), the Gemini 4 family (Carbon,
Neon, Hydrogen, Helium) with pricing and quota mechanics, headless
stream-json driving, subagent and swarm surfaces, the two material
defects (the fixed 287 GB log bug; the open #1886 hidden quota drain),
and the fleet-maturity assessment a future edition decision would weigh.
Folder scaffold added the same day: this patchnotes, README.md, and
AGENTS.md. Research-only; no edition.
