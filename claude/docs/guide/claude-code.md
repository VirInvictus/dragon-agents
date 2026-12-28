# Claude Code on this machine

The short version of
[the 2026-12-27 report](research/claude-code-optimization-2026-12-27.md), which
holds the evidence. Checked on Claude Code 2.1.358 with Opus 5.6.

## Starting context

| What starts | Tokens |
| --- | ---: |
| Session in this repo, as configured | 97,902 |
| Same, without the workspace catalog | 25,857 |
| Custom agent, default | 77,796 |
| Custom agent with `omitClaudeMd: true` | 4,089 |

The session and agent rows used different models and prompts, so compare within
each pair.

Claude Code reads `AGENTS.md` files in this repo and its parent folders without
help. Adding a project `CLAUDE.md` turns that off by default.

To skip the catalog, add this to `~/.claude/settings.json`. It is a proposal and
has not been applied:

```json
{ "claudeMdExcludes": ["/home/bdkl/.gitrepos/AGENTS.md"] }
```

Use `/context` to see what a session loaded.

## Choosing who does the work

| Job | Use |
| --- | --- |
| A few reads or commands | The main chat |
| Broad code search | Explore |
| Bug review of a diff | `/code-review` |
| Security review of a branch | `/security-review` |
| Long output you only need summarized | A subagent |
| Checking work with fresh eyes | A subagent that did not see the work |
| Side work that needs this conversation | A fork |

A subagent does not make the answer smarter, and it uses the same plan
allowance. At most three run at once here. Claude Code allows 64 unless
`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` is set.

## Effort

- `medium` is the default for current models and suits most work.
- `high` suits bugs in unfamiliar code, reviews, and hidden edge cases.
- `low` suits quick work you check yourself.
- `max` is for hard problems left to run alone. It can overthink ordinary ones.

If Claude skipped a check, raise effort. If it had everything and still took the
wrong approach, use a stronger model. Settings tuned on Opus 5.5 need retesting
on 5.6.

## Writing a seat

```yaml
name: release-auditor
description: What it does, when to use it, and when not to.
tools: Read, Grep, Glob, Bash
omitClaudeMd: true
effort: medium
maxTurns: 40
```

- **Bash can write.** Only a hook, a deny rule, or the sandbox limits it.
- **Never set `memory`** on a read-only seat. It adds write tools.
- **Plugin agents ignore** `permissionMode`, `hooks`, and `mcpServers`.
- **Misspelled fields are ignored** without an error.
- **State the repo root in the dispatch.** The seat has not seen the repo rules
  and must read that repo's `AGENTS.md` itself.
- **Say each rule once, plainly.** Capitals and "double-check" lines tend to
  cost more without helping.

The `maxTurns` value is a starting guess, not a tested limit.

## Writing a guard hook

- Check `agent_type`, which reads `plugin:seat` for a plugin agent. Without that
  check the hook also applies to the main session.
- Exit code 2 blocks. Any other failure lets the command run unless the hook
  sets `"onFailure": "block"`.
- Allow known read commands. A list of bad commands will miss some.
- It blocked a test agent in default, `acceptEdits`, and auto modes. It is
  untested in `bypassPermissions` mode.
