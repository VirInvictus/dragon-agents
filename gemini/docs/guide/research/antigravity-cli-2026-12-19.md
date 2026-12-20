# Google Antigravity CLI (agy): lineage, models, configuration, and optimization surface

**Date:** 2026-12-19. **As-of:** every web source below was fetched live on 2026-12-19 (EST). GitHub issue timestamps are UTC and quoted as filed. Publication dates are given where the page states them. Local observations were made on this machine the same day and are cited as [L]; no credential-bearing file was read.

**Freshness note:** two surfaces moved under this report's feet while it was being written. Gemini 4 Helium shipped to all Antigravity plans on 2026-12-18, the day before the as-of date [S14]. The Antigravity docs changelog page lists CLI v1.5.30 (2026-12-12) as its newest entry, but the installed binary on this machine reports 1.6.0 [L] and the 287 GB disk-write fix landed in v1.5.31 per its GitHub issue and the HN thread tracking it [S23][S24], so the docs changelog lags the release train by at least two versions. Quota mechanics are explicitly capacity-based and changeable by Google [S8]. Treat anything quota- or version-adjacent as having a shelf life measured in weeks.

**Question as dispatched:** deep research on Google's Antigravity CLI (the terminal agent, not the Antigravity IDE GUI), its models, and its optimization surface as of 2026-12-19: product lineage, the Gemini 3.x/4 model line with context, output, pricing, quota and fallback mechanics, configuration and agent surfaces, headless and optimization practices, and a maturity assessment for a dragon-agents-style multi-agent operation.

---

## Findings first

1. **There are two products, and this machine runs both.** The open-source Gemini CLI (`gemini`, repo `google-gemini/gemini-cli`, v0.74.0 installed, v0.74.1 stable as of 2026-12-17) continues as an active open project [S1][S2][L]. The closed-source Antigravity CLI (`agy`, installed at 1.6.0) is its successor on Google accounts: for the unpaid tier and Google One users, "Gemini CLI was replaced by Antigravity CLI on June 18th, 2026" [S1][S16]. The Antigravity CLI was announced 2026-05-19 alongside Antigravity 2.0 at I/O 2026 [S14][S23b].
2. **The Gemini 4 family is the current line: Carbon (flagship), Neon (balance), Hydrogen and Helium (fast tiers), all November-December 2026 releases** [S14]. Neon: 1M token context, 64K synchronous output (1M via background long decode), $3/M input, $15/M output, $0.15/M implicit cache [S3][S4][S20]. In the Antigravity product, Neon and Helium run at 512K context, half the API window [S9].
3. **The operator's active agy settings select "Gemini 4 Neon (High)"**, matching Neon's role as the default model for new conversations on plans that include it, with High as its default thinking level [L][S4][S9]. The OSS `gemini` CLI's separate settings select `gemini-3.1-pro-preview` via oauth-personal [L], a February 2026 model that is now enterprise-only inside Antigravity [S9][S27].
4. **Quota on personal plans is work-based, not request-based.** Free/Plus: weekly refresh, Helium and Hydrogen only. Pro and Ultra: 5-hour refresh windows up to a weekly cap, all frontier models sharing one pool [S8]. The old Gemini CLI free tier counted 1,000 requests/day; that model is gone for agy [S16]. AI-credit overages exist for Pro/Ultra, gated by the `useG1Credits` setting [S8][S28].
5. **Headless mode is genuinely scriptable**: `-p` print mode with `text`/`json`/`stream-json` output, `stream-json` NDJSON stdin for multi-turn sessions in one process, `--json-schema` structured output, per-turn `result` events carrying status, usage, and duration, and a documented exit-code contract (0 success; 1 input error; 2 control-event misuse) [S10].
6. **A native multi-agent surface exists and is usable but immature**: custom subagents (markdown files, per-agent model `inherit`/`flash`/`pro`, isolated or worktree workspaces, max nesting 10) [S12], and `/swarm` (coordinator, named workers, automatic verifiers and a monitor, shared message board), which is explicitly in preview and "uses quota much faster than a single conversation" [S11].
7. **Two documented defects matter for any fleet**: the background-task log rewrite bug that wrote 287 GB in 3.5 hours (fixed in v1.5.31; the installed 1.6.0 carries the fix) [S23][S24], and the still-open issue #1886, where safety pre-check failures escalated tool calls to a heavy reviewer model billed against plan quota at roughly 2.6x normal burn, invisible in `/usage`; the escalations appear to have stopped server-side around 2026-12-04 with no official closure [S25].
8. **Community cost practice converges on context hygiene**: compact at milestones, start fresh threads, prefer lower-tier models for routine work, and avoid changing effort mid-thread (claimed to cause silent prefix-cache misses; secondhand) [S13][S29].
9. **Google's public issue tracker for the closed-source CLI exists** (`google-antigravity/antigravity-cli` on GitHub) and is where both defect investigations above live [S24][S25]; the source itself is closed (a Go binary per secondhand coverage) [S30].
10. **For a fleet, the hard edges today**: no per-subagent effort control (model tier only), swarm in preview with no stability contract, quota pools shared across every surface of one account, no automatic model fallback on BYOK keys, and a documented history of quota-behavior changes landing without notice [S9][S11][S21][S25].

## 1. Product lineage and current shape

