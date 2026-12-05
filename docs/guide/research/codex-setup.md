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
