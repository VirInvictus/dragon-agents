# Getting more out of Codex

## Put each rule where it can work

| Need | Where it belongs |
| --- | --- |
| Personal defaults such as release policy, delegation scope, and work habits | `~/.codex/AGENTS.md` |
| Build commands, tests, compatibility, and generated-file rules for a repo | Root or nested `AGENTS.md` |
| A temporary local replacement for one directory's guidance | `AGENTS.override.md` in that directory |
| A repeatable workflow with its own entry conditions and references | A skill under `.agents/skills/` |
| A named research role with model and effort | TOML under `.codex/agents/` or `~/.codex/agents/` |
| Enforce something deterministic | A test or CI check. Use a documented hook for a lifecycle event when it helps the local workflow |
| Search or act on authorized external services | A trusted connector or an MCP server with scoped access |

Codex selects one guidance file per directory. It checks for a global
override before the global file, and reads project guidance from the Git
root down to the working directory. Keep important rules early. A large
guide can hit `project_doc_max_bytes`, and an override replaces the same
directory's ordinary file. The workspace catalog above a Git root can be
referenced from global guidance for ownership and discovery. It does not
need to be copied into every repo.
[AGENTS.md discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Config basics](https://learn.chatgpt.com/docs/config-file/config-basic)

Custom research roles inherit the parent's approved permissions. The roles
here disable app and plugin use and permission requests. The public-source
role also disables shell use. Use the parent permission mode for a hard
read-only boundary. Never rely on a role's prose as a sandbox.
[Subagent permissions](https://learn.chatgpt.com/docs/agent-configuration/subagents#approvals-and-sandbox-controls)

## Set fleet defaults before custom agents inherit the parent

Custom agent TOMLs without explicit settings inherit the parent session's
exact model and effort, and nothing caps how many run at once. The
2026-12-19 audit found the 38 profile files here inheriting parent
Sol-at-high with no concurrency cap, which makes `[agents]` fleet defaults
the load-bearing lines:

- `default_subagent_model` and `default_subagent_reasoning_effort` pin
  what an unset agent gets instead of the parent's posture.
- `max_concurrent_threads_per_session` caps spawn width.
[Agent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents)

## Compact on purpose

- `model_auto_compact_token_limit` and
  `model_auto_compact_token_limit_scope` set the trigger and whether it
  binds per session or per model.
- `model_post_turn_compact_threshold_percent` compacts after a turn when
  the transcript crosses the percentage.
- `compact_prompt` controls what compaction preserves.
Pick one mechanism deliberately; stacked settings compact twice and the
second pass reads the first pass's summary.

## Daemon posture is a deliberate choice

The CLI runs a background daemon by default. `--no-daemon` skips it for
one-shot scripts, and `features.daemon_updates = false` in a managed
requirements.toml pins its update behavior; the old `daemon_auto_start`
flag is retired. Verify whichever posture you script against the
installed version's help before relying on it.
[Config basics](https://learn.chatgpt.com/docs/config-file/config-basic)

## Operator posture lines

`approval_policy` and `sandbox_mode` belong as explicit lines in operator
config guidance rather than defaults discovered at runtime. The config
edit itself stays the operator's; the guidance just refuses to let them
be implicit.

## Research dispatches and plan-mode effort

`plan_mode_reasoning_effort` sets effort for plan-mode turns separately
from the profile's effort. Research dispatches that run in plan mode read
this knob, so set it alongside the profile rather than assuming the
profile's value carries over.

## Name skills for the two-second scan

Client 0.176.0's skill guidance: skill names spend a context budget of
roughly 2% before any body loads, and the initial discovery surface is
the names list. Name edition skills for the job they perform, keep
descriptions short, and treat the names list as the first context cost
the skills spend.

## Select plugins by the work

- **OpenAI Developers** is a good fit when version-specific API or product
  behavior is part of the answer. Use first-party docs, the changelog, or
  shipped CLI help to establish the exact version and surface.
- **GitHub** is useful for issue and PR data when authorized and when its tools
  cover the task. Prefer the existing `gh` workflow for exact release SHA
  and tag checks if the connector lacks the operation.
- **Document and design plugins** are useful for artifacts with dedicated
  rendering, review, or editing tools. Use the tool that owns the artifact
  and inspect the actual output through that tool.
- **Superpowers** provides reusable planning, debugging, and verification
  methods. Apply the relevant method with the project's own rules for
  reviews, parallelism, and releases.

A plugin's presence in the catalog does not imply installation, data access,
or a particular tool's availability. Check those in the current session.
Evaluate plugins on a scoped task and verify the result before making them a
global dependency. Local rules can keep one-off actions out of new tools
until a real workflow needs them.
[OpenAI plugins](https://learn.chatgpt.com/docs/plugins) · [Plugin packaging](https://developers.openai.com/plugins/build/plugins)

## Work in fresh, focused sessions

After changing a profile, use a fresh chat to confirm profile discovery.
Keep stable guidance short and place large references behind links. Keep
run IDs, commit SHAs, and evidence in a compact handoff so a resumed job
can pick up from results instead of redoing searches.

Prompt-cache discipline lives next to this: no mid-conversation model,
sandbox, approval, or MCP changes, and order content static-early,
variable-late, so the cached prefix survives the session.