**Timeline of the transition.** Antigravity launched in November 2025 as an agent-first IDE alongside Gemini 3 (background; this report is scoped to the CLI). On 2026-05-19, Google I/O 2026 brought Antigravity 2.0 (a rework of the product around an agentic chat surface, App v2.0.1 in the changelog) and announced the Antigravity CLI; the HN submission of the launch post dates to 2026-05-19 [S14][S23b]. The cutover for the old CLI's users came 2026-06-18: "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026" [S1][S16]. The May-June 2026 window was loud: a 771-point HN thread ("Google's Antigravity bait and switch") documents the 2.0 rework breaking workflows, quota reductions on the $20 plan (one commenter: 33x to 4x), and the irony of Google dropping an open-source CLI for a closed-source one [S21].

**Both CLIs remain alive.** The open-source repo is active on three channels (nightly v0.76.x, preview v0.75.x, stable v0.74.1 as of 2026-12-17), with current work on sandbox hardening, MCP discovery fail-fast behavior, and shell-parsing correctness [S2]. Its docs note it "has not been optimized for Gemini 4 Neon" and steer users to Antigravity for that model [S1][S16]. The Antigravity CLI's own changelog begins its detailed history at v1.1.1 (2026-07-10) with a v1.0.0 anchor in the index, and its 1.5.x line carried the load through the fall: v1.5.0 (2026-11-04) added the ACP server mode and remote agent sessions; v1.5.5 the swarm preview; v1.5.7 auto mode as the default agent mode; v1.5.13 Gemini 4 Neon support; v1.5.22 the `agy usage` subcommand; v1.5.28 `agy login`/`logout` [S14].

**Naming and docs homes.** The current product is "Antigravity CLI", binary `agy`, versioned separately from the desktop app (App v2.42.0 and CLI v1.5.30 were current when the changelog page was last updated; the local binary is 1.6.0) [S14][L]. Official docs live at antigravity.google/docs, with the CLI sections under `/docs/cli/` (reference, headless, modes, best practices, conversations, credits, ACP, status line, vim mode) [S6]. The OSS Gemini CLI's docs live at geminicli.com/docs [S1][S16]. Secondhand coverage describes agy as a closed-source Go binary [S30]; consistent with the local observation of a single multi-megabyte static `webm_encoder` helper and Go-style subcommand surface in `~/.gemini/antigravity-cli/bin/` [L], but the provenance claim itself is secondhand.

**Local shape on this machine** [L]: `/usr/local/sbin/gemini` is the npm package `@google/gemini-cli` (symlink into `/usr/local/lib/node_modules/`), reporting 0.74.0, with data home `~/.gemini/` (settings.json, commands/, skills/, config/, memory/, history/, oauth files not read). `~/.local/bin/agy` reports 1.6.0, with data home `~/.gemini/antigravity-cli/` (annotations, brain, builtin, cache, conversations, crashes, daemon, implicit, log, presence, rules, knowledge, scratch, plugin_cli_shims, conversation_summaries.db at 10 MB, history.jsonl at 622 KB). An older `~/.gemini/antigravity/` directory (May 2026 timestamps) is the IDE-era leftover the dispatch described.

## 2. Models

### 2.1 The Gemini 4 family (current)

| Model | Released | Context | Max output | API price per M (in / out / cached) | Positioning |
|---|---|---|---|---|---|
| Gemini 4 Carbon | 2026-11-10 [S14] | 1M [S19] | 64K / 1M [S19] | $4.00 / $20.00 / $0.20 [S20] | hardest long-horizon projects; strongest reasoning [S3][S19] |
| Gemini 4 Neon | 2026-11-18 [S14] | 1M API [S3][S19]; 512K in Antigravity [S9] | 64K sync, 1M background long decode [S3][S19] | $3.00 / $15.00 / $0.15 [S4][S20] | balance of depth and efficiency; an adaptation of Carbon [S3]; default for new conversations on plans that include it [S9] |
| Gemini 4 Hydrogen | 2026-11-12 [S14] | 1M (AI Studio table; no detailed page fetched) [S19] | 64K / 1M [S19] | $1.50 / $7.50 / $0.075 [S20] | fast everyday execution; default Orchestrator executor [S9] |
| Gemini 4 Helium | 2026-12-18 [S14] | 512K in Antigravity [S9]; 1M API [S19] | 64K / 1M [S19] | $1.50 / $7.50 / $0.075 [S20] | fast, high-efficiency, built for focused execution; default on Free/Plus [S9] |
| Gemini 4 Argon | 2026-10-13 [S14] | not published in fetched sources | not published | not published | enterprise-only inside Antigravity [S9]; Neon's safety framework is carried forward from it [S3] |

