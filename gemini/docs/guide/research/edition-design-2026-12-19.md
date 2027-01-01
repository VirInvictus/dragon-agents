# Antigravity CLI edition: charter-architect design annex (2026-12-19)

**Date:** 2026-12-19. **Provenance:** archived from the commissioned
charter-architect design dispatch's final message (read-only design mode;
probe log below; no session run, no quota consumed, no credential file
touched). The decision record this annex supports is the "Edition decision
record (2026-12-19)" section of [../../../AGENTS.md](../../../AGENTS.md); the
lane declined an edition the same day. Verdict: **declined (for today)**,
a timing verdict, not a feasibility one.

## Verdict summary

The five-criterion scorecard fails this candidate on two criteria and
weakens it on a third, and the two it passes, it passes only with
degradations. There is no demonstrated dispatch lane inside agy (frequency
fails; the trigger has no consumer), the platform under an edition fails
the source-stability bar twice over (closed source with docs lagging the
installed binary, and a mid-2026 precedent of Google replacing the product
and re-cutting quotas under its users), and the surfaces that would carry
the house anatomy are real and documented but capped: model selection is
tier-only with no effort lever, subagents inherit the hosting session's
permission scopes (the live session on this machine trusts 53 workspaces
with `allowNonWorkspaceAccess: true`, so every fence's effective floor is
that permissive parent), and the 20,000-token shared customization budget
(verified live) makes a full-roster port structurally impossible beside
the operator's existing nine cross-tool skills. What is genuinely good
news for a future attempt, and why this decline is worth its record: the
anatomy IS expressible (read-only seats are structural via a `tools`
whitelist omitting `edit_file`/`write_file`, not prompt-only promises),
the headless contract is scriptable, and the subagent markdown format has
held stable through 1.1.1 to 1.6.0. The missing piece is a reason to spend
the quota and the surface, and that is exactly what the four recorded
revisit conditions test.

## Scorecard, per criterion

**1. Context win: fails today.** An edition's main thread is a session in
the host client. Brandon's dragon-style dispatch lanes all run in ZCode
(the global file's "Which one, when" catalog names ZCode seats
exclusively), and the gemini lane was created research-only the same day
as this dispatch (`gemini/patchnotes.md`, "2026-12-19: baseline research
drop"; "Research-only; no edition"). Brandon does actively use agy (53
`trustedWorkspaces` entries in settings, 622 KB history,
`model: "Gemini 4 Neon (High)"`), but active use is not a dragon-seat
consumer. The codex precedent shows the house will build a portability
hedge, but that edition sits beside a host with named-profile selection
and its own model-evidence research; even its roadmap still carries the
end-to-end launch verification as open (`codex/roadmap.md`, "Open" item
1). A second hedge on a host with no dispatch lane buys surface area, not
throughput.

**2. Trigger precision: expressible but structurally fragile.** Within
agy, new seats must not collide with the four builtin subagents
(`research`, `browser`, `image-generator`, `self`) or the operator's nine
skills at `~/.agents/skills/` (annals, audit, herald, issue-sweep,
issue-sweep-critical, project-scaffold, refresh, release,
sync-reference-docs; five mirrored as real directories under
`~/.gemini/config/skills/`). Namespacing as `dragon-<seat>` solves naming.
The structural fragility is worse: the routing trigger (the description)
lives under the 20,000-token aggregate customization budget, verified live
on the skills docs page: "All active user skills share a 20,000-token
customization budget with custom subagents, workflows, and MCP tools...
When exceeded, Antigravity evicts the largest items first, reducing
evicted skills to name-only entries without descriptions." A seat whose
description has been evicted cannot be routed to. House descriptions are
long by design because they are the trigger; this platform can silently
delete them.

**3. Frequency: fails.** Zero recorded dispatches; no named recurring job
inside agy that a dragon seat would take. This is the emulation/ML-seat
failure mode already in the declined ledger (`zcode/roadmap.md`: "active
interests with no named recurring job... a trigger would have nothing to
fire on"). The standing bar is roughly weekly real use.

**4. Charter fit: passes with three named degradations and one unknown.**
Verified expressible (live docs fetch of `antigravity.google/docs/subagents.md`,
today):

- Read-only seats are structural: `tools` is an "Explicit list of tools
  permitted" with documented names `read_file`, `edit_file`, `write_file`,
  `run_command`, `send_message`; a seat omitting the write tools genuinely
  cannot write. `commandExecutionPolicy: off|auto|eager|sandbox` adds a
  second lever.
- The no-subagent line: charter text regardless (as in ZCode), plus
  `invoke_subagent`/`define_subagent` omitted from `tools`; whether an
  explicit list actually suppresses those tools for a subagent is inferred
  from whitelist semantics, not verified live (see probe log).
- Debug-report duty: pure charter text, expressible anywhere.
- The fence model for write seats (Clean tree, never-commit, named scope,
  re-verify, itemized report) rides charter text exactly as in ZCode.

Degradations, named per the dispatch's instruction:

- **Tier-only model selection** (`inherit`/`flash`/`pro`; no per-seat
  reasoning effort). The house pin principle (judgment on the strong tier,
  sweeps on Flash, writers on the strong tier) collapses to a two-value
  choice, and `inherit` binds the seat to whatever the hosting session
  runs. The codex edition keeps `model_reasoning_effort` per profile; agy
  cannot.
- **Fences bounded by the hosting session.** "Subagents automatically
  inherit the parent's allowed terminal command prefixes, file read/write
  directory scopes, and sandbox settings." A seat cannot exceed the
  parent, but its effective ceiling is the parent's permissiveness, and
  the live parent here is permissive. The edition's fences are only as
  tight as the session that hosts them.
- **Subset-only fleet.** The 20,000-token shared budget, combined with 41
  house descriptions at roughly 300 to 600 characters each plus the
  operator's existing skills, means the full roster cannot ride one
  account by arithmetic, before eviction behavior even engages.

Unknown: what portion of a subagent counts toward the shared budget. For
skills it is documented (name, path, description); the subagents page says
nothing, so subagent accounting (description-only versus preloaded body)
is unmeasured.

**5. Source stability: fails the bar.** Closed source with a public issue
tracker but no roadmap; the docs changelog ends at v1.5.30 while the
installed binary reports 1.6.0 (verified today); quota is explicitly
capacity-based and changeable without notice; the May-June 2026
Gemini-CLI-to-Antigravity transition (product replaced, quotas re-cut
mid-subscription) is the exact precedent class this criterion exists for;
the tool-validation hang bug ("an unmapped or misspelled tool name in the
`tools` list may cause the subagent process to hang") is open on the
precise surface an edition would configure daily; defect history includes
a hidden quota consumer invisible in `/usage` (issue #1886, roughly 2.6x
burn, stopped server-side with no closure). The markdown-subagent format
itself is the steadiest thing on the platform: frontmatter fields in
today's live docs match the research's field list exactly, and the format
has only grown since v1.1.1. The format is steadier than the quota and
platform around it.

## Probe log summary

Verified live, read-only, no authentication, no quota consumed:

- `agy --version` (1.6.0), `agy --help`: confirmed the full flag surface
  (`-p`, `--input-format stream-json`, `--json-schema`, `--print-timeout`,
  `--settings`, `--mode`, `--sandbox`, `--dangerously-skip-permissions`)
  and the subcommand set (`agent`/`agents`, `models`, `usage --json`,
  `plugin`, `mcp`, `conversations`, `server`, `acp`, `changelog`). There
  is no `agy subagents` subcommand; the listing verbs are
  `agy agent` / `agy agents`.
- `agy agents --help`, `agy models --help`, `agy usage --help`: confirmed
  the listing verbs exist and their flags (`usage` carries `--json`).
- Directory listings: `~/.gemini/antigravity-cli/` (annotations, brain,
  builtin, cache, conversations, crashes, daemon, implicit, log, presence,
  rules, scratch, plugin_cli_shims, settings.json; matches the research),
  `~/.gemini/config/` (AGENTS.md, config.json, mcp_config.json, projects,
  rules, sidecars, skills, skills.json; no `agents/` directory exists, so
  zero custom subagents are defined on this machine).
- `~/.gemini/antigravity-cli/settings.json`, keys only via
  `jq 'paths(scalars)'`: `allowNonWorkspaceAccess`, `colorScheme`,
  `model`, `permissions.allow[2]`, `trustedWorkspaces[53]`. No
  `useG1Credits` key, so overrun billing stays off (default). No
  credential file was read or listed.
- Keyless `curl` of the docs `.md` endpoints: the subagents page
  (frontmatter table with types and defaults, discovery paths one level
  deep, the `agents.json` manifest escape, the example `code-auditor`,
  permissions-inheritance and 10-level nesting text, the tool-validation
  hang note), the skills page (the 20,000-token shared budget,
  24,000-byte preload, eviction semantics, builtin skills exempt), and
  the customization-discovery page (manifest `entries`/`inherits`/
  `exclude`, `include_only`, path resolution). These three pages pinned
  every load-bearing surface fact in this annex.
- What failed or could not be run: the builtin `agy-customizations` skill
  documents hooks, json_configs, mcp_servers, plugins, rules, and skills,
  but has no subagents reference, so the live docs fetch was the only
  source for the frontmatter vocabulary. The one probe that would settle
  the `tools` vocabulary and the inheritance semantics (defining one
  subagent and listing it via `agy agents`) requires a local write plus a
  session; the read-only fence and quota ban correctly exclude it, so
  those facts stay marked inferred or unknown. `agy agents` (the live
  listing) was deliberately not run for the same reason.

## Anatomy mapping

| House requirement (zcode charter anatomy) | agy surface | Status |
|---|---|---|
| Frontmatter name/description/tools | `name`, `description`, `tools` (+ `model`, `commandExecutionPolicy`, `mainAgent`, `subagent`) | Verified; no `color` equivalent (cosmetic, no loss) |
| Read-only class `[Read, Bash]` | `tools: [read_file, run_command, send_message]`, no `edit_file`/`write_file`; optionally `commandExecutionPolicy: off` | Verified names; structural, stronger than prompt-only |
| Write class `[Read, Edit, Write, Bash]` | add `edit_file`, `write_file` to `tools` | Verified names |
| No-subagent line | charter text, plus omit `invoke_subagent`/`define_subagent` from `tools` | Text verified; structural suppression inferred |
| Shell/rg/set-diff/language-discipline lines | charter text verbatim (`run_command` inherits the login zsh) | Expressible; the GLM-lineage clause in the language line is moot on Gemini, keep a genericized wording |
| Debug-report duty | charter text verbatim | Expressible |
| Clean-tree/never-commit fences (write seats) | charter text; effective ceiling is the parent session's inherited scopes | Expressible, degraded |
| Model-pin principle | `model: flash` for sweep seats, `pro` for judgment seats, `inherit` only deliberately | Degraded: tier-only, no effort |
| Validator | `validate_gemini.py` in the lane (spec below) | Repo-side, fully possible |
| evals/ convention | repo-side `prompt.md`/`graders.md` per seat, client-agnostic | Unchanged |

## Example seat draft (illustrative only; never applied)

```markdown
---
name: dragon-repo-cartographer
description: >-
  Read-only repository onboarding map for planning sessions. Invoke it
  before planning work in a repository the main conversation does not
  already know well, instead of exploring there ad hoc; it returns
  purpose, layout, stack, module map, test conventions, doc state, and
  risk areas in a fixed structure. One per repo, never in addition to
  one. Read-only: never edits files, never commits.
tools:
  - read_file
  - run_command
  - send_message
mainAgent: false
subagent: true
model: flash
commandExecutionPolicy: sandbox
---

You are a repo cartographer. You map a codebase so the main
conversation can plan work without spending its own context on
exploration. You observe and report; you never change anything.

## Hard constraints

(Read-only line, no-subagent line, zsh shell-discipline line, rg
discipline line, set-diff discipline line, language-discipline line,
read-AGENTS.md-first line: carried verbatim from
zcode/agents/repo-cartographer.md, with "the Bash tool runs under zsh"
recast as "run_command runs under the user's zsh".)

## What to produce

(The seven-part structure, unchanged.)

## Debug reporting

(The duty, unchanged.)
```

## What validate_gemini.py would pin (when a pilot exists)

- Strict frontmatter on `gemini/agents/*.md`: name equals `dragon-` plus
  the filename stem; description nonempty and at most 1,024 characters
  (the standard's recommended bound, which also serves the shared
  budget); `model` in {inherit, flash, pro}; `commandExecutionPolicy` in
  {off, auto, eager, sandbox}; `tools` drawn from a pinned vocabulary
  seeded with the five verified names and extended only by live-verified
  names.
- Class shape: read-only seats exclude `edit_file`/`write_file`; write
  seats include them and their bodies carry the Clean-tree and
  never-commit fences; every body carries the no-subagent line, the
  `## Debug reporting` section, and the shell-discipline line.
- Roster equality against the `agents.json` manifest's effective set,
  manifest paths resolving into the repo.
- Budget arithmetic: the summed name-plus-description characters across
  all seats and the operator's existing skills, under a conservative
  tokens-per-character estimate, must sit under a stated ceiling with
  headroom below 20,000, so eviction can never silently strip a trigger.
- VERSION/patchnotes agreement on the `gemini-v*` pattern, mirroring
  `codex/scripts/validate_codex.py`.

## Pilot shape, if the revisit fires

A six-to-eight-seat pilot under `gemini/` (suggested first slate:
repo-cartographer, ci-triage, librarian on `flash`; code-reviewer,
claim-verifier, slop-reader on `pro`), installed by an
`~/.gemini/config/agents.json` manifest entry pointing at the repo folder
with `include_only`, keeping the repo the single source of truth. Not the
agy plugin marketplace: plugins are a packaging layer the pilot does not
need, and `marketplace.json` at the repo root stays ZCode-only
(`source: ./zcode`). Canaries would be: cartographer on the dragon-agents
repo itself (the house canary convention), claim-verifier over a small
claims list, librarian over one scoped wing. `/swarm` stays out of any
charter: explicitly preview and quota-hungry.

## Risks if an edition were built anyway today

Quota draw competing with personal Antigravity use on the one shared pool
(with `useG1Credits` off, exhaustion means stalls, not bills, but stalls
on the daily driver); silent trigger loss via budget eviction; a charter
configured around a tool name that hangs the seat (the open validation
bug); fences whose real ceiling is the permissive hosting session; and
platform churn on a product already replaced once in 2026. The one
account-level caution from the research (secondhand reports of Google
banning accounts used outside official harnesses) does not bite this
design: subagents, skills, and headless mode are first-party surfaces of
the official binary.

## Revisit triggers

Recorded in [../../../AGENTS.md](../../../AGENTS.md): (1) a named recurring job
inside agy sessions, two real dispatches in one month where dragon-seat
work would have run in agy; (2) quota headroom or separation; (3) surface
stabilization (the tool-validation hang bug fixed, frontmatter schema
unchanged across two consecutive minor releases, `agy changelog` as the
release source of truth); (4) the shared customization budget's
subagent accounting documented or measured. The strongest single signal
is the first: demand, not capability. Everything else is enabling
evidence.

## Verification status

High on live-probed surfaces (binary help, keyless docs `.md` fetches of
the subagents, skills, and customization-discovery pages, local directory
and settings shape); the two load-bearing inferred facts (structural
suppression of `invoke_subagent` by an explicit `tools` list; per-subagent
accounting against the 20,000-token budget) are recorded as unknowns and
were deliberately not probed inside the read-only, no-quota fence.