Neon detail worth keeping: knowledge cutoff March 2026; text, image, audio, video in, text out; vendor-reported scores include AA Intelligence Index 61 at Extra High (claimed #3 overall), AA Coding Agent Index 58.6 (claimed #1), Terminal-Bench 4.1 65.2%, and a claimed 32% lower cost per task than Carbon at the default High level [S3][S4]. All Gemini 4 API billing counts "thinking tokens and internal tool system instructions", caching is implicit-only at a 95% read discount, and cache writes start costing 1.25x the base input rate on 2027-01-12 [S20].

The model-card and blog pages agree on family ordering (Carbon deepest, Hydrogen/Helium fastest, Neon between); one search-engine summary reversed it, and the primary pages win.

### 2.2 The Gemini 3.x line (what the operator's OSS CLI runs)

- **Gemini 3 Pro**: launched November 2025 in preview (blog title "A new era of intelligence with Gemini 3"; secondhand, the post URL was not surfaced). Its preview API endpoint is now listed under deprecated/shut-down models [S19].
- **Gemini 3 Flash**: launched December 17, 2025 (per the Google blog) at $0.50/M input and $3/M output, roughly 3x faster than Gemini 2.5 Pro with about 30% fewer tokens at its highest thinking level, SWE-bench Verified 78%, and available in Gemini CLI in preview from day one [S26].
- **Gemini 3.1 Pro (preview)**: model card published 2026-02-19; built on Gemini 3 Pro; 1M input, 64K output; multimodal in, text out; vendor-reported gains over 3 Pro Thinking include ARC-AGI-2 77.1% (from 31.1%), Terminal-Bench 2.0 68.5% (from 56.9%), SWE-Bench Verified 80.6% [S27]. API pricing is context-tiered: $2/$12 per M up to 200K context, $4/$18 above [S20]. Inside Antigravity it is enterprise-only [S9].
- **Gemini 3.5-3.8 Flash** (2026-05-19, 2026-07-21, 2026-08-13, 2026-09-02): the incremental Flash line through 2026, enterprise-only inside Antigravity [S14][S9].

The local OSS CLI runs `gemini-3.1-pro-preview` under `oauth-personal` [L]. Whether the free login tier actually serves 3.1 Pro (versus routing "across the Gemini model family as determined by Gemini CLI" per the quota page) is untested here; flagged in Unknowns [S16].

### 2.3 Third-party models and Orchestrator

Antigravity on Pro/Ultra also serves Claude Sonnet 5.5 (thinking) and Claude Opus 5.5 (thinking); image generation tasks route to Nano Banana 2 regardless of the selected model [S9]. The Orchestrator is a compound mode: a planner (Neon default; Carbon or Claude Opus 5.5) paired with an executor (Hydrogen default; Helium, Neon, or Claude Sonnet 5.5), with automatic mid-task hand-offs; headless and enterprise invoke it as `gemini-pro-orchestrator`; `/effort` does not apply to it [S9]. Enterprise deployments are pinned to Carbon (High) planning with Hydrogen (High) execution [S9].

### 2.4 Effort levels, model selection, and identifiers

Most models expose Low, Medium (default), High; Neon, Helium, and Hydrogen add Extra High (xhigh) [S9]. The local binary exposes six `--effort` values (none, low, medium, high, xhigh, max), a superset the docs do not explain per-model [L][S9]. Selection paths: interactive `/model`; session flag `--model` with identifiers like `gemini-4-neon`, `gemini-helium`, `gemini-4-neon-xhigh`, or `--effort xhigh`; persistence via settings [S9][S7][L]. Model changes mid-run leave the old model finishing its current turn [S9]. The OSS gemini CLI resolves model by precedence `--model` > `GEMINI_MODEL` env > `model.name` in settings > optional local Gemma router > default `auto` [S17].

### 2.5 Quota and rate-limit mechanics

Per the plans page [S8]:

- Free / Google AI Plus: "a meaningful quota, refreshed weekly", plus a weekly rate limit; Helium and Hydrogen only.
- Google AI Pro (paid): "a high, generous quota, refreshed every five hours until the weekly limit is reached"; higher weekly cap; Neon, Carbon, Helium, Hydrogen, and paid-tier third-party models all draw from one shared pool.
- Google AI Ultra: same 5-hour refresh shape, highest weekly limits.
- Limits are "primarily determined by available capacity", correlate with work done rather than prompt count, and change without notice.

Overages: Pro/Ultra can burn AI credits at Gemini Enterprise consumption pricing once baseline quota is exhausted, gated by the CLI's `useG1Credits` setting (default observed off locally; the docs recommend deciding deliberately) [S8][S28][L]. A personal Gemini API key can instead bill local conversations per token (CLI: `modelProvider: "gemini"` plus `GEMINI_API_KEY`, custom endpoint via `GOOGLE_GEMINI_BASE_URL`) [S8][S9]. The old request-counting tiers survive only in the OSS CLI docs: 1,000 requests/day free login, 250/day unpaid API key (Flash only), 1,500/day AI Pro, 2,000/day AI Ultra [S16].

### 2.6 Fallback behavior

Two different behaviors, one per product. The OSS gemini CLI has model routing on by default: on quota or server errors it prompts, then uses the fallback model for the turn or session; internal utility calls use a silent chain (gemini-2.5-flash-lite, then 2.5-flash, then 2.5-pro) [S17]. The Antigravity CLI documents **no automatic fallback when a personal API key is in use** (requests fail), and in headless mode an unknown model is a hard error rather than a silent substitution [S9][S10]. Inside plan-quota operation, no documented inter-model fallback exists in the fetched pages.

## 3. Configuration and agent surfaces

### 3.1 Two settings files, two products [L]

`~/.gemini/settings.json` (OSS gemini CLI): `security.auth.selectedType: "oauth-personal"`, `model.name: "gemini-3.1-pro-preview"`. `~/.gemini/antigravity-cli/settings.json` (agy, newer mtime): `model: "Gemini 4 Neon (High)"`, `allowNonWorkspaceAccess: true`, `permissions.allow: ["command(fd)", "command(gh)"]`, `colorScheme`, and a long `trustedWorkspaces` list. The display-name form ("Gemini 4 Neon (High)") versus identifier form (`gemini-4-neon`) is a docs-versus-settings wrinkle to remember when scripting.

### 3.2 agy settings.json keys (documented)

From the CLI reference: `agentMode` ("", accept-edits, auto, plan), `toolPermission` (request-review default, proceed-in-sandbox, always-proceed, strict), `enableTerminalSandbox`, `model`, `modelProvider`, `showThinking`, `notifications`, `editor`/`editorMode` (vim), `verbosity`, `usageIndicators`, `historySize`, `useG1Credits`, `allowNonWorkspaceAccess`, plus objects `permissions`, `statusLine`, `title`, `sandboxProxy`, `customModelsConfig`, `gcp`, `orchestrator`, `voice`; a `$schema` URL is supported for validation [S7]. Session-only overrides never touch the file: `--settings '{"model":"..."}'` or a file path [S7][S10]. The OSS CLI's settings schema differs (`security.auth.*`, `model.name`, `general.checkpointing.enabled`) [S17][S18].

### 3.3 Environment variables

agy: `AGY_CLI_GRAPHICS` (kitty/iterm2/off), `AGY_CLI_OSC9;4` (progress bars), `AGY_CLI_MAC_OPTION_AS_ALT`, `GEMINI_API_KEY` and `GOOGLE_GEMINI_BASE_URL` for the BYOK provider [S7][S8][S9]. OSS gemini: `GEMINI_MODEL` for model pinning [S17].

### 3.4 Rules files

agy parses a `GEMINI.md` or `AGENTS.md` at the workspace root at startup for directory standards, test commands, and notes [S13]; this machine carries a global ruleset at `~/.gemini/config/AGENTS.md` (titled "Antigravity Global Ruleset", Brandon's own), and `~/.gemini/config/` also holds `config.json`, `mcp_config.json`, `rules/`, `sidecars/`, `skills.json`, and a `projects/` tree [L]. The OSS CLI documents the GEMINI.md hierarchy (project, global) [S16 index].

### 3.5 Skills

Skills follow the agentskills.io open standard: a folder with `SKILL.md` (frontmatter `name`, `description`, optional `disable-slash-command`), optional references/, scripts/, examples/, resources/ [S15]. Discovery for the CLI: workspace `.agents/skills/`, global `~/.gemini/config/skills/`, `~/.agents/skills/` (cross-tool), plus CLI-specific `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/` (the latter exists locally with one skill; the builtin tree under `antigravity-cli/builtin/skills/` ships 20 including the swarm suite, theme, plugin, automation, and Antigravity-guide skills) [S15][L]. Every skill becomes a slash command unless disabled; `/skills reload` picks up changes live [S15]. Budgets: 800 lines or 45 KiB per read, 24,000-byte preloaded body (truncated from the bottom), and a 20,000-token shared customization budget across skills, subagents, workflows, and MCP tools, evicting largest-first [S15].

### 3.6 Commands, plugins, extensions

The OSS CLI has TOML custom commands (`~/.gemini/commands/audit.toml` locally) and an `extensions` subsystem (`gemini extensions`, `-e` flags) [L][S2]. agy instead has plugins (`agy plugin install/list/enable/disable` from marketplace, git URLs, or local paths) and turns skills into commands; its documented slash surface includes `/plan`, `/goal`, `/run-workflow`, `/schedule`, `/boost`, `/compact`, `/teamwork`, `/usage`, `/credits`, `/permissions`, `/config`, `/resume`, `/fork`, `/rewind`, `/effort`, `/model` [S6][S7][S10].

### 3.7 Subagents

Markdown files with YAML frontmatter, discovered at `.agents/agents/<name>.md` (workspace), `~/.gemini/config/agents/` (global), or bundled in plugins; a discovery manifest (`agents.json`) covers deeper nesting [S12]. Frontmatter: `name`, `description`, `tools`, `excludeDefaultComponents`, `mainAgent`, `subagent`, `model` (`inherit`/`flash`/`pro` only; no per-agent effort), `commandExecutionPolicy` (off/auto/eager/sandbox), `mcpServers`, and dependency paths for `skills`, `plugins`, `rules`, `agents`, `hooks` [S12]. Subagents run concurrently, start with clean context, use `inherit`/`branch` (git worktree)/`share` workspace modes, nest up to 10 levels, and inherit the parent's permission scopes [S12]. Known open bug: a misspelled tool name in `tools` hangs the subagent [S12].

### 3.8 MCP

agy: `agy mcp add/remove/list/enable/disable`; subagents can carry their own `mcpServers` [S7][S12]. OSS gemini: `gemini mcp` with the same verb set, `mcp_config.json` in `~/.gemini/config/` locally, and recent nightly work on MCP discovery timeout behavior [S2][L].

### 3.9 The undocumented local surfaces: brain/, builtin/, memory/, implicit/ [L]

`~/.gemini/antigravity-cli/brain/` holds hundreds of UUID-named directories (one per conversation by all appearances); an HN commenter in the 287 GB thread independently described checking "Antigravity's brain folder, which saves every command output twice" (secondhand) [S23]. `implicit/` holds small protobuf blobs; `presence/`, `annotations/`, `daemon/`, and the `jetbox_summaries_proto.pb` / `jetski_state.pbtxt` files are likewise undocumented in the public docs tree [S6][L]. The OSS CLI's `~/.gemini/memory/` and its auto-memory feature are documented on its side [S16 index]. None of these are documented contract surfaces; anything built on them is exposed to silent change.

## 4. Optimization

### 4.1 Headless and non-interactive use

`agy -p "<prompt>"` runs one turn and exits; response on stdout, diagnostics on stderr; cached credentials required (an unauthenticated CI run exits with an auth error rather than hanging, and `agy login --no-browser` / `--status` exist for provisioning) [S10][S7]. Output formats: `text`, `json` (one envelope with `conversation_id`, `status`, `response`, `error`, `duration_seconds`, `num_turns`, `usage` including thinking and cache counts, plus `structured_output` when a schema was given), and `stream-json` (NDJSON: one `init`, any number of `step_update` events with per-step usage and tool/subagent info, one `result` per turn) [S10]. Multi-turn in one process: `--input-format stream-json` with NDJSON `{"event":"user","message":{"content":"..."}}` lines; this is explicitly faster than repeated `--continue` launches because startup cost is paid once and the conversation stays warm [S10]. Structured output: `--json-schema` takes a schema string, file path, or primitive type name [S10]. Time-boxing: `--print-timeout 15m` [S10]. Permissions in headless: no prompts; policy decides; since v1.5.7 an unset `agentMode` means auto mode (workspace edits, outside-workspace reads, sandboxed reversible commands proceed; risky actions are soft-denied with the run continuing at exit 0 and a stderr notice naming the tool), so CI should set `--mode` explicitly [S10]. Pre-allow tools via `permissions.allow` rules such as `command(git)`, `command(regex:npm run (build|lint|test))`, `write_file(/tmp/build-output)` [S10]. Failure contract: exit 0 success; non-zero with reason on stderr and in `status`/`error`; exit 1 for malformed stream input; exit 2 for control events or CLI-handled slash commands in stream input [S10].

### 4.2 Context management and checkpointing

agy: `/compact` (optionally `/compact <next-step instruction>`) summarizes earlier turns into a checkpoint after milestones; `/rewind` rolls back to a stable state; `/fork` branches an experiment and `/resume` returns; `agy conversations compact` does the same hygiene offline (v1.5.20+) [S13][S7][S14]. The best-practices page pushes precise, `@`-file-referenced prompts over pasted prose, and a three-phase exploration-planning-execution rhythm [S13]. OSS gemini CLI: checkpointing captures a git snapshot in a shadow repository under `~/.gemini/history/<project_hash>` plus conversation and the pending tool call, on every approved filesystem-modifying tool; disabled by default (`general.checkpointing.enabled: true` to enable; the `--checkpointing` flag was removed in v0.11.0); restore via `/restore` [S18]. The local `~/.gemini/history/` tree exists with July 2026 timestamps [L].

### 4.3 Concurrency

Three tiers exist. (1) Parallel subagents inside one session, with per-worker worktrees for overlapping edits [S12][S13]. (2) `/swarm`: the conversation becomes a coordinator that spawns named workers with clean contexts, one `@verifier` per 2-4 workers, and a dormant `@monitor`; communication only via the shared board; workers idle without token burn; the CLI gets a live status row and `/swarm board` full-screen view [S11]. It is preview-grade and explicitly quota-hungry [S11]. (3) Process-level: a shared CLI server (`agy server start/status/stop/restart/run`; `--server` to attach, `--no-server` to run embedded), and remote agent sessions (`--remote-agent` with `--project`) that move execution off the local machine entirely [L][S14]. The heavy-parallelism caution from issue #1886 applies: about 4,400 safety pre-checks fit a 5-hour window, and parallel sessions drain that pre-check budget faster [S25].

### 4.4 Cost and quota levers

Documented or primary-sourced: model tier (Hydrogen/Helium at $1.50/$7.50 versus Neon $3/$15 and Carbon $4/$20 per M on API; one shared plan pool in-product) [S20][S8]; effort level (Neon's default High already claims 32% lower cost per task than Carbon; Low exists for quick interactive edits) [S4][S5]; Orchestrator pairing to "stretch your quota further on every run" (vendor framing) [S5]; `agy usage` / `/usage` for quotas and `/credits` for overage balances [S7][S28]; keeping `useG1Credits` off unless overrun-billing is wanted [S28]. Community practice (secondhand, no thread URLs recovered): a "70% context rule" with `/new` and `/compact` claimed to cut 5-hour burn by roughly 80%; long threads silently draining the window; effort or rules changes mid-thread blamed for prefix-cache misses; a documented report of 80% of a weekly Pro quota burned in 3.5 hours on Gemini Argon [S29].

### 4.5 Practitioner-documented gotchas

- **287 GB disk writes** (issue #1641, filed 2026-11-18, agy 1.5.11): background task logs at `.system_generated/tasks/task-*.log` were fully rewritten once per second (O_TRUNC), amplifying a 25 MB log into hundreds of GB per day; root cause in `run_command.go`'s `LogProgress`; fixed in v1.5.31 by incremental append, confirmed on Linux and macOS; maintainer assigned 2026-12-14 [S24][S23]. The installed 1.6.0 carries the fix [L]. Workarounds discussed: RAM-disk log targets, iotop monitoring [S23].
- **Hidden safety-review quota drain** (issue #1886, filed 2026-11-26, open): when the `sir_flash_lite` pre-check hit 429s, nearly every tool call escalated to a heavy reviewer (`severe_internal_risks_agy` / `gemini-4-hydrogen-sonar`) sending 280-300K characters of trajectory, billed against the plan's 5-hour and weekly quota, invisible in `/usage`; measured ~2.6x burn; escalations appear to have stopped around 2026-12-04 (v1.5.24/1.5.25) with no official closure; one user received 2,000 courtesy credits [S25]. Partial workaround: read-only single commands instead of chained shell commands cut pre-check triggers [S25].
- **Permission-prompt friction**: pre-auto-mode versions were called "completely unusable" without an auto-approver, and users aliased `--dangerously-skip-permissions`; docs now steer to scoped `permissions.allow` rules and sandboxed auto mode [S22][S10].
- **WSL/credentials**: keyring-dependent login silently failed without a dbus keyring service; WSL was unreachable from the Windows app (May-2026-era reports; current status unverified) [S21].
- **Startup speed inversion**: commenters in the same thread measured OSS gemini-cli at 30-60 seconds to start versus agy starting instantly [S21].
- **Disk footprint**: 4 GB in `~/antigravity-server` after four chat sessions (single report) [S21].
- **Trust posture**: an HN index entry reports Google banning Gemini/Antigravity accounts used outside official harnesses (2026-02-11, secondhand), and the 287 GB thread's related discussion describes a 30-day trial allowance (~2% of capacity per one comment) for some third-party harnesses [S23b][S23]. Any fleet design that puts agy behind a proxy or non-official wrapper carries account-level risk until Google documents otherwise.

## 5. Maturity assessment for a fleet

Assessment inputs only, no commitments, as dispatched.

**Buildable today (documented, versioned, observable):**

- Headless driving with a real streaming protocol, structured output, timeouts, and exit codes; `agy login --status` for seat provisioning [S10][S7].
- Per-seat configuration without file mutation (`--settings` inline JSON), scoped permission allowlists, sandboxed auto mode [S10][S7].
- Subagents as fleet seats: markdown-defined, worktree-isolated, model-tiered (flash/pro), clean-context, 10-level nesting; direct `@name` steering [S12].
- Quota observability (`agy usage --json`) and overage gating (`useG1Credits`) [S7][S28].
- MCP integration per seat or per subagent [S12][S7].
- Skills as the distribution unit, with explicit size budgets and a plugin marketplace [S15].

**Missing or thin for a dragon-agents-style operation:**

- No per-subagent reasoning effort: model tier (`inherit`/`flash`/`pro`) is the only quality lever [S12]; the six-value `--effort` vocabulary applies to the session, and not at all to Orchestrator [S9].
- No documented account-pooling, organization, or per-seat billing for personal plans; one Google account is one quota pool across app, CLI, and IDE extension, refreshed on a 5-hour/weekly cadence [S8]. Workspace/Enterprise licensing exists but is a different procurement [S8].
- No public API contract for the agent loop beyond headless mode; closed source with a public issue tracker but no roadmap [S24][S25][S30].
- Telemetry and internals (brain/, implicit/, safety pipeline) are undocumented; issue #1886 showed quota-relevant hidden calls [S25][L].
- No automatic fallback in headless or on BYOK; a fleet must handle model errors itself [S9][S10].

**Unstable or fast-moving:**

- `/swarm` is explicitly preview and quota-expensive [S11]; Helium is one day old at the as-of date [S14]; the docs changelog lags binaries [S14][L]; quota mechanics are capacity-based and mutable by fiat [S8].
- Recent defect history (the 287 GB bug live through 2026-12-14's release; the re-review drain live through early December) shows both that fixes come fast and that silent quota-relevant behavior can ship and persist for weeks [S23][S24][S25].
- Platform risk: the May-June 2026 transition demonstrated Google's willingness to replace an open tool with a closed one and re-cut quotas mid-subscription [S21][S1].

**What the OSS gemini CLI offers as a hedge:** open source, active, request-count free tier (1,000/day login), checkpointing, model routing with fallback, but not optimized for Gemini 4 Neon and locked out of the newest models [S1][S2][S16][S17][S18].

## Sources

| ID | URL | What it supported | As-of | Where the claim lives |
|---|---|---|---|---|
| S1 | https://geminicli.com/docs/changelogs/latest | v0.74.0 notes; June 18 2026 replacement banner; "not optimized for Gemini 4 Neon" | 2026-12-19 | page banner and release header |
| S2 | https://github.com/google-gemini/gemini-cli/releases | release channels, v0.74.1 stable 2026-12-17, nightly MCP fix | 2026-12-19 | releases table |
| S3 | https://deepmind.google/models/model-cards/gemini-4-neon | Neon model card: dates, 1M/64K/1M output, modalities, cutoff, benchmarks, availability | 2026-12-19 | "Published 18 November 2026" and spec sections |
| S4 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon | Neon pricing ($3/$0.15/$15), AA index claims, four thinking levels, 32% cost claim | 2026-12-19 | pricing and benchmark sections |
| S5 | https://antigravity.google/blog/gemini-4-neon-in-google-antigravity | Neon rollout surfaces (desktop, CLI, IDE extensions), Orchestrator pairing, /swarm demo | 2026-12-19 | "November 18, 2026" byline and rollout paragraph |
| S6 | https://antigravity.google/docs | docs tree, agy binary name, section inventory | 2026-12-19 | nav structure |
| S7 | https://antigravity.google/docs/cli/reference/ | full flag/subcommand table, settings keys, env vars, slash commands | 2026-12-19 | flags and subcommand tables; settings section |
| S8 | https://antigravity.google/docs/plans/ | tier table, 5-hour/weekly refresh, credits, capacity-based limits, BYOK | 2026-12-19 | tiers table and "How rate limits work" |
| S9 | https://antigravity.google/docs/models/ | plan-model matrix, 512K in-product contexts, effort levels, Orchestrator, identifiers, no BYOK fallback | 2026-12-19 | availability matrix and model sections |
| S10 | https://antigravity.google/docs/cli/headless/ | print/stream-json protocol, JSON envelope fields, exit codes, permissions, common mistakes | 2026-12-19 | entire page; mistakes table |
| S11 | https://antigravity.google/docs/swarm/ | swarm mechanics, verifier/monitor ratios, preview status, quota warning | 2026-12-19 | coordination and caveats sections |
| S12 | https://antigravity.google/docs/subagents/ | discovery paths, frontmatter fields, workspaces, nesting, hang bug | 2026-12-19 | tables and known-issue note |
| S13 | https://antigravity.google/docs/cli/best-practices/ | /compact, /rewind, /fork, toolPermission presets, GEMINI.md/AGENTS.md, three-phase flow | 2026-12-19 | context management and permissions sections |
| S14 | https://antigravity.google/docs/changelog/ | model release dates, CLI 1.5.x milestones, App/CLI version split, Helium 2026-12-18 | 2026-12-19 | dated entries |
| S15 | https://antigravity.google/docs/skills/ | agentskills.io format, discovery paths, size budgets, /skills reload | 2026-12-19 | budgets section |
| S16 | https://geminicli.com/docs/resources/quota-and-pricing/ | OSS CLI request tiers (1000/250/1500/2000 per day), /stats | 2026-12-19 | tier tables |
| S17 | https://geminicli.com/docs/cli/model-routing/ | routing default, prompted fallback, silent internal chain, model precedence, default "auto" | 2026-12-19 | routing and precedence sections |
| S18 | https://geminicli.com/docs/cli/checkpointing/ | shadow git snapshots, opt-in setting, flag removal, /restore | 2026-12-19 | entire page |
| S19 | https://aistudio.google.com/docs/models | API model table: contexts, outputs, 3.1-pro-preview endpoint, 3-pro-preview deprecated | 2026-12-19 | model table |
| S20 | https://aistudio.google.com/docs/pricing | Gemini 4 and 3.1 Pro API pricing, implicit caching, 2027-01-12 cache change | 2026-12-19 | pricing tables |
| S21 | https://news.ycombinator.com/item?id=48222529 | May 2026 transition thread: quota cuts, WSL/keyring, startup speeds, disk footprint | 2026-12-19 | thread body (771 points, 345 comments) |
| S22 | https://news.ycombinator.com/item?id=49719954 | permission friction and --dangerously-skip-permissions aliasing | 2026-12-19 | thread body |
| S23 | https://news.ycombinator.com/item?id=50888073 | 287 GB thread: mechanics, v1.5.31 fix timing, RAM-disk workaround, brain-folder comment | 2026-12-19 | thread body (549 points, 231 comments) |
| S23b | https://hn.algolia.com/api/v1/search?query=antigravity%20cli | story index: launch story 2026-05-19, ban story 2026-02-11, dates and points | 2026-12-19 | JSON result list |
| S24 | https://github.com/google-antigravity/antigravity-cli/issues/1641 | disk-write root cause (LogProgress O_TRUNC per-second rewrite), fix in 1.5.31, maintainer assignment | 2026-12-19 | issue body and comments |
| S25 | https://github.com/google-antigravity/antigravity-cli/issues/1886 | re-review quota drain: pipeline names, 2.6x burn, versions, Dec 4 stop, courtesy credits | 2026-12-19 | issue body and comments |
| S26 | https://blog.google/products-and-platforms/products/gemini/gemini-3-flash | Gemini 3 Flash launch 2025-12-17, $0.50/$3, 3x faster claim, Gemini CLI availability | 2026-12-19 | announcement body |
| S27 | https://deepmind.google/models/model-cards/gemini-3-1-pro | 3.1 Pro card: 2026-02-19, 1M/64K, benchmark deltas over 3 Pro | 2026-12-19 | card sections |
| S28 | https://antigravity.google/docs/cli/credits/ | useG1Credits, /credits panel, statusline indicator | 2026-12-19 | entire page |
| S29 | WebSearch result summaries of r/GeminiCLI and r/AntigravityGoogle threads | quota-burn reports, 70% context rule, cache-miss claims (all secondhand; no URLs recovered) | 2026-12-19 | search summaries only |
| S30 | https://pinggy.io/blog/best_open_source_cli_coding_agents | agy as closed-source Go binary; weekly compute quota model (secondhand) | 2026-12-19 | blog body via search summary |
| [L] | local machine inspection (`gemini --version`, `agy --help`, settings.json reads, directory listings; no credential files read) | installed versions, flags superset, settings divergence, data-home layouts | 2026-12-19 | command outputs |

## Dead-end log

- **Gemini 3 Pro and 3 Flash model cards (deepmind.google)**: both `/models/model-cards/gemini-3-pro` and `.../gemini-3-flash` return 301 to PDFs at storage.googleapis.com, and WebFetch rejects `application/pdf`. The 3.x line is therefore sourced from the 3.1 Pro card, the 3 Flash blog, the AI Studio models page, and the Antigravity changelog instead.
- **aistudio.google.com/docs/gemini-api/deprecations**: HTTP 404. The release/shutdown dates table it reportedly carries was not recovered.
- **WebSearch rate limits**: two of the first six queries returned 429 rate-limit errors with no results; both succeeded on later retries with modified wording.
- **Reddit thread bodies**: the search surfaced thread titles and summaries (r/GeminiCLI quota threads, r/AntigravityGoogle comparisons) but no URLs; the web reader returned a -400 format error on the subreddit search URL and the plain subreddit fetch yielded only a low-value pinned post. All Reddit-derived claims are flagged secondhand [S29].
- **Search-summary contradictions**: one early search summary reversed the Gemini 4 family ordering (calling Hydrogen the flagship); the primary pages agree on the opposite and win. Another asserted agy "lacks ACP support", contradicted by `agy acp` in the local binary, the docs reference, and changelog v1.5.0; dropped from findings.
- **agy v1.6.0 release notes**: not present in the docs changelog (which ends at 1.5.30) and no GitHub release page for the closed-source CLI was found; what 1.6.0 changed is unknown beyond the binary's own help text.
- **Credential files**: `oauth_creds.json` and `google_accounts.json` were deliberately not read, per dispatch; nothing in this report derives from them.

## Unknowns

- Whether the OSS gemini CLI's free login tier actually serves `gemini-3.1-pro-preview` as selected in local settings, or silently reroutes; untested here.
- What agy 1.6.0 changed; the docs changelog lags at 1.5.30.
- Hydrogen's in-product context window (the models page gives 512K for Neon and Helium but is silent for Hydrogen; the AI Studio table lists 1M API context without an in-product figure).
- Per-tier rate-limit numbers: Google publishes none ("primarily determined by available capacity").
- The contents and stability of brain/, implicit/, presence/, annotations/, and the jetbox/jetski state files: undocumented surfaces, local observation only.
- Telemetry scope for agy ("saved with the account" per the docs reference; no detail page found).
- Whether the WSL/keyring login bug and the Windows-app WSL limitation from May 2026 are fixed today.
- Current enforcement state of the account-ban policy for non-official harness use (one Feb 2026 HN index entry, secondhand).
- Whether Helium and Hydrogen differ beyond release date and naming (identical API pricing rows and overlapping descriptions; no comparison table found).

## Deferred recommendations

Numbered, deduplicated apply list. Recommendations only; nothing here was edited beyond this report.

1. **Keep agy at or above v1.5.31 and treat `agy changelog` as the release source of truth.** Why: the 287 GB disk-write bug was live through v1.5.30 and fixed in 1.5.31; the docs changelog page lags the binaries. Where: operator habit plus a line in the future gemini/ guide. Size: one paragraph.
2. **Document the two-CLI split in a `gemini/README.md` or `gemini/AGENTS.md`.** Why: this machine runs `gemini` 0.74.0 (OSS, oauth-personal, gemini-3.1-pro-preview, request-count free tier) and `agy` 1.6.0 (closed, plan quota, Neon High), with separate settings files and data homes; future sessions will otherwise re-derive this every time. Where: `/home/bdkl/.gitrepos/dragon-agents/gemini/`. Size: half a page.
3. **Build the gemini/ docs guide mirroring codex/ and zcode/.** A distilled `docs/guide/gemini-cli.md` (models, quota, headless, permissions, cost practice) with this report as the research appendix and a `references.md` citation merge, matching the sibling layout. Where: `gemini/docs/guide/`. Size: three files, the guide roughly 200-300 lines.
4. **Pre-authorize fleet-seat tools with scoped `permissions.allow` rules and `toolPermission: proceed-in-sandbox` plus `enableTerminalSandbox: true`, never `--dangerously-skip-permissions` in automation.** Why: docs recommend scoped rules; HN documents the failure mode of blanket approval; soft-denied tools still exit 0, so scripts must parse stderr notices. Where: `~/.gemini/antigravity-cli/settings.json` (already carries `command(fd)` and `command(gh)` to extend) plus the guide. Size: a settings block and a guide subsection.
5. **Adopt the headless driver pattern for any scripted use**: `--input-format stream-json` for multi-turn single-process runs, `--json-schema` for parseable results, `--print-timeout` for time-boxing, `--settings` for per-seat overrides, and the documented exit-code/status table for error handling. Why: avoids per-turn process startup cost and gives machine-readable envelopes with usage counts. Where: guide with copy-paste examples; a tiny driver script only when a real automation need exists. Size: one guide section.
6. **Wire quota observability before any parallel use**: poll `agy usage --json` around waves, keep `useG1Credits` off unless overrun billing is a deliberate choice, and watch for the issue #1886 signature (quota draining faster than visible turns justify). Why: quota is work-based, 5-hour/weekly windowed, and has a documented history of hidden consumers. Where: guide plus operator practice. Size: one subsection.
7. **Encode context hygiene as standing practice**: `/compact` at milestones, fresh threads per task, default effort for routine work with xhigh reserved for audit-grade tasks, and no mid-thread effort changes. Why: primary best-practices doc plus consistent community reports; prefix-cache-miss mechanism is secondhand but the hygiene is harmless either way. Where: guide. Size: one subsection.
8. **Edition-scaffolding assessment inputs**: subagents (markdown, worktree isolation, flash/pro model tiers, 10-level nesting) are the credible foundation; `/swarm` is preview-grade and quota-hungry and should be prototyped single-seat before any fleet reliance; per-subagent effort does not exist; one Google account equals one quota pool; closed-source platform risk is real (May-June 2026 transition precedent). No commitments; these are the inputs a future edition decision would weigh. Where: `gemini/docs/guide/` assessment note. Size: one page.
9. **Respect skill budgets when porting dragon-agents-style content**: SKILL.md bodies under the 24,000-byte preload ceiling, descriptions under 1,024 characters, and the 20,000-token shared customization budget across skills plus subagents plus MCP tools. Where: any future `gemini/` skill work. Size: one paragraph in the guide.
10. **For the OSS gemini CLI**: pin models with `GEMINI_MODEL` when reproducibility matters, enable `general.checkpointing.enabled` if it sees scripted use, and note the 1,000/day login ceiling and the "not optimized for Gemini 4 Neon" caveat. Where: guide. Size: a short subsection.

Confidence: high on lineage, model facts, pricing, headless protocol, and configuration surfaces (all primary, fetched today, cross-checked against the local binaries); medium on quota mechanics (primary but explicitly capacity-based and mutable, with secondhand corroboration of burn behavior); medium-low on practitioner gotchas beyond the two GitHub issues (HN threads are primary as threads but anecdotal as evidence; Reddit material is summary-only). The maturity assessment is a judgment over documented surfaces as of 2026-12-19 and carries the freshness caveats above.
